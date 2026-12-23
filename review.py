"""Summarize one anonymous manual review under the TOON-01 draft rubric."""
import argparse
import csv
from pathlib import Path

WEIGHTS = {"expression": 15, "hair": 15, "color": 10, "outline": 10,
           "consistency": 25, "editability": 25}
FIELDS = ("asset_id", "reviewer_id", "category", "check_id", "criterion",
          "decision", "evidence", "notes")
TEMPLATE = Path(__file__).with_name("review-template.csv")
EN_TEMPLATE = TEMPLATE.with_name("review-template.en.csv")


def read_sheet(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("Expected the header from a bundled review template")
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Wrong column count at line {reader.line_num}")
            yield {k: v.strip() for k, v in row.items()}


def summarize(path):
    """A blank vote is pending. Only complete groups of five earn a subtotal."""
    keys = {(c, str(n)) for c in WEIGHTS for n in range(1, 6)}
    # Preserve compatibility with older copies that ship only the Chinese sheet.
    templates = []
    for source in (TEMPLATE, EN_TEMPLATE):
        if not source.is_file():
            continue
        records = list(read_sheet(source))
        checks = {(r["category"], r["check_id"]): r["criterion"] for r in records}
        if set(checks) != keys or len(records) != len(keys) or not all(checks.values()):
            raise ValueError(f"Incomplete review template {source.name}")
        templates.append(checks)
    if not templates:
        raise ValueError("Keep a bundled review template next to review.py")
    identities = set()
    votes = {}
    for row in read_sheet(path):
        key = (row["category"], row["check_id"])
        templates = [t for t in templates if t.get(key) == row["criterion"]]
        if key in votes or not templates:
            raise ValueError(f"Duplicate, unknown or altered check {key}")
        identities.add((row["asset_id"], row["reviewer_id"]))
        vote = row["decision"].lower()
        if vote not in ("", "pass", "fail"):
            raise ValueError(f"Use pass, fail or a blank for {key}")
        if vote and not row["evidence"]:
            raise ValueError(f"Provide evidence for {key}")
        votes[key] = vote
    if votes.keys() != keys:
        raise ValueError("Keep all 30 rows. Leave pending decisions blank.")
    if len(identities) != 1 or not all(next(iter(identities))):
        raise ValueError("Use one nonempty asset_id and reviewer_id throughout this sheet")

    scores = {}
    for category, weight in WEIGHTS.items():
        group = [votes[category, str(n)] for n in range(1, 6)]
        scores[category] = group.count("pass") * weight // 5 if all(group) else None
    front = [scores[c] for c in ("expression", "hair", "color", "outline")]
    scores["front"] = sum(front) if None not in front else None
    if None in scores.values():
        return scores, None, None

    total = sum(scores[c] for c in WEIGHTS)
    unmet = []
    for label, value, minimum in (("total", total, 75), ("front", scores["front"], 35),
                                  ("consistency", scores["consistency"], 20),
                                  ("editability", scores["editability"], 15)):
        if value < minimum:
            unmet.append(f"{label} < {minimum}")
    if "pass" not in (votes["editability", "2"], votes["editability", "3"]):
        unmet.append("neither bangs nor expression editable")
    return scores, total, unmet


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sheet", type=Path, help="Filled copy of review-template.en.csv or review-template.csv")
    args = parser.parse_args()
    try:
        scores, total, unmet = summarize(args.sheet)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    for name, limit in {**WEIGHTS, "front": 50}.items():
        value = scores[name]
        print(f"{name:<14} {value if value is not None else 'NA'}/{limit}")
    if total is None:
        print("Total = NA (pending decisions)")
    else:
        print(f"Total = {total}/100")
        print("Unmet rubric conditions = " + (", ".join(unmet) if unmet else "none"))
    print("One sheet only. Verify the 3D project and adjudicate blind reviews separately.")


if __name__ == "__main__":
    main()
