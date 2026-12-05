"""Make square logo sizes from the transparent cutout.
Usage: python3 tools/make_logo_sizes.py brand/mark-full-res.png brand app/assets
"""
import sys
from PIL import Image
src, *outs = sys.argv[1:]
im = Image.open(src)
w, h = im.size
s = max(w, h); pad = int(s * 0.06); S = s + 2 * pad
sq = Image.new('RGBA', (S, S), (0, 0, 0, 0)); sq.paste(im, ((S - w) // 2, (S - h) // 2), im)
for d in outs:
    for name, px in [('mark-512.png', 512), ('mark-192.png', 192), ('favicon-64.png', 64)]:
        sq.resize((px, px), Image.LANCZOS).save(f'{d}/{name}', optimize=True)
print('square', S, '->', outs)
