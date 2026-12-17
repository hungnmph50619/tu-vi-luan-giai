from __future__ import annotations

import hashlib
import json
import secrets
import sqlite3
from contextlib import contextmanager
from datetime import date, datetime
from pathlib import Path
from typing import Any, Iterator
from urllib.parse import urlsplit

from flask import Flask, abort, current_app, flash, redirect, render_template, request, send_file, url_for

APP_VERSION = "0.1.1"
HOST = "127.0.0.1"
PORT = 8765
ALLOWED_HOSTS = {f"127.0.0.1:{PORT}", f"localhost:{PORT}"}

APP_DIR = Path(__file__).resolve().parent
REPO_ROOT = APP_DIR.parents[1]
SOURCE_DIR = REPO_ROOT / "du_lieu_goc"
DISPLAY_DATA_FILE = SOURCE_DIR / "la_so_hien_thi.json"
RAW_DATA_FILE = SOURCE_DIR / "Tu_vi_du_lieu_goc.json"

EXPECTED_GIT_BLOBS = {
    "la_so_hien_thi.json": "ee4576811d00d2250fbb6e3a77202ddcdaeeec6c",
    "Tu_vi_du_lieu_goc.json": "ee6ee29afce9fba656ee25afb7693bf201f6bd5b",
}
PRIVATE_DIR = REPO_ROOT / "phan_mem" / "du_lieu"
EXPORT_DIR = REPO_ROOT / "phan_mem" / "xuat_ban"

# Nhãn bị loại khỏi bản ẩn danh. Âm lịch và Tứ trụ suy ra trực tiếp ngày giờ sinh (lỗi A1, bản 0.1.0).
ANONYMOUS_DROP_LABELS = {
    "dương lịch", "âm lịch", "giờ sinh", "tứ trụ",
    "nơi sinh", "nơi ở", "họ tên", "tên",
}

DISCLAIMER = (
    "Nội dung huyền học chỉ mang tính tham khảo theo quan niệm truyền thống, "
    "không khẳng định sự kiện chắc chắn xảy ra."
)
AI_GUIDANCE = """Bạn là trợ lý phân tích dữ liệu Tử Vi. Chỉ sử dụng dữ liệu được cung cấp.
Không tự an lại sao, không thay đổi dữ liệu lá số gốc. Hãy phân biệt quy tắc truyền thống
với nhận định suy luận; nêu rõ căn cứ, trường phái và điểm chưa chắc chắn. Không khẳng định
chắc chắn các sự kiện về bệnh tật, tai nạn, hôn nhân, tài chính hoặc tuổi thọ.
Nếu dữ liệu không đủ, hãy nói rõ là không đủ dữ liệu. Nội dung chỉ mang tính tham khảo.
Trình bày theo 9 mục: (1) Kết luận ngắn; (2) Giải thích dễ hiểu; (3) Thuận lợi;
(4) Bất lợi; (5) Lĩnh vực liên quan; (6) Căn cứ; (7) Đối chiếu;
(8) Mức độ tin cậy; (9) Lời khuyên."""


class SourceDataError(RuntimeError):
    pass


def git_blob_sha1(data: bytes) -> str:
    normalized = data.replace(b"\r\n", b"\n")
    header = f"blob {len(normalized)}\0".encode("ascii")
    return hashlib.sha1(header + normalized).hexdigest()


