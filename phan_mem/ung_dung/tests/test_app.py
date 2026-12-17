import ast
import sys
import tempfile
import unittest
from pathlib import Path

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR))

from app import (  # noqa: E402
    DISPLAY_DATA_FILE, RAW_DATA_FILE, EXPECTED_GIT_BLOBS,
    create_app, export_payload, get_chart_data, git_blob_sha1, make_anonymous_chart,
)

LOCAL = "http://127.0.0.1:8765"
APP_TREE = ast.parse((APP_DIR / "app.py").read_text(encoding="utf-8"))


class SourceDataTests(unittest.TestCase):
    def test_source_git_blob_hashes_match(self):
        for path in (DISPLAY_DATA_FILE, RAW_DATA_FILE):
            self.assertEqual(git_blob_sha1(path.read_bytes()), EXPECTED_GIT_BLOBS[path.name])

    def test_chart_has_twelve_palaces(self):
        chart, display_hash, raw_hash = get_chart_data()
        self.assertEqual(len(chart["cung"]), 12)
        self.assertEqual(len(display_hash), 64)
        self.assertEqual(len(raw_hash), 64)


class AnonymousExportTests(unittest.TestCase):
    def test_anonymous_removes_birth_identifiers(self):
        chart, _, _ = get_chart_data()
        anonymous = make_anonymous_chart(chart)
        labels = {row[0] for row in anonymous["thong_tin_chung"]}
        for label in ("Dương lịch", "Âm lịch", "Giờ sinh", "Tứ trụ"):
            self.assertNotIn(label, labels)
        self.assertIn("_muc_do_rieng_tu", anonymous)
        self.assertEqual(len(anonymous["cung"]), 12)

    def test_anonymous_files_do_not_contain_birth_date(self):
        with tempfile.TemporaryDirectory() as tmp:
            for fmt in ("md", "json"):
                content = export_payload(True, fmt, Path(tmp)).read_text(encoding="utf-8")
                for secret in ("25/10/1998", "6/9 năm", "ngày Ất Tỵ", "giờ Kỷ Mão", "05:00"):
                    self.assertNotIn(secret, content, f"{fmt}: {secret}")
                self.assertIn("không khẳng định", content)

    def test_full_export_keeps_data(self):
        with tempfile.TemporaryDirectory() as tmp:
            content = export_payload(False, "md", Path(tmp)).read_text(encoding="utf-8")
            self.assertIn("25/10/1998", content)
            self.assertIn("Hướng dẫn cho AI", content)

    def test_unknown_format_rejected_without_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                export_payload(True, "exe", Path(tmp))
            self.assertEqual(list(Path(tmp).iterdir()), [])


class WebSecurityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.private_dir = base / "du_lieu"
        self.app = create_app(self.private_dir, base / "xuat_ban")
        self.client = self.app.test_client()

    def tearDown(self):
        self.tmp.cleanup()

    def get(self, path, host="127.0.0.1:8765"):
        return self.client.get(path, base_url=f"http://{host}")

    def post(self, path, data, headers):
        return self.client.post(path, data=data, headers=headers, base_url=LOCAL)

    def test_pages_load_with_security_headers(self):
        for path in ("/", "/la-so", "/nhat-ky", "/xuat", "/health"):
            response = self.get(path)
            self.assertEqual(response.status_code, 200, path)
            self.assertIn("default-src 'self'", response.headers["Content-Security-Policy"])
            self.assertEqual(response.headers["X-Frame-Options"], "DENY")

    def test_localhost_name_allowed(self):
        self.assertEqual(self.get("/health", "localhost:8765").status_code, 200)

    def test_foreign_host_blocked(self):
        # DNS rebinding: trình duyệt gửi Host là tên miền của kẻ tấn công.
        for host in ("evil.example:8765", "127.0.0.1:9999", "192.168.1.5:8765"):
            self.assertEqual(self.get("/la-so", host).status_code, 403, host)

    def test_journal_post_same_origin_saved(self):
        data = {"ngay_su_kien": "2026-12-17", "linh_vuc": "Khác", "mo_ta": "Thử", "muc_do": "Vừa"}
        response = self.post("/nhat-ky", data, {"Origin": LOCAL})
        self.assertEqual(response.status_code, 302)
        self.assertIn("Thử", self.get("/nhat-ky").get_data(as_text=True))

    def test_cross_site_post_blocked(self):
        data = {"ngay_su_kien": "2026-12-17", "linh_vuc": "Khác", "mo_ta": "Giả mạo", "muc_do": "Vừa"}
        for headers in ({"Origin": "https://evil.example"}, {"Referer": "https://evil.example/x"}, {}):
            self.assertEqual(self.post("/nhat-ky", data, headers).status_code, 403, headers)
        self.assertNotIn("Giả mạo", self.get("/nhat-ky").get_data(as_text=True))

    def test_export_route_anonymous(self):
        response = self.post("/xuat", {"dinh_dang": "md", "rieng_tu": "an_danh"}, {"Referer": LOCAL + "/xuat"})
        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        response.close()
        self.assertNotIn("25/10/1998", body)

    def test_secret_key_random_and_persisted(self):
        key = self.app.config["SECRET_KEY"]
        self.assertGreaterEqual(len(key), 64)
        self.assertNotEqual(key, "local-only-tu-vi-app")
        again = create_app(self.private_dir, Path(self.tmp.name) / "x")
        self.assertEqual(again.config["SECRET_KEY"], key)


class NoInternetTests(unittest.TestCase):
    NETWORK_MODULES = {
        "socket", "ssl", "http", "urllib.request", "requests", "httpx",
        "aiohttp", "ftplib", "smtplib", "websocket", "websockets",
    }

    def test_app_imports_no_network_module(self):
        for node in ast.walk(APP_TREE):
            if isinstance(node, ast.Import):
                names = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                names = [node.module or ""]
            else:
                continue
            for name in names:
                self.assertFalse(
                    any(name == m or name.startswith(m + ".") for m in self.NETWORK_MODULES),
                    f"app.py import module mạng: {name}",
                )

    def test_templates_have_no_external_resources(self):
        for path in list((APP_DIR / "templates").glob("*.html")) + [APP_DIR / "static" / "style.css"]:
            text = path.read_text(encoding="utf-8").lower()
            for marker in ("http://", "https://", "//cdn", "@import"):
                self.assertNotIn(marker, text, f"{path.name}: {marker}")

    def test_server_binds_loopback_only(self):
        source = (APP_DIR / "app.py").read_text(encoding="utf-8")
        self.assertIn('HOST = "127.0.0.1"', source)
        self.assertIn("debug=False", source)

    def test_import_does_not_create_app(self):
        # Lỗi A6: ở cấp module không được gọi create_app(); chỉ gọi trong khối __main__.
        for node in APP_TREE.body:
            if isinstance(node, ast.If):
                continue
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call) and getattr(sub.func, "id", "") == "create_app":
                    self.fail("create_app() được gọi khi import app.py")


if __name__ == "__main__":
    unittest.main()
