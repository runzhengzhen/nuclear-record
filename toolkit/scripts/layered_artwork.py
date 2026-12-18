"""Export full-canvas raster layers and local-font text as PSD, SVG and previews.

Adapted from historical cover delivery code. PSD text is rasterized; SVG text
remains text. This offline tool does not call Photoshop or an MCP server.
"""
import argparse
import base64
import hashlib
import io
import json
import re
import struct
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)


def integer(value, label, minimum=1, maximum=30000):
    if type(value) is not int or not minimum <= value <= maximum:
        raise ValueError(f"{label} must be an integer in {minimum}..{maximum}")
    return value


def label(value):
    if not isinstance(value, str) or not value.strip() or any(
        ord(c) < 32 or 0xD800 <= ord(c) <= 0xDFFF or ord(c) in (0xFFFE, 0xFFFF)
        for c in value
    ):
        raise ValueError("Names and single-line text must contain valid printable text")
    return value


def color(value):
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise ValueError("Colors must be opaque #RRGGBB values")
    return value


def png_bytes(image):
    stream = io.BytesIO()
    image.save(stream, format="PNG")
    return stream.getvalue()


def sticker(image, options):
    """Alpha outline and offset shadow on the same canvas; no subject detection."""
    radius = integer(options["outline_px"], "outline_px", 1, 100)
    blur = integer(options["shadow_blur_px"], "shadow_blur_px", 0, 100)
    opacity = integer(options["shadow_opacity_percent"], "shadow_opacity_percent", 0, 100)
    dx = integer(options["shadow_dx"], "shadow_dx", -1000, 1000)
    dy = integer(options["shadow_dy"], "shadow_dy", -1000, 1000)
    outline_alpha = image.getchannel("A").filter(ImageFilter.MaxFilter(2 * radius + 1))
    shadow = Image.new("RGBA", image.size, color(options["shadow_color"]))
    shadow.putalpha(outline_alpha.filter(ImageFilter.GaussianBlur(blur)).point(
        lambda value: round(value * opacity / 100)))
    result = Image.new("RGBA", image.size)
    result.alpha_composite(shadow, (dx, dy))
    edge = Image.new("RGBA", image.size, color(options["outline_color"]))
    edge.putalpha(outline_alpha)
    result.alpha_composite(edge)
    result.alpha_composite(image)
    return result


