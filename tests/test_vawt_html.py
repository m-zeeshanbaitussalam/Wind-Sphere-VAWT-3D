import unittest
from pathlib import Path

HTML = Path(__file__).resolve().parent.parent / "docs" / "index.html"


class TestWindSphereVAWT(unittest.TestCase):
    def setUp(self):
        self.src = HTML.read_text(encoding="utf-8")

    def test_controls_and_geometry(self):
        for cid in ("wd", "tw", "sc", "ob", "an", "t360", "sp", "sm"):
            self.assertIn(f'id="{cid}"', self.src)
        self.assertIn("bladeGeo", self.src)
        self.assertIn("three.min.js", self.src)
        self.assertNotIn("ignius", self.src.lower())


if __name__ == "__main__":
    unittest.main()
