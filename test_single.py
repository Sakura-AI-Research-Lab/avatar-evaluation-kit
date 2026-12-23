"""End-to-end checks for the single-output study, using synthetic masks only."""
import csv
import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import make_demo


def cli(script, *args):
    return subprocess.run(
        [sys.executable, "-B", str(Path(__file__).with_name(script)), *args],
        capture_output=True, text=True,
    )


class SingleTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "study"
        make_demo.make(self.root, single=True)
        self.ref = self.root / "reference"
        self.final = self.root / "final"
        self.out = self.root / "scores.csv"

    def report(self, *options):
        done = cli("score.py", self.root, "--single", *options, "-o", self.out)
        self.assertEqual(done.returncode, 0, done.stderr)
        with self.out.open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
        by_view = {row["view"]: row for row in rows}
        self.assertEqual(len(rows), len(by_view))
        for row in rows:
            self.assertEqual(row["output_available"], "true")
        return by_view

    def reject(self, *options):
        done = cli("score.py", self.root, *options, "-o", self.out)
        self.assertNotEqual(done.returncode, 0)
        self.assertNotIn("Traceback", done.stderr)
        self.assertFalse(self.out.exists())

    def test_generator_and_unavailable_references(self):
        copy = self.root.parent / "from-cli"
        done = cli("make_demo.py", copy, "--single")
        self.assertEqual(done.returncode, 0, done.stderr)
        expected = {"SYNTHETIC.txt", "reference/front.pgm", "final/front.pgm",
                    "final/side.pgm", "final/back.pgm"}
        self.assertEqual({p.relative_to(copy).as_posix() for p in copy.rglob("*") if p.is_file()}, expected)
        for name in expected:
            self.assertEqual((copy / name).read_bytes(), (self.root / name).read_bytes())
        rows = self.report()
        self.assertEqual(set(rows), {"front", "side", "back"})
        self.assertTrue(all(row["synthetic"] == "true" for row in rows.values()))
        self.assertEqual(rows["front"]["iou"], "0.9379")
        self.assertEqual(rows["front"]["missing_reason"], "")
        self.assertEqual(rows["front"]["reference_available"], "true")
        self.assertEqual(rows["front"]["comparable"], "true")
        for view in ("side", "back"):
            self.assertEqual(rows[view]["iou"], "NA")
            self.assertEqual(rows[view]["reference_available"], "false")
            self.assertEqual(rows[view]["comparable"], "false")
            self.assertEqual(rows[view]["missing_reason"], "no_reference")

    def test_held_out_views_and_repeatable_exclusions(self):
        for view in ("side", "back"):
            shutil.copyfile(self.final / (view + ".pgm"), self.ref / (view + ".pgm"))
        rows = self.report()
        for view in ("side", "back"):
            self.assertEqual(rows[view]["iou"], "1.0000")
            self.assertEqual(rows[view]["missing_reason"], "")
        self.out.unlink()
        rows = self.report("--not-comparable", "side", "--not-comparable", "back")
        for view in ("side", "back"):
            self.assertEqual(rows[view]["reference_available"], "true")
            self.assertEqual(rows[view]["comparable"], "false")
            self.assertEqual(rows[view]["iou"], "NA")
            self.assertEqual(rows[view]["missing_reason"], "not_comparable")

    def test_required_masks_and_front_only(self):
        for mask in [self.ref / "front.pgm", *sorted(self.final.glob("*.pgm"))]:
            with self.subTest(mask=mask):
                data = mask.read_bytes()
                mask.unlink()
                self.reject("--single")
                mask.write_bytes(data)
        (self.final / "side.pgm").unlink()
        (self.final / "back.pgm").unlink()
        rows = self.report("--front-only")
        self.assertEqual(set(rows), {"front"})
        self.assertEqual(rows["front"]["scope"], "front_only")
        self.assertEqual(rows["front"]["iou"], "0.9379")

    def test_invalid_flags(self):
        self.reject("--single", "--not-comparable", "back")
        self.reject("--single", "--front-only", "--not-comparable", "side")
        # A valid paired dataset makes sure the flag itself causes rejection.
        self.root = self.root.parent / "paired"
        make_demo.make(self.root)
        self.reject("--front-only")
        self.reject("--region", "hair")

    def test_one_held_out_view_and_unmatched_front(self):
        shutil.copyfile(self.final / "side.pgm", self.ref / "side.pgm")
        rows = self.report("--not-comparable", "front")
        self.assertEqual(rows["front"]["missing_reason"], "not_comparable")
        self.assertEqual(rows["front"]["iou"], "NA")
        self.assertEqual(rows["side"]["iou"], "1.0000")
        self.assertEqual(rows["back"]["missing_reason"], "no_reference")

    def test_front_dimensions_and_bad_optional_reference(self):
        other = self.ref / "side.jpg"
        other.write_bytes(b"unsupported")
        self.reject("--single")
        other.unlink()
        (self.ref / "front.pgm").write_bytes(b"P5\n2 1\n255\n\x00\xff")
        self.reject("--single")

    def test_zero_is_measured_and_motion_is_not(self):
        (self.ref / "front.pgm").write_bytes(b"P5\n2 1\n255\n\x00\xff")
        (self.final / "front.pgm").write_bytes(b"P5\n2 1\n255\n\xff\x00")
        rows = self.report("--front-only", "--region", "hair")
        self.assertEqual(rows["front"]["iou"], "0.0000")
        self.assertEqual(rows["front"]["region"], "hair")
        self.assertEqual(rows["front"]["missing_reason"], "")
        done = cli("score.py", self.root, "--single", "--front-only")
        self.assertIn("Motion clipping and cleanup time = NA", done.stdout)

    @unittest.skipUnless(importlib.util.find_spec("PIL"), "PNG tests need optional Pillow")
    def test_front_alpha_and_mixed_formats(self):
        from PIL import Image
        source = self.ref / "front.pgm"
        with Image.open(source) as alpha:
            rgb = Image.new("RGBA", alpha.size, (173, 45, 122, 255))
            rgb.putalpha(alpha)
            rgb.save(source.with_suffix(".png"))
        source.unlink()
        self.assertEqual(self.report()["front"]["iou"], "0.9379")

    def test_duplicate_bad_and_mismatched_masks(self):
        duplicate = self.final / "back.png"
        duplicate.write_bytes(b"duplicate")
        self.reject("--single")
        duplicate.unlink()
        for invalid in (b"invalid", b"P5\n2 1\n255\n\x00\x00"):
            (self.final / "side.pgm").write_bytes(invalid)
            self.reject("--single")
        (self.final / "side.pgm").write_bytes(b"P5\n2 1\n255\n\x00\xff")
        shutil.copyfile(self.ref / "front.pgm", self.ref / "side.pgm")
        self.reject("--single")

    def test_no_overwrite(self):
        self.out.write_bytes(b"keep")
        done = cli("score.py", self.root, "--single", "-o", self.out)
        self.assertNotEqual(done.returncode, 0)
        self.assertEqual(self.out.read_bytes(), b"keep")


if __name__ == "__main__":
    unittest.main()