def psd_bytes(layers, merged):
    """PSD v1, RGB/8, normal RGBA pixel layers, raw channel compression.

    Layers arrive bottom to top. Unicode names use the PSD 'luni' block.
    The opaque merged preview must correspond to the supplied layers.
    """
    pack = lambda fmt, *values: struct.pack(">" + fmt, *values)
    records, pixels = io.BytesIO(), io.BytesIO()
    records.write(pack("h", len(layers)))
    for name, image in reversed(layers):
        x0, y0, x1, y1 = image.getchannel("A").getbbox() or (0, 0, 1, 1)
        cropped = image.crop((x0, y0, x1, y1))
        records.write(pack("iiiiH", y0, x0, y1, x1, 4))
        for channel_id in (0, 1, 2, -1):
            records.write(pack("hI", channel_id, 2 + cropped.width * cropped.height))
        records.write(b"8BIMnorm" + bytes((255, 0, 0, 0)))
        legacy = name.encode("ascii", errors="replace")[:255]
        pascal = bytes((len(legacy),)) + legacy
        pascal += bytes((-len(pascal)) % 4)
        unicode_name = name.encode("utf-16-be")
        unicode_data = pack("I", len(unicode_name) // 2) + unicode_name
        extra = pack("II", 0, 0) + pascal
        extra += b"8BIMluni" + pack("I", len(unicode_data)) + unicode_data
        extra += bytes(len(unicode_data) % 2)
        records.write(pack("I", len(extra)) + extra)
        for channel in "RGBA":
            pixels.write(pack("H", 0) + cropped.getchannel(channel).tobytes())
    layer_info = records.getvalue() + pixels.getvalue()
    layer_info += bytes(len(layer_info) % 2)
    layer_mask = pack("I", len(layer_info)) + layer_info + pack("I", 0)
    header = b"8BPS" + pack("H", 1) + bytes(6)
    header += pack("HIIHH", 3, merged.height, merged.width, 8, 3)
    composite = merged.convert("RGB")
    return (header + pack("II", 0, 0) + pack("I", len(layer_mask)) + layer_mask
            + pack("H", 0) + b"".join(composite.getchannel(c).tobytes() for c in "RGB"))


def export(job_path, output_dir):
    job_path = Path(job_path).expanduser().resolve(strict=True)
    output_dir = Path(output_dir).expanduser().absolute()
    if output_dir.exists() or output_dir.is_symlink():
        raise FileExistsError("Output directory must be new")
    if not output_dir.parent.is_dir():
        raise ValueError("Create the output parent directory first")
    job = json.loads(job_path.read_text(encoding="utf-8"))
    width = integer(job["width"], "width")
    height = integer(job["height"], "height")
    if width * height > 16_000_000:
        raise ValueError("This in-memory exporter supports at most 16 million canvas pixels")
    images, texts = job.get("layers", []), job.get("texts", [])
    if not isinstance(images, list) or not isinstance(texts, list):
        raise ValueError("layers and texts must be lists")
    if len(images) + len(texts) > 100:
        raise ValueError("This in-memory exporter supports at most 100 supplied layers/texts")
    background = color(job["background"])
    layers = [("Background", Image.new("RGBA", (width, height), background))]
    manifest = {"size_px": [width, height], "background": background,
                "layer_order": "bottom_to_top", "layers": [], "typography": [],
                "psd_text": "rasterized", "svg_text": "native, requires installed matching fonts",
                "color": "RGB/8; no embedded ICC profile; review before final delivery"}
    root = ET.Element(f"{{{SVG}}}svg", {"width": str(width), "height": str(height),
                                      "viewBox": f"0 0 {width} {height}"})
    ET.SubElement(root, f"{{{SVG}}}rect", {"width": str(width), "height": str(height), "fill": background})
    names = {"Background"}

    def unique_name(value):
        name = label(value)
        if name in names:
            raise ValueError(f"Duplicate layer name: {name}")
        names.add(name)
        return name

    def local_file(value):
        return (job_path.parent / Path(value).expanduser()).resolve(strict=True)

    for item in images:
        name, path = unique_name(item["name"]), local_file(item["path"])
        with Image.open(path) as source:
            if source.format not in ("PNG", "JPEG") or getattr(source, "n_frames", 1) != 1:
                raise ValueError("Use single-frame PNG/JPEG layers")
            if source.size != (width, height):
                raise ValueError("Every raster layer must match the canvas dimensions")
            image = source.convert("RGBA")
        if "sticker" in item:
            image = sticker(image, item["sticker"])
        layers.append((name, image))
        manifest["layers"].append({"name": name, "source_file": path.name,
                                   "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                                   "alpha_bounds_px": image.getchannel("A").getbbox(),
                                   "sticker": item.get("sticker")})
        ET.SubElement(root, f"{{{SVG}}}image", {
            "id": f"image-{len(layers)}", "width": str(width), "height": str(height),
            "href": "data:image/png;base64," + base64.b64encode(png_bytes(image)).decode("ascii")})

    for item in texts:
        name, text = unique_name(item["name"]), label(item["text"])
        x = integer(item["x"], "x", 0, width - 1)
        y = integer(item["y"], "y", 0, height - 1)
        size = integer(item["size"], "size", 1, 4096)
        font_path, family = local_file(item["font_path"]), label(item["font_family"])
        weight = integer(item.get("font_weight", 400), "font_weight", 1, 1000)
        fill = color(item["color"])
        font = ImageFont.truetype(str(font_path), size)
        image = Image.new("RGBA", (width, height))
        draw = ImageDraw.Draw(image)
        bounds = draw.textbbox((x, y), text, font=font, anchor="lt")
        if bounds[0] < 0 or bounds[1] < 0 or bounds[2] > width or bounds[3] > height:
            raise ValueError(f"Text exceeds canvas: {name}")
        draw.text((x, y), text, font=font, fill=fill, anchor="lt")
        layers.append((name, image))
        manifest["typography"].append({"name": name, "text": text, "x": x, "y": y,
            "size": size, "font_file": font_path.name, "font_family": family,
            "font_weight": weight, "font_sha256": hashlib.sha256(font_path.read_bytes()).hexdigest(),
            "color": fill, "raster_bounds_px": bounds, "font_face_index": 0})
        element = ET.SubElement(root, f"{{{SVG}}}text", {"x": str(x), "y": str(y),
            "dominant-baseline": "text-before-edge", "font-family": family,
            "font-weight": str(weight), "font-size": str(size), "fill": fill})
        element.text = text

    merged = Image.new("RGBA", (width, height))
    for _, image in layers:
        merged.alpha_composite(image)
    manifest["layer_names"] = [name for name, _ in layers]
    preview = merged.convert("RGB")
    preview.thumbnail((900, 900), Image.Resampling.LANCZOS)
    # Finish validation and encoding before creating the new output directory.
    outputs = {"artwork.psd": psd_bytes(layers, merged), "artwork.png": png_bytes(merged),
               "artwork.svg": ET.tostring(root, encoding="utf-8", xml_declaration=True),
               "preview.png": png_bytes(preview),
               "manifest.json": (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")}
    output_dir.mkdir(exist_ok=False)
    for name, data in outputs.items():
        with (output_dir / name).open("xb") as stream:
            stream.write(data)
    return output_dir


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True, help="New directory; parent must exist")
    args = parser.parse_args()
    try:
        print(export(args.job, args.output_dir))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f"FAIL: {exc}\n")


if __name__ == "__main__":
    main()
