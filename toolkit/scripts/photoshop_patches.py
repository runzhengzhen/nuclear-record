"""Create local donor-texture PNG layers for the Photoshop composition recipe.

Adapted from the historical Pillow patch helper. No built-in photos or coordinates.
Requires Pillow; originals are read only and existing outputs are refused.
"""
import argparse
import json
import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps


def box(value, size, name):
    if (not isinstance(value, list) or len(value) != 4
            or not all(type(v) is int for v in value)
            or not (0 <= value[0] < value[2] <= size[0] and 0 <= value[1] < value[3] <= size[1])):
        raise ValueError(name + " must be an integer rectangle inside the image")
    return tuple(value)


def make_patch(source, spec):
    donor = box(spec["donor_box_px"], source.size, "donor_box_px")
    target = box(spec["target_box_px"], source.size, "target_box_px")
    polygon = spec["polygon_px"]
    if (not isinstance(polygon, list) or len(polygon) < 3
            or not all(isinstance(p, list) and len(p) == 2 and all(type(v) is int for v in p)
                       and 0 <= p[0] <= source.width and 0 <= p[1] <= source.height for p in polygon)):
        raise ValueError("polygon_px requires at least three integer points within the canvas")
    feather = spec.get("feather_px", 0)
    if type(feather) not in (int, float) or not math.isfinite(feather) or feather < 0:
        raise ValueError("feather_px must be finite and nonnegative")
    if type(spec.get("mirror", False)) is not bool:
        raise ValueError("mirror must be boolean")
    texture = source.convert("RGBA").crop(donor)
    if spec.get("mirror", False):
        texture = ImageOps.mirror(texture)
    texture = texture.resize((target[2] - target[0], target[3] - target[1]), Image.Resampling.LANCZOS)
    layer = Image.new("RGBA", source.size)
    layer.paste(texture, target[:2])
    mask = Image.new("L", source.size)
    ImageDraw.Draw(mask).polygon([tuple(p) for p in polygon], fill=255)
    if feather:
        mask = mask.filter(ImageFilter.GaussianBlur(feather))
    # Keep original transparency and avoid opaque black outside the donor texture.
    layer.putalpha(ImageChops.multiply(layer.getchannel("A"), mask))
    return layer


def output_path(base, value):
    path = base / value
    if path.suffix.lower() != ".png":
        raise ValueError("Patch and preview outputs must be PNG")
    path = path.parent.resolve(strict=True) / path.name
    if path.exists() or path.is_symlink():
        raise FileExistsError("Refusing existing output: " + str(path))
    return path


def build(job_path):
    job_path = Path(job_path).resolve(strict=True)
    job = json.loads(job_path.read_text(encoding="utf-8"))
    source_path = (job_path.parent / job["source_image"]).resolve(strict=True)
    if not isinstance(job["patches"], list) or not job["patches"]:
        raise ValueError("patches must be a nonempty array")
    outputs = [output_path(job_path.parent, p["output_png"]) for p in job["patches"]]
    preview = output_path(job_path.parent, job["output_preview"]) if job.get("output_preview") else None
    all_outputs = outputs + ([preview] if preview else [])
    if len(set(all_outputs)) != len(all_outputs) or source_path in all_outputs:
        raise ValueError("Duplicate output or source/output alias")
    with Image.open(source_path) as image:
        source = image.convert("RGBA")
        layers = [make_patch(source, spec) for spec in job["patches"]]
    composite = source.copy()
    for layer in layers:
        composite.alpha_composite(layer)
    for path, image in list(zip(outputs, layers)) + ([(preview, composite)] if preview else []):
        with path.open("xb") as stream:
            image.save(stream, format="PNG")
    return {"patches": [str(p) for p in outputs], "preview": str(preview) if preview else None,
            "meaning": "derived local image layers; inspect visually and retain the original",
            "review_status": "not_visually_reviewed"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(build(args.job), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.exit(1, "FAIL: " + str(error) + "\n")
