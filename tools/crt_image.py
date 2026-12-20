"""Make a picture look like a small CRT screen: a light warm tint, a tube's curved corners, faint scan lines and
darker edges. The corners, lines and edges are transparent, so the page shows through.

    uv run --no-project --with pillow --with numpy python tools/crt_image.py IN OUT.webp [SHOWN_HEIGHT]

SHOWN_HEIGHT is the height the page shows the picture at, in CSS pixels (the scan lines are 3 of them apart);
leave it out when the page shows the picture at its own size. The portraits: the originals are in portraits/;
profile1 is shown 208 high, profile2 240.
"""
import sys

import numpy as np
from PIL import Image


def tint(rgb):
    """The CSS filter sepia(.35) saturate(1.4) brightness(.95), step by step as browsers do it."""
    a, s = 0.35, 1.4
    sepia = np.array([
        [1 - .607 * a, .769 * a, .189 * a],
        [.349 * a, 1 - .314 * a, .168 * a],
        [.272 * a, .534 * a, 1 - .869 * a],
    ])
    saturate = np.array([
        [.213 + .787 * s, .715 - .715 * s, .072 - .072 * s],
        [.213 - .213 * s, .715 + .285 * s, .072 - .072 * s],
        [.213 - .213 * s, .715 - .715 * s, .072 + .928 * s],
    ])
    for matrix in (sepia, saturate):
        rgb = np.clip(rgb @ matrix.T, 0, 1)
    return rgb * .95


def opacity(w, h, shown_height, k=4):
    """How opaque each pixel is: rounded corners × scan lines × vignette, worked out on a k× finer grid."""
    y, x = np.mgrid[0:h * k, 0:w * k] / k + .5 / k
    # Corners: an ellipse of 14% of the width by 12% of the height (CSS border-radius: 14% / 12%)
    rx, ry = .14 * w, .12 * h
    cx, cy = np.clip(x, rx, w - rx), np.clip(y, ry, h - ry)
    corners = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1
    # Scan lines: in every 3 CSS pixels, 2 opaque and 1 at 80%
    lines = np.where((y * shown_height / h) % 3 < 2, 1, .8)
    # Vignette: opaque to 55% of the way to the corners, then fading to 55% at them
    t = np.hypot((x - w / 2) / (w / 2), (y - h / 2) / (h / 2)) / np.sqrt(2)
    vignette = 1 - .45 * np.clip((t - .55) / .45, 0, 1)
    fine = corners * lines * vignette
    return fine.reshape(h, k, w, k).mean(axis=(1, 3))


def main(source, target, shown_height=None):
    picture = Image.open(source).convert("RGB")
    rgb = tint(np.asarray(picture) / 255)
    alpha = opacity(picture.width, picture.height, float(shown_height or picture.height))
    rgba = np.dstack([rgb, alpha])
    Image.fromarray(np.round(rgba * 255).astype(np.uint8), "RGBA").save(target, quality=85, method=6)


if __name__ == "__main__":
    main(*sys.argv[1:])
