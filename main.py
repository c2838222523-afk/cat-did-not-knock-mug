"""The Shadow Confessed, and the Pawprints Agree.

One square picture: a calm, innocent-faced cat beside a knocked-over
coffee mug, while its wall shadow is caught paw-on-mug and a trail of
coffee pawprints leads from the spill to the cat. Writes the bundled
1024x1024 PNG to /output/entry.png.
"""
import os
import shutil
import struct

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "entry.png")

# Gate: whole PNG, 1024x1024, at most 1 MiB.
size = os.path.getsize(src)
assert 10000 < size <= 1048576, size
with open(src, "rb") as f:
    head = f.read(24)
assert head[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
width, height = struct.unpack(">II", head[16:24])
assert (width, height) == (1024, 1024), (width, height)

os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
print(f"wrote /output/entry.png ({width}x{height}, {size} bytes)")
