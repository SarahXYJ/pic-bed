"""Create smaller WebP copies; never overwrite source files."""
import argparse
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageOps

def optimize(source, output, max_size=1600, quality=82):
    source, output = Path(source).resolve(), Path(output).resolve()
    if output == source or source in output.parents:
        raise ValueError("Output must be outside the source directory.")
    output.mkdir(parents=True, exist_ok=True)
    results = []
    for path in sorted(source.rglob("*")):
        if path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"} or not path.is_file():
            continue
        try:
            with Image.open(path) as original:
                if getattr(original, "is_animated", False):
                    results.append((str(path), "skipped animation"))
                    continue
                picture = ImageOps.exif_transpose(original)
                picture.thumbnail((max_size, max_size), getattr(Image, "Resampling", Image).LANCZOS)
                picture = picture.convert("RGBA" if "A" in picture.getbands() or "transparency" in picture.info else "RGB")
                buffer = BytesIO()
                picture.save(buffer, "WEBP", quality=quality, method=6)
            data = buffer.getvalue()
            if len(data) >= path.stat().st_size:
                results.append((str(path), "skipped: no size saving"))
                continue
            target = output / path.relative_to(source).with_name(path.name + ".webp")
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as handle:
                handle.write(data)
            results.append((str(target), f"{path.stat().st_size} -> {len(data)} bytes"))
        except (OSError, ValueError) as error:
            results.append((str(path), str(error)))
    return results

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("output")
    parser.add_argument("--max-size", type=int, default=1600)
    parser.add_argument("--quality", type=int, default=82)
    args = parser.parse_args()
    if args.max_size < 1 or not 1 <= args.quality <= 100:
        parser.error("max-size must be positive; quality must be 1..100")
    if not Path(args.source).is_dir():
        parser.error("source must be a directory")
    for path, result in optimize(args.source, args.output, args.max_size, args.quality):
        print(path, result)
