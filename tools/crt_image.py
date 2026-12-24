"""Make a picture look like a small CRT screen: an amber tint with a soft glow, a tube's curved corners, scan lines
and darker edges. The corners, lines and edges are transparent, so the page shows through.

    uv run --no-project --with pillow --with numpy python tools/crt_image.py IN OUT.webp [SHOWN_HEIGHT]

SHOWN_HEIGHT is the height the page shows the picture at, in CSS pixels (the scan lines are 3 of them apart);
leave it out when the page shows the picture at its own size. The portraits: the originals are in portraits/;
profile1 is shown 208 high, profile2 240.
"""
import sys

import numpy as np
from PIL import Image, ImageFilter


def tint(rgb):
    """Amber by brightness, like a monochrome tube: near black, brown, amber, warm cream."""
    brightness = rgb @ [.299, .587, .114]
    shades = np.array([[.03, .02, .01], [.5, .39, .25], [.91, .79, .59], [.97, .93, .83]])
    return np.dstack([np.interp(brightness, [0, .4, .8, 1], shade) for shade in shades.T])


def bloom(rgb, radius):
    """Bright parts light up what is around them."""
    halo = Image.fromarray(np.round(rgb * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius))
    return 1 - (1 - rgb) * (1 - .1 * np.asarray(halo) / 255)


def opacity(w, h, shown_height, k=4):
    """How opaque each pixel is: rounded corners × scan lines × vignette, worked out on a k× finer grid."""
    y, x = np.mgrid[0:h * k, 0:w * k] / k + .5 / k
    # Corners: an ellipse of 14% of the width by 12% of the height (CSS border-radius: 14% / 12%)
    rx, ry = .14 * w, .12 * h
    cx, cy = np.clip(x, rx, w - rx), np.clip(y, ry, h - ry)
    corners = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1
    # Scan lines: in every 3 CSS pixels, 2 opaque and 1 at 65%
    lines = np.where((y * shown_height / h) % 3 < 2, 1, .65)
    # Vignette: opaque to 55% of the way to the corners, then fading to 55% at them
    t = np.hypot((x - w / 2) / (w / 2), (y - h / 2) / (h / 2)) / np.sqrt(2)
    vignette = 1 - .45 * np.clip((t - .55) / .45, 0, 1)
    fine = corners * lines * vignette
    return fine.reshape(h, k, w, k).mean(axis=(1, 3))


def main(source, target, shown_height=None):
    picture = Image.open(source).convert("RGB")
    shown_height = float(shown_height or picture.height)
    rgb = bloom(tint(np.asarray(picture) / 255), radius=4 * picture.height / shown_height)
    alpha = opacity(picture.width, picture.height, shown_height)
    rgba = np.dstack([rgb, alpha])
    Image.fromarray(np.round(rgba * 255).astype(np.uint8), "RGBA").save(target, quality=85, method=6)


if __name__ == "__main__":
    main(*sys.argv[1:])
