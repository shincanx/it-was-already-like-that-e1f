"""It Was Already Like That — a guilty cat beside a knocked-over coffee mug.

The picture ships in this repository as guilty-cat.png (1024x1024 PNG,
under 1 MiB). Running this program copies those exact bytes to
entry.png inside the output directory the grader provides, so every
run produces the same image the judge sees.
"""

import os
import shutil
import sys


def source_image():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "guilty-cat.png")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def check_image(path):
    """Refuse to ship anything but a whole PNG inside the size cap."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        return f"image is {size} bytes, outside the 1 MiB cap"
    with open(path, "rb") as fh:
        if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            return "shipped image is not a PNG"
    return None


def main():
    src = source_image()
    if not os.path.isfile(src):
        print(f"missing shipped image: {src}", file=sys.stderr)
        return 1
    problem = check_image(src)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    dst = output_path()
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
