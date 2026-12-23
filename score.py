"""Compare two versions of a rigged avatar against three reference silhouettes."""
import argparse
import csv
import math
from pathlib import Path
import re

VIEWS = ("front", "side", "back")
VERSIONS = ("first", "revised")
COLUMNS = ("character", "version", "frames", "clipped_frames", "edit_minutes")
THRESHOLD = bytes(int(i >= 128) for i in range(256))


def read_pgm(path):
    """Read a single binary P5 image. A whitespace pixel must survive parsing."""
    data = path.read_bytes()
    gap = rb"(?:\s|#[^\n]*\n)+"
    head = re.match(rb"P5" + gap + rb"(\d+)" + gap + rb"(\d+)" + gap + rb"255\s", data)
    if not head:
        raise ValueError(f"{path} requires binary P5 with a maximum value of 255")
    width, height = map(int, head.groups())
    pixels = data[head.end():]
    if data[head.end()-1:head.end()+1] == b"\r\n" and len(pixels) == width * height + 1:
        pixels = pixels[1:]
    if not width or not height or len(pixels) != width * height:
        raise ValueError(f"Wrong image size or byte count in {path}")
    return (width, height), pixels


def read_png(path):
    try:
        from PIL import Image
    except ImportError:
        raise ValueError("For PNG support run python -m pip install -r requirements.txt") from None
    with Image.open(path, formats=["PNG"]) as image:
        if getattr(image, "is_animated", False):
            raise ValueError(f"Expected a still PNG in {path}")
        rgba = image.convert("RGBA")
        alpha = rgba.getchannel("A")
        if alpha.getextrema()[0] < 255:
            return image.size, alpha.tobytes()
        if image.convert("RGB").convert("HSV").getchannel("S").getextrema()[1] != 0:
            raise ValueError(f"Expected a grayscale PNG in {path}")
        return image.size, image.convert("L").tobytes()


def mask(folder, view):
    paths = [folder / (view + ext) for ext in (".pgm", ".png")]
    found = [p for p in paths if p.is_file()]
    if len(found) != 1:
        raise ValueError(f"Supply exactly one {view}.pgm or {view}.png in {folder}")
    path = found[0]
    size, raw = read_pgm(path) if path.suffix == ".pgm" else read_png(path)
    bits = raw.translate(THRESHOLD)
    if 0 not in bits or 1 not in bits:
        raise ValueError(f"Mask must contain both foreground and background in {path}")
    return size, bits


def iou(reference, rendered):
    intersect = sum(a & b for a, b in zip(reference, rendered))
    union = reference.count(1) + rendered.count(1) - intersect
    return intersect / union


def observations(root):
    groups = {}
    with (root / "measurements.csv").open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if tuple(reader.fieldnames or ()) != COLUMNS:
            raise ValueError("Expected measurements.csv header " + ",".join(COLUMNS))
        for row in reader:
            where = f"measurements.csv line {reader.line_num}"
            if None in row or None in row.values():
                raise ValueError(f"{where} has missing or extra columns")
            name, version, frames, clipped, minutes = (row[k].strip() for k in COLUMNS)
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", name):
                raise ValueError(f"{where} needs an ID like avatar_01")
            if version not in VERSIONS or version in groups.get(name, {}):
                raise ValueError(f"{where} needs one row per version (first, revised) for {name}")
            try:
                frames, clipped, minutes = int(frames), int(clipped), float(minutes)
            except ValueError:
                raise ValueError(f"{where} needs integer frame counts and numeric minutes") from None
            if frames <= 0 or not 0 <= clipped <= frames or not math.isfinite(minutes) or minutes < 0:
                raise ValueError(f"{where} has invalid frame counts or minutes")
            groups.setdefault(name, {})[version] = (frames, clipped, minutes)
    if not groups:
        raise ValueError("No observations in measurements.csv")
    for name, rows in groups.items():
        if len(rows) != 2 or rows["first"][0] != rows["revised"][0]:
            raise ValueError(f"{name} needs first and revised rows with equal frame counts")
    return groups


def compare(root):
    results = {}
    for name, rows in observations(root).items():
        metrics = {}
        for view in VIEWS:
            size, ref = mask(root / name / "reference", view)
            values = []
            for version in VERSIONS:
                dims, pixels = mask(root / name / version, view)
                if size != dims:
                    raise ValueError(f"{name}/{version}/{view} is {dims}, expected {size}")
                values.append(iou(ref, pixels))
            metrics[view + "_iou"] = values
        pairs = [rows[v] for v in VERSIONS]
        metrics["frames"] = [f for f, c, m in pairs]
        metrics["clipped_frames"] = [c for f, c, m in pairs]
        metrics["clip_percent"] = [100 * c / f for f, c, m in pairs]
        metrics["edit_minutes"] = [m for f, c, m in pairs]
        results[name] = metrics
    return results


def report(results):
    for name, metrics in results.items():
        for label, (first, revised) in metrics.items():
            precision = 4 if label.endswith("_iou") else 0 if label.endswith("frames") else 2
            yield (name, label, *(f"{v:.{precision}f}" for v in (first, revised, revised - first)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Folder containing measurements.csv and character folders")
    parser.add_argument("-o", "--output", type=Path, help="Write a new CSV without overwriting an existing file")
    args = parser.parse_args()
    try:
        rows = list(report(compare(args.folder)))
        header = ("character", "metric", "first", "revised", "change")
        if args.output:
            with args.output.open("x", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                writer.writerow(header)
                writer.writerows(rows)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    if (args.folder / "SYNTHETIC.txt").is_file():
        print("Synthetic test data only. No avatar experiments were run.")
    width = max(len(row[0]) for row in rows + [header])
    for name, metric, a, b, delta in [header] + rows:
        print(f"{name:<{width}}  {metric:<15} {a:>10} {b:>10} {delta:>10}")
    print("Change = revised minus first. Clip rate changes are in percentage points.")


if __name__ == "__main__":
    main()
