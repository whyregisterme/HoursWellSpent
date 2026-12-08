"""Hours Well Spent's card icon for Magelight's mod list (magelight/HoursWellSpent/icon.png, 256x256 PNG).

    python tools/gen_icon.py

A lit candle in the page's accent gold on its card colour, drawn with Pillow; no art is copied.
"""
import os
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, 'magelight', 'HoursWellSpent', 'icon.png')
S = 4                      # supersample, then shrink for smooth edges
N = 256 * S
CARD = (28, 26, 23, 255)
EDGE = (74, 66, 54, 255)
GOLD = (201, 164, 92, 255)
WAX = (226, 212, 178, 255)
WAX_SHADE = (196, 178, 140, 255)
EMBER = (224, 138, 60, 255)
CORE = (255, 243, 196, 255)


def px(v):
    return v * S


im = Image.new('RGBA', (N, N), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.rounded_rectangle([px(4), px(4), N - px(4), N - px(4)], radius=px(28), fill=CARD, outline=EDGE, width=px(3))

# Glow behind the flame, blurred on its own layer.
glow = Image.new('RGBA', (N, N), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse([px(88), px(26), px(168), px(118)], fill=(224, 138, 60, 110))
glow = glow.filter(ImageFilter.GaussianBlur(px(14)))
im.alpha_composite(glow)
d = ImageDraw.Draw(im)

# Candle body, with a drip and a shaded side.
d.rounded_rectangle([px(104), px(108), px(152), px(212)], radius=px(5), fill=WAX)
d.rectangle([px(140), px(110), px(152), px(210)], fill=WAX_SHADE)
d.rounded_rectangle([px(110), px(106), px(120), px(140)], radius=px(5), fill=WAX)
# Holder: a gold dish.
d.rounded_rectangle([px(78), px(206), px(178), px(222)], radius=px(8), fill=GOLD)
d.ellipse([px(118), px(198), px(138), px(214)], fill=GOLD)
# Wick and flame.
d.rectangle([px(126), px(94), px(130), px(110)], fill=(90, 80, 66, 255))
d.ellipse([px(114), px(50), px(142), px(100)], fill=EMBER)
d.polygon([(px(128), px(34)), (px(116), px(70)), (px(140), px(70))], fill=EMBER)
d.ellipse([px(120), px(64), px(136), px(96)], fill=GOLD)
d.ellipse([px(124), px(74), px(132), px(94)], fill=CORE)

im = im.resize((256, 256), Image.LANCZOS)
im.save(OUT, optimize=True)
print(OUT, os.path.getsize(OUT), 'bytes')
