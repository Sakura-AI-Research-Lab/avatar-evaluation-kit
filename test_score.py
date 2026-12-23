import csv
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import make_demo
import score


class PilotTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.data = Path(temp.name) / "inputs"
        make_demo.make(self.data)
        self.csv = self.data / "measurements.csv"
        self.testmask = self.data / "synthetic_01" / "first" / "side.pgm"

    def test_known_iou(self):
        self.assertAlmostEqual(score.iou(bytes([1, 1, 0]), bytes([0, 1, 1])), 1 / 3)
        self.assertEqual(score.iou(bytes([1, 0]), bytes([0, 1])), 0)

    def test_pair(self):
        result = score.compare(self.data)["synthetic_01"]
        self.assertEqual(result["front_iou"][0], 1)
        self.assertLess(result["front_iou"][1], 1)
        self.assertEqual(result["back_iou"][1], 1)
        self.assertLess(*result["side_iou"])
        self.assertEqual(result["clip_percent"], [10, 4])
        self.assertEqual(result["edit_minutes"], [15, 8.5])

    def test_bad_observations(self):
        valid = self.csv.read_text(encoding="utf-8")
        for bad in ("100,101,8", "0,0,2", "90,4,8", "100,4,nan", "100,4,-1"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.csv.write_text(valid.replace("100,4,8.5", bad), encoding="utf-8")
                score.compare(self.data)
        for bad in (valid.replace("revised", "first"), valid.split("synthetic_01,revised")[0],
                    valid.replace("synthetic_01", "../bad")):
            with self.assertRaises(ValueError):
                self.csv.write_text(bad, encoding="utf-8")
                score.compare(self.data)

    def test_bad_images(self):
        for data in (b"P5\n2 1\n255\n\x00\xff", b"P5\n2 1\n255\n\x00",
                     b"P5\n32 32\n255\n" + bytes(1024), b"P5\ninvalid"):
            self.testmask.write_bytes(data)
            with self.assertRaises(ValueError):
                score.compare(self.data)
        self.testmask.unlink()
        with self.assertRaises(ValueError):
            score.compare(self.data)

    def test_header(self):
        self.testmask.write_bytes(b"P5\r\n# test\r\n2 1\r\n255\r\n\x0a\xff")
        self.assertEqual(score.read_pgm(self.testmask), ((2, 1), b"\x0a\xff"))

    @unittest.skipUnless(importlib.util.find_spec("PIL"), "PNG tests need optional Pillow")
    def test_png(self):
        from PIL import Image
        frame = self.testmask.with_suffix(".png")
        with Image.open(self.testmask) as source:
            source.save(frame)
            rgba = Image.new("RGBA", source.size, (99, 40, 10, 255))
            rgba.putalpha(source)
        expected = score.read_pgm(self.testmask)
        self.assertEqual(score.read_png(frame), expected)
        rgba.save(frame)
        self.assertEqual(score.read_png(frame), expected)
        with self.assertRaises(ValueError):
            score.compare(self.data)
        self.testmask.unlink()
        self.assertLess(*score.compare(self.data)["synthetic_01"]["side_iou"])

    def test_cli_and_no_overwrite(self):
        dest = self.data / "out.csv"
        cmd = [sys.executable, "-B", str(Path(__file__).with_name("score.py")), str(self.data), "-o", str(dest)]
        done = subprocess.run(cmd, check=True, capture_output=True, text=True)
        self.assertIn("Synthetic", done.stdout)
        with dest.open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(rows[-1]["change"], "-6.50")
        self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main()
