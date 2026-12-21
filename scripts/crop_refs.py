from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "assets" / "raw"
OUT = ROOT / "assets" / "characters"
OUT.mkdir(parents=True, exist_ok=True)


def saturation_mask(img: Image.Image) -> Image.Image:
    rgb = img.convert("RGB")
    width, height = rgb.size
    px = rgb.load()
    mask = Image.new("L", (width, height), 0)
    m = mask.load()
    for y in range(height):
        for x in range(width):
            r, g, b = px[x, y]
            hi = max(r, g, b)
            lo = min(r, g, b)
            sat = 0.0 if hi == 0 else (hi - lo) / hi
            if sat > 0.16 and hi > 45:
                m[x, y] = 255
    return mask


def longest_run(flags):
    best = (0, 0, 0)
    start = None
    for i, flag in enumerate(flags + [False]):
        if flag and start is None:
            start = i
        elif not flag and start is not None:
            if i - start > best[0]:
                best = (i - start, start, i)
            start = None
    return best


def find_card(img: Image.Image):
    mask = saturation_mask(img)
    width, height = mask.size
    px = mask.load()
    row_counts = [sum(1 for x in range(width) if px[x, y] > 0) for y in range(height)]
    row_flags = [count > width * 0.12 for count in row_counts]
    run_len, y0, y1 = longest_run(row_flags)
    if run_len < height * 0.25:
        raise RuntimeError(f"Could not find image card; best row run was {run_len}px high")
    col_counts = [
        sum(1 for y in range(y0, y1) if px[x, y] > 0)
        for x in range(width)
    ]
    col_flags = [count > (y1 - y0) * 0.12 for count in col_counts]
    col_len, x0, x1 = longest_run(col_flags)
    if col_len < width * 0.25:
        raise RuntimeError(f"Could not find image card; best col run was {col_len}px wide")
    pad = 2
    box = (
        max(0, x0 - pad),
        max(0, y0 - pad),
        min(width, x1 + pad),
        min(height, y1 + pad),
    )
    return box


def main():
    jobs = [
        ("evie_screen.jpg", "evie.jpg"),
        ("adrian_screen.jpg", "adrian.jpg"),
        ("eleanor_screen.jpg", "eleanor.jpg"),
    ]
    for source, dest in jobs:
        src_path = RAW / source
        if not src_path.exists():
            raise SystemExit(f"Missing raw reference: {src_path}")
        img = Image.open(src_path)
        box = find_card(img)
        cropped = img.crop(box)
        # The Gemini screenshot includes its floating Edit/More controls at the top
        # and the rounded card edge at the bottom. Remove those UI bands, then
        # centre-crop to exact 9:16 before resizing.
        top = 120
        bottom = 60
        inner = cropped.crop((0, top, cropped.width, cropped.height - bottom))
        target_ratio = 9 / 16
        if inner.width / inner.height > target_ratio:
            new_width = int(round(inner.height * target_ratio))
            left = (inner.width - new_width) // 2
            inner = inner.crop((left, 0, left + new_width, inner.height))
        else:
            new_height = int(round(inner.width / target_ratio))
            top_extra = (inner.height - new_height) // 2
            inner = inner.crop((0, top_extra, inner.width, top_extra + new_height))
        card = ImageOps.fit(inner.convert("RGB"), (720, 1280), method=Image.Resampling.LANCZOS)
        out_path = OUT / dest
        card.save(out_path, "JPEG", quality=92, optimize=True)
        print(f"{source}: source={img.size} crop={box} -> {dest} {card.size}")


if __name__ == "__main__":
    main()
