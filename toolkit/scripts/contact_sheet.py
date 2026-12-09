"""Make an explicitly selected image overview and local selection/hash manifest."""
import argparse
import hashlib
import json
import math
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


def integer(value, name, low, high):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{name} must be an integer in {low}..{high}")
    return value


def color(value):
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", value):
        raise ValueError("Colors must be opaque #RRGGBB")
    return value


def build(job_path, output_dir):
    job_path = Path(job_path).expanduser().resolve(strict=True)
    output_dir = Path(output_dir).expanduser().absolute()
    if output_dir.exists() or output_dir.is_symlink():
        raise FileExistsError("Output directory must be new")
    if not output_dir.parent.is_dir():
        raise ValueError("Create the output parent directory first")
    job = json.loads(job_path.read_text(encoding="utf-8"))
    images = job["images"]
    if not isinstance(images, list) or not 1 <= len(images) <= 200:
        raise ValueError("Explicitly select 1..200 images")
    columns = integer(job["columns"], "columns", 1, 20)
    width = integer(job["cell_width"], "cell_width", 32, 4096)
    height = integer(job["cell_height"], "cell_height", 32, 4096)
    padding = integer(job["padding"], "padding", 0, min(width, height) // 4)
    label_height = integer(job["label_height"], "label_height", 1, height // 2)
    if width <= 2 * padding or height <= 2 * padding + label_height:
        raise ValueError("No space remains for thumbnails")
    size = (columns * width, math.ceil(len(images) / columns) * height)
    if size[0] * size[1] > 40_000_000:
        raise ValueError("Overview canvas exceeds 40 million pixels")
    font_path = (job_path.parent / Path(job["font_path"]).expanduser()).resolve(strict=True)
    font = ImageFont.truetype(str(font_path), integer(job["font_size"], "font_size", 1, 512))
    background, foreground = color(job["background"]), color(job["text_color"])
    canvas = Image.new("RGB", size, background)
    draw = ImageDraw.Draw(canvas)
    manifest = {"size_px": size, "columns": columns, "font_file": font_path.name,
                "font_sha256": hashlib.sha256(font_path.read_bytes()).hexdigest(),
                "items": [], "status": "overview only; selection, data and brand review remain human decisions"}
    for index, item in enumerate(images):
        path = (job_path.parent / Path(item["path"]).expanduser()).resolve(strict=True)
        label = item["label"]
        if not isinstance(label, str) or not label.strip() or any(ord(c) < 32 for c in label):
            raise ValueError("Each thumbnail needs a nonempty single-line label")
        reason = item.get("reason", "")
        if not isinstance(reason, str):
            raise ValueError("Selection reason must be text")
        bounds = draw.textbbox((0, 0), label, font=font, anchor="lt")
        if bounds[2] - bounds[0] > width - 2 * padding or bounds[3] - bounds[1] > label_height:
            raise ValueError(f"Label does not fit; shorten it or enlarge the cell: {label}")
        with Image.open(path) as source:
            if source.format not in ("PNG", "JPEG") or getattr(source, "n_frames", 1) != 1:
                raise ValueError("Use single-frame PNG/JPEG previews")
            original_size = source.size
            preview = ImageOps.exif_transpose(source).convert("RGBA")
        display_size = preview.size
        preview.thumbnail((width - 2 * padding, height - 2 * padding - label_height), Image.Resampling.LANCZOS)
        cell_x, cell_y = index % columns * width, index // columns * height
        x, y = cell_x + (width - preview.width) // 2, cell_y + padding
        canvas.paste(preview, (x, y), preview.getchannel("A"))
        draw.text((cell_x + padding - bounds[0], cell_y + height - padding - label_height),
                  label, font=font, fill=foreground, anchor="lt")
        manifest["items"].append({"index": index + 1, "label": label, "reason": reason,
            "source_file": path.name, "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "original_size_px": original_size, "oriented_size_px": display_size,
            "thumbnail_rect_px": [x, y, x + preview.width, y + preview.height]})
    # All decoding/layout validation completes before any output is written.
    output_dir.mkdir(exist_ok=False)
    with (output_dir / "overview.png").open("xb") as stream:
        canvas.save(stream, format="PNG")
    with (output_dir / "selection.json").open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    return output_dir


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(build(args.job, args.output_dir))
    except (ValueError, TypeError, KeyError, OSError) as exc:
        parser.exit(1, f"FAIL: {exc}\n")
