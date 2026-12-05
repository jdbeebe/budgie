# 4. Brand: the parakeet logo

*Step 4 of this project's working thread. The ask: use the parakeet illustration as the logo and logo mark, with the white background removed.*

| File | Use |
|---|---|
| `brand/source-illustration.jpg` | The original illustration (white background) |
| `brand/mark-full-res.png` | The parakeet cut out, about 770×980, transparent |
| `brand/mark-512.png`, `app/assets/mark-192.png` | Square logo mark |
| `brand/favicon-64.png` | Browser-tab icon |
| `brand/lockup-dark-text.png` | Parakeet + "GottaBudge" in black, for light backgrounds |
| `brand/lockup-light-text.png` | Same with white text, for dark backgrounds |

The name is set in **Space Grotesk Bold**, the app's heading font.

## How it was made (repeatable)

```sh
pip install pillow numpy
python3 tools/remove_background.py brand/source-illustration.jpg brand/mark-full-res.png   # cut out
python3 tools/make_logo_sizes.py brand/mark-full-res.png brand app/assets                  # square sizes
node tools/render_lockups.js                                                               # name lockups (Playwright)
```

The cutout grows the background inward from the image edges, so enclosed white areas (like the gaps between the feet) are removed too, and softens edge pixels so there's no white halo on dark backgrounds.

**Limit:** the bird fills only part of the original 2000px image, so the cutout is fine for web and slides but too small for large print. Get a vector version for that.
