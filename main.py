"""Today's News in One Image — make.fun entry.

Copies the front-page image (entry.png, rendered by render_front.py)
to /output/entry.png (or $MAKEFUN_OUTPUT / $MAKEFUN_OUTPUT_DIR for
local testing), validating the kit gate first: a whole PNG, 1024x1024,
at most 1 MiB. Stdlib only.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

MAX_BYTES = 1048576
EXPECT_W, EXPECT_H = 1024, 1024


def png_dimensions(path):
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk")
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def main():
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over {MAX_BYTES}")
    w, h = png_dimensions(SRC)
    if (w, h) != (EXPECT_W, EXPECT_H):
        raise ValueError(f"entry.png is {w}x{h}, expected 1024x1024")

    out_dir = (os.environ.get("MAKEFUN_OUTPUT")
               or os.environ.get("MAKEFUN_OUTPUT_DIR")
               or "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    os.chmod(dest, 0o644)

    # Round-trip check: read the copy back and compare exactly.
    with open(dest, "rb") as f:
        back = f.read()
    with open(SRC, "rb") as f:
        orig = f.read()
    if back != orig:
        raise ValueError("round-trip mismatch")
    if len(back) != size:
        raise ValueError("copied entry.png has wrong size")
    import stat
    mode = stat.S_IMODE(os.stat(dest).st_mode)
    if mode != 0o644:
        raise ValueError(f"entry.png mode is {oct(mode)}, expected 0o644")
    w2, h2 = png_dimensions(dest)
    if (w2, h2) != (EXPECT_W, EXPECT_H):
        raise ValueError("copied entry.png has wrong dimensions")
    print(f"wrote {len(back)} bytes, {w2}x{h2} PNG to {dest}")


if __name__ == "__main__":
    main()
