"""Synthetic votes only. No real artworks or projects are evaluated."""
import csv
from pathlib import Path
import tempfile
import unittest

import review


class ReviewTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.sheet = Path(temp.name) / "votes.csv"
        self.rows = list(review.read_sheet(review.TEMPLATE))
        for row in self.rows:
            row.update(asset_id="sample", reviewer_id="reviewer", decision="pass", evidence="fixture")

    def evaluate(self):
        with self.sheet.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=review.FIELDS)
            writer.writeheader()
            writer.writerows(self.rows)
        return review.summarize(self.sheet)

    def test_english_template_matches_chinese_scoring(self):
        reference = self.evaluate()
        en = list(review.read_sheet(review.EN_TEMPLATE))
        self.assertEqual(len(en), 30)
        for zh, row in zip(self.rows, en):
            self.assertEqual((zh["category"], zh["check_id"]), (row["category"], row["check_id"]))
            self.assertNotEqual(zh["criterion"], row["criterion"])
            zh["criterion"] = row["criterion"]
        self.assertEqual(self.evaluate(), reference)
        self.test_protocol_example()

    def test_mixed_or_edited_criteria(self):
        self.rows[1]["criterion"] = list(review.read_sheet(review.EN_TEMPLATE))[1]["criterion"]
        with self.assertRaises(ValueError):
            self.evaluate()
        self.rows[1]["criterion"] += " changed"
        with self.assertRaises(ValueError):
            self.evaluate()

    def test_full(self):
        scores, total, unmet = self.evaluate()
        self.assertEqual((scores["front"], total, unmet), (50, 100, []))

    def test_protocol_example(self):
        # Four, four, five, four, four, three. Editing hair colour alone
        # cannot replace an actual change to the bangs or expression.
        for index in (4, 9, 19, 24, 26, 27):
            self.rows[index]["decision"] = "fail"
        scores, total, unmet = self.evaluate()
        self.assertEqual((scores["front"], total), (42, 77))
        self.assertEqual(unmet, ["neither bangs nor expression editable"])

    def test_pending(self):
        self.rows[-1].update(decision="", evidence="")
        scores, total, unmet = self.evaluate()
        self.assertEqual(scores["front"], 50)
        self.assertIsNone(scores["editability"])
        self.assertIsNone(total)
        self.assertIsNone(unmet)

    def test_consistency_minimum(self):
        for row in self.rows[20:22]:
            row["decision"] = "fail"
        _, total, unmet = self.evaluate()
        self.assertEqual((total, unmet), (90, ["consistency < 20"]))

    def test_bad_sheet(self):
        original = self.rows[0].copy()
        for change in (dict(evidence=""), dict(decision="maybe"), dict(reviewer_id="other"),
                       dict(asset_id=""), dict(criterion="altered"), self.rows[1]):
            self.rows[0] = {**original, **change}
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.evaluate()
        self.rows.pop(0)
        with self.assertRaises(ValueError):
            self.evaluate()
