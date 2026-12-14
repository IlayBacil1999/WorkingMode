"""Draws app.ico, the icon of working-mode.exe. Needs Pillow. Run: python make_icon.py

A white laptop with a play mark on the green of the tray's "on" icon.
Small sizes drop the laptop and keep the play mark, so they stay readable.
"""
from pathlib import Path

from PIL import Image, ImageDraw

GREEN = (34, 160, 90, 255)
WHITE = (255, 255, 255, 255)
S = 1024  # drawn large, then scaled down


def draw(laptop):
    img = Image.new("RGBA", (S, S), (*GREEN[:3], 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((32, 32, S - 32, S - 32), 220, fill=GREEN)
    if laptop:
        d.rounded_rectangle((232, 248, 792, 664), 56, fill=WHITE)
        d.rounded_rectangle((288, 304, 736, 608), 20, fill=GREEN)
        d.rounded_rectangle((144, 704, 880, 784), 40, fill=WHITE)
        d.polygon([(446, 356), (446, 556), (606, 456)], fill=WHITE)
    else:
        d.polygon([(360, 256), (360, 768), (768, 512)], fill=WHITE)
    return img


frames = [draw(n >= 32).resize((n, n), Image.LANCZOS) for n in (256, 128, 64, 48, 40, 32, 24, 20, 16)]
out = Path(__file__).with_name("app.ico")
frames[0].save(out, sizes=[f.size for f in frames], append_images=frames[1:])
