import unittest

from app import (
    DISPLAY_DATA_FILE, RAW_DATA_FILE, EXPECTED_GIT_BLOBS,
    export_payload, get_chart_data, git_blob_sha1, make_anonymous_chart,
)


class SourceDataTests(unittest.TestCase):
    def test_source_git_blob_hashes_match(self):
        for path in (DISPLAY_DATA_FILE, RAW_DATA_FILE):
            self.assertEqual(git_blob_sha1(path.read_bytes()), EXPECTED_GIT_BLOBS[path.name])

    def test_chart_has_twelve_palaces(self):
        chart, display_hash, raw_hash = get_chart_data()
        self.assertEqual(len(chart["cung"]), 12)
        self.assertEqual(len(display_hash), 64)
        self.assertEqual(len(raw_hash), 64)

    def test_anonymous_export_removes_solar_date(self):
        chart, _, _ = get_chart_data()
        anonymous = make_anonymous_chart(chart)
        labels = [row[0] for row in anonymous["thong_tin_chung"]]
        self.assertNotIn("Dương lịch", labels)
        self.assertIn("Tứ trụ", labels)
        self.assertIn("_muc_do_rieng_tu", anonymous)

    def test_export_markdown_contains_disclaimer(self):
        path = export_payload(True, "md")
        try:
            content = path.read_text(encoding="utf-8")
            self.assertIn("không khẳng định", content)
            self.assertIn("Hướng dẫn cho AI", content)
        finally:
            path.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