def read_verified_json(path: Path) -> tuple[dict[str, Any], str]:
    if not path.is_file():
        raise SourceDataError(f"Không tìm thấy tệp dữ liệu: {path}")
    raw = path.read_bytes()
    expected = EXPECTED_GIT_BLOBS.get(path.name)
    if expected and git_blob_sha1(raw) != expected:
        raise SourceDataError(
            f"Tệp {path.name} không trùng mã dữ liệu gốc của repository. "
            "Phần mềm dừng đọc tệp này để tránh dùng dữ liệu đã bị thay đổi."
        )
    try:
        parsed = json.loads(raw.decode("utf-8-sig"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SourceDataError(f"Tệp {path.name} không phải JSON UTF-8 hợp lệ: {exc}") from exc
    if not isinstance(parsed, dict):
        raise SourceDataError(f"Cấu trúc tệp {path.name} không đúng định dạng.")
    return parsed, hashlib.sha256(raw).hexdigest()


def get_chart_data() -> tuple[dict[str, Any], str, str]:
    display_data, display_hash = read_verified_json(DISPLAY_DATA_FILE)
    _, raw_hash = read_verified_json(RAW_DATA_FILE)
    if not isinstance(display_data.get("cung"), dict):
        raise SourceDataError("Tệp lá số thiếu mục 'cung'.")
    return display_data, display_hash, raw_hash


@contextmanager
def database(private_dir: Path) -> Iterator[sqlite3.Connection]:
    """Mở kết nối, commit khi thành công, rollback khi lỗi và luôn đóng (lỗi A4)."""
    private_dir.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(private_dir / "tu_vi.db")
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def load_secret_key(private_dir: Path) -> str:
    """Khóa ngẫu nhiên riêng cho từng máy, lưu ngoài Git (lỗi A3)."""
    private_dir.mkdir(parents=True, exist_ok=True)
    key_file = private_dir / "secret_key.txt"
    if key_file.is_file():
        key = key_file.read_text(encoding="ascii").strip()
        if len(key) >= 32:
            return key
    key = secrets.token_hex(32)
    key_file.write_text(key, encoding="ascii")
    return key


def init_database(private_dir: Path) -> None:
    with database(private_dir) as connection:
        connection.executescript("""
            CREATE TABLE IF NOT EXISTS su_kien (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ngay_su_kien TEXT NOT NULL,
                ngay_ghi TEXT NOT NULL,
                linh_vuc TEXT NOT NULL,
                mo_ta TEXT NOT NULL,
                muc_do TEXT NOT NULL DEFAULT 'Vừa'
            );
            CREATE TABLE IF NOT EXISTS lan_luan_giai (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                loai TEXT NOT NULL,
                thoi_diem TEXT NOT NULL,
                noi_dung_json TEXT NOT NULL,
                sha256 TEXT NOT NULL,
                sha256_truoc TEXT,
                ngay_tao TEXT NOT NULL
            );
        """)


def chart_summary(chart: dict[str, Any]) -> dict[str, Any]:
    rows = chart.get("thong_tin_chung", [])
    info = {str(row[0]): str(row[1]) for row in rows if isinstance(row, list) and len(row) >= 2}
    palaces = chart.get("cung", {})
    star_count = sum(
        len(palace.get(group, []))
        for palace in palaces.values()
        for group in ("chinh_tinh", "tu_hoa", "sat_tinh", "phu_tinh")
    )
    return {"info": info, "palaces": palaces, "star_count": star_count}


def make_anonymous_chart(chart: dict[str, Any]) -> dict[str, Any]:
    copied = json.loads(json.dumps(chart, ensure_ascii=False))
    copied["thong_tin_chung"] = [
        row for row in copied.get("thong_tin_chung", [])
        if len(row) >= 2 and str(row[0]).strip().lower() not in ANONYMOUS_DROP_LABELS
    ]
    copied["_muc_do_rieng_tu"] = (
        "Bản ẩn danh đã loại ngày dương lịch, ngày âm lịch, giờ sinh, tứ trụ và thông tin nhận diện trực tiếp. "
        "Vị trí sao và can chi các cung vẫn có thể giúp suy ngược năm sinh; đây không phải ẩn danh tuyệt đối."
    )
    return copied


def export_payload(anonymous: bool, output_format: str, export_dir: Path = EXPORT_DIR) -> Path:
    if output_format not in {"json", "md"}:
        raise ValueError("Định dạng xuất không được hỗ trợ.")
    chart, display_hash, raw_hash = get_chart_data()
    payload = make_anonymous_chart(chart) if anonymous else chart
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    privacy = "an_danh" if anonymous else "day_du"
    export_dir.mkdir(parents=True, exist_ok=True)

    if output_format == "json":
        target = export_dir / f"la_so_{privacy}_{stamp}.json"
        content = {
            "phien_ban_khuon": "1.0",
            "loi_dan": DISCLAIMER,
            "huong_dan_cho_ai": AI_GUIDANCE,
            "ma_sha256_la_so_hien_thi": display_hash,
            "ma_sha256_du_lieu_goc": raw_hash,
            "du_lieu": payload,
        }
        target.write_text(json.dumps(content, ensure_ascii=False, indent=2), encoding="utf-8")
        return target

    if output_format == "md":
        target = export_dir / f"la_so_{privacy}_{stamp}.md"
        lines = [
            "# Hồ sơ lá số Tử Vi", "", DISCLAIMER, "",
            "## Hướng dẫn cho AI", AI_GUIDANCE, "", "## Thông tin chung", "",
        ]
        lines.extend(f"- **{row[0]}:** {row[1]}" for row in payload.get("thong_tin_chung", []) if len(row) >= 2)
        lines.extend(["", "## Mười hai cung", ""])
        for branch, palace in payload.get("cung", {}).items():
            lines.extend([
                f"### {palace.get('cung', 'Chưa rõ')} — {branch} ({palace.get('can_chi', '')})",
                f"- Chính tinh: {', '.join(star.get('ten', '') for star in palace.get('chinh_tinh', [])) or 'Không có'}",
                f"- Tứ Hóa: {', '.join(star.get('ten', '') for star in palace.get('tu_hoa', [])) or 'Không có'}",
                f"- Sát tinh: {', '.join(star.get('ten', '') for star in palace.get('sat_tinh', [])) or 'Không có'}",
                f"- Phụ tinh: {', '.join(star.get('ten', '') for star in palace.get('phu_tinh', [])) or 'Không có'}",
                f"- Tràng Sinh: {palace.get('trang_sinh', '')}; Tuần/Triệt: {palace.get('tuan_triet', '') or 'Không'}",
                "",
            ])
        lines.extend([
            "## Kiểm tra dữ liệu",
            f"- SHA-256 lá số hiển thị: {display_hash}",
            f"- SHA-256 dữ liệu gốc: {raw_hash}",
        ])
        if anonymous:
            lines.extend(["", f"> {payload.get('_muc_do_rieng_tu', '')}"])
        target.write_text("\n".join(lines), encoding="utf-8")
        return target

    raise ValueError("Định dạng xuất không được hỗ trợ.")


def _same_origin(value: str | None) -> bool:
    if not value:
        return False
    parts = urlsplit(value)
    return parts.scheme == "http" and parts.netloc in ALLOWED_HOSTS


def create_app(private_dir: Path = PRIVATE_DIR, export_dir: Path = EXPORT_DIR) -> Flask:
    app = Flask(__name__)
    app.config["PRIVATE_DIR"] = private_dir
    app.config["EXPORT_DIR"] = export_dir
    app.config["SECRET_KEY"] = load_secret_key(private_dir)
    app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024
    init_database(private_dir)

    @app.before_request
    def guard_local_requests():
        # Lỗi A2: chặn DNS rebinding (Host lạ) và yêu cầu POST từ trang web khác (CSRF).
        if request.host not in ALLOWED_HOSTS:
            abort(403)
        if request.method not in {"GET", "HEAD", "OPTIONS"}:
            origin = request.headers.get("Origin")
            if origin is not None and origin != "null":
                if not _same_origin(origin):
                    abort(403)
            elif not _same_origin(request.headers.get("Referer")):
                abort(403)

    @app.after_request
    def security_headers(response):
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "same-origin"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; img-src 'self' data:; style-src 'self'; "
            "script-src 'none'; form-action 'self'; frame-ancestors 'none'"
        )
        return response

    @app.context_processor
    def common_context():
        return {"disclaimer": DISCLAIMER, "app_version": APP_VERSION}

    @app.route("/")
    def index():
        try:
            chart, display_hash, raw_hash = get_chart_data()
            summary = chart_summary(chart)
            return render_template(
                "index.html", info=summary["info"],
                palace_count=len(summary["palaces"]), star_count=summary["star_count"],
                display_hash=display_hash, raw_hash=raw_hash,
            )
        except SourceDataError as exc:
            return render_template("source_error.html", error=str(exc)), 500

    @app.route("/la-so")
    def la_so():
        try:
            chart, display_hash, raw_hash = get_chart_data()
            summary = chart_summary(chart)
            return render_template(
                "la_so.html", info=summary["info"], palaces=summary["palaces"],
                display_hash=display_hash, raw_hash=raw_hash,
            )
        except SourceDataError as exc:
            return render_template("source_error.html", error=str(exc)), 500

    @app.route("/nhat-ky", methods=["GET", "POST"])
    def nhat_ky():
        if request.method == "POST":
            event_date = request.form.get("ngay_su_kien", "").strip()
            field = request.form.get("linh_vuc", "").strip()
            description = request.form.get("mo_ta", "").strip()
            severity = request.form.get("muc_do", "Vừa").strip()
            try:
                date.fromisoformat(event_date)
            except ValueError:
                flash("Ngày sự kiện không hợp lệ.", "error")
                return redirect(url_for("nhat_ky"))
            if not field or not description:
                flash("Vui lòng nhập lĩnh vực và mô tả sự kiện.", "error")
                return redirect(url_for("nhat_ky"))
            if len(description) > 2000:
                flash("Mô tả không được vượt quá 2.000 ký tự.", "error")
                return redirect(url_for("nhat_ky"))
            with database(current_app.config["PRIVATE_DIR"]) as connection:
                connection.execute(
                    "INSERT INTO su_kien (ngay_su_kien, ngay_ghi, linh_vuc, mo_ta, muc_do) VALUES (?, ?, ?, ?, ?)",
                    (event_date, datetime.now().isoformat(timespec="seconds"), field, description, severity),
                )
            flash("Đã lưu sự kiện vào cơ sở dữ liệu cục bộ trên máy này.", "success")
            return redirect(url_for("nhat_ky"))
        with database(current_app.config["PRIVATE_DIR"]) as connection:
            events = connection.execute(
                "SELECT * FROM su_kien ORDER BY ngay_su_kien DESC, id DESC"
            ).fetchall()
        return render_template("nhat_ky.html", events=events, today=date.today().isoformat())

    @app.route("/xuat", methods=["GET", "POST"])
    def xuat():
        if request.method == "POST":
            anonymous = request.form.get("rieng_tu") == "an_danh"
            output_format = request.form.get("dinh_dang", "json")
            try:
                path = export_payload(anonymous, output_format, current_app.config["EXPORT_DIR"])
            except (SourceDataError, ValueError) as exc:
                flash(str(exc), "error")
                return redirect(url_for("xuat"))
            return send_file(path, as_attachment=True, download_name=path.name)
        return render_template("xuat.html")

    @app.route("/health")
    def health():
        try:
            chart, display_hash, raw_hash = get_chart_data()
            return {
                "status": "ok", "source": "verified",
                "palaces": len(chart.get("cung", {})),
                "display_sha256": display_hash, "raw_sha256": raw_hash,
            }
        except SourceDataError as exc:
            return {"status": "error", "message": str(exc)}, 500

    return app


if __name__ == "__main__":
    # Lỗi A6: chỉ tạo ứng dụng và CSDL khi chạy thật, không tạo khi import trong kiểm thử.
    print(f"Phần mềm luận giải vận trình {APP_VERSION} đang chạy tại http://{HOST}:{PORT}")
    print("Chỉ máy tính này truy cập được. Nhấn Ctrl+C để đóng.")
    create_app().run(host=HOST, port=PORT, debug=False)
