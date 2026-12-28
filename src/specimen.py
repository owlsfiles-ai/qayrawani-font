#!/usr/bin/env python3
"""Render specimen images for Qayrawani (all three weights + meem)."""
from PIL import Image, ImageDraw, ImageFont
import os

ROOT = os.path.join(os.path.dirname(__file__), '..')
FONTS = {s: os.path.join(ROOT, 'fonts', f'Qayrawani-{s}.ttf')
         for s in ('Rafeeq', 'Regular', 'Jali')}
BG = (8, 47, 46); FG = (245, 239, 220); GOLD = (201, 162, 39)
INK = (20, 40, 38); PAPER = (250, 247, 238)


def text(d, xy, s, font, fill, anchor='mm'):
    d.text(xy, s, font=font, fill=fill, anchor=anchor,
           direction='rtl', language='ar')


# --- meem in the three weights, side by side ---
img = Image.new('RGB', (1500, 1020), BG); d = ImageDraw.Draw(img)
for i, (style, ar) in enumerate((('Jali', 'جلي'), ('Regular', 'عادي'), ('Rafeeq', 'رفيع'))):
    x = 250 + i * 500
    text(d, (x, 330), 'م', ImageFont.truetype(FONTS[style], 420), FG)
    text(d, (x, 810), ar, ImageFont.truetype(FONTS[style], 64), GOLD)
text(d, (750, 940), 'ميم القيرواني، رأس مثلث وعين صغيرة وذيل نازل',
     ImageFont.truetype(FONTS['Regular'], 44), GOLD)
img.save(os.path.join(ROOT, 'specimen/meem.png'))

# --- specimen page ---
img = Image.new('RGB', (1600, 2100), PAPER); d = ImageDraw.Draw(img)
lines = [
    ('القيرواني', 'Jali', 130),
    ('خط كوفي قيرواني حر، رفيع وعادي وجلي', 'Regular', 54),
    ('بسم الله الرحمن الرحيم', 'Rafeeq', 84),
    ('بسم الله الرحمن الرحيم', 'Regular', 84),
    ('بسم الله الرحمن الرحيم', 'Jali', 84),
    ('اب ت ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ', 'Regular', 72),
    ('ف ق ك ل م ن ه و ي ة ى ؤ ئ آ أ إ', 'Regular', 72),
    ('القيروان فاس قرطبة غرناطة', 'Jali', 78),
    ('الفاء بنقطة تحتها والقاف بنقطة فوقها ف ق', 'Regular', 62),
    ('مُتْقِن والوافي مباراة التعليم', 'Regular', 64),
    ('0123456789 ٠١٢٣٤٥٦٧٨٩', 'Regular', 56),
    ('رخصة حرة', 'Rafeeq', 46),
]
y = 150
for s, style, size in lines:
    text(d, (800, y), s, ImageFont.truetype(FONTS[style], size), INK)
    y += size + 92
img.save(os.path.join(ROOT, 'specimen/specimen.png'))
print('ok')
