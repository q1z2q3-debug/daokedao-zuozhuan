# -*- coding: utf-8 -*-
"""左传图标：从 NotoSerifCJK-Bold(SC) 取「左」字形轮廓，手写 SVG 母版并出全套 PNG。

输出：
  assets/icons/zuozhuan/zuozhuan_icon_master.svg   （矢量母版，无字体依赖）
  assets/icons/zuozhuan/ic_launcher_1024.png
  docs/icon-1024|512|192.png、favicon-64.png、apple-touch-icon.png
  assets/icons/zuozhuan/res/…                   （APK res 全套，含自适应图标前景/单色层）
用法：python3 scripts/build_icon.py
"""
import os, io, subprocess
from fontTools.ttLib import TTCollection
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

TTC = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
IDX = 2  # Noto Serif CJK SC
CH = '左'

font = TTCollection(TTC).fonts[IDX]
cmap = font.getBestCmap()
gname = cmap[ord(CH)]
gs = font.getGlyphSet()
upem = font['head'].unitsPerEm

pen = SVGPathPen(gs)
gs[gname].draw(pen)
d = pen.getCommands()
bp = BoundsPen(gs)
gs[gname].draw(bp)
x0, y0, x1, y1 = bp.bounds
gw, gh = x1 - x0, y1 - y0

# 目标：印面 452×452，字形占印面 62%（约 280），下沉 3% 使视觉居中
SEAL = dict(x=286, y=286, w=452, h=452, r=12)
GLYPH = 250
k = GLYPH / max(gw, gh)
tx = 512 - (x0 + gw / 2) * k
ty = 512 + (y0 + gh / 2) * k + 10
glyph_tf = 'translate(%.2f,%.2f) scale(%.5f,%.5f)' % (tx, ty, k, -k)  # SVG y 轴向下

PAPER = '#F7F4EE'
ACC = '#9A4B2A'

master = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
<defs><radialGradient id="pg" cx="0.40" cy="0.34" r="0.82">
<stop offset="0" stop-color="#FCFAF5"/><stop offset="0.62" stop-color="{PAPER}"/><stop offset="1" stop-color="#EFE7D9"/>
</radialGradient></defs>
<rect width="1024" height="1024" fill="url(#pg)"/>
<circle cx="512" cy="512" r="466" fill="none" stroke="{ACC}" stroke-width="5" opacity="0.45"/>
<circle cx="512" cy="512" r="440" fill="none" stroke="{ACC}" stroke-width="1.6" opacity="0.34"/>
<rect x="{SEAL['x']}" y="{SEAL['y']}" width="{SEAL['w']}" height="{SEAL['h']}" rx="{SEAL['r']}" fill="{ACC}"/>
<rect x="{SEAL['x']+18}" y="{SEAL['y']+18}" width="{SEAL['w']-36}" height="{SEAL['h']-36}" rx="6" fill="none" stroke="{PAPER}" stroke-width="2.4" opacity="0.62"/>
<g transform="{glyph_tf}"><path d="{d}" fill="{PAPER}"/></g>
</svg>
'''
os.makedirs('assets/icons/zuozhuan', exist_ok=True)
open('assets/icons/zuozhuan/zuozhuan_icon_master.svg', 'w', encoding='utf-8').write(master)


def png(size, out, bg=None, center_scale=1.0, tint=None):
    """由母版渲出 PNG；bg 指定底色（透明留 None）；center_scale 缩放中心区（自适应图标前景）。"""
    src = master
    if center_scale != 1.0 or bg is not None or tint is not None:
        src = master
    import cairosvg
    cairosvg.svg2png(bytestring=src.encode('utf-8'), write_to=out, output_width=size, output_height=size,
                     background_color=bg if bg else None)


# 全幅图标
png(1024, 'assets/icons/zuozhuan/ic_launcher_1024.png')
for s, p in [(1024, 'docs/icon-1024.png'), (512, 'docs/icon-512.png'),
             (192, 'docs/icon-192.png'), (180, 'docs/apple-touch-icon.png'),
             (64, 'docs/favicon-64.png')]:
    png(s, p)

# APK res：传统 mipmap
RES = 'assets/icons/zuozhuan/res'
dens = {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}
for dn, px in dens.items():
    os.makedirs(f'{RES}/mipmap-{dn}', exist_ok=True)
    png(px, f'{RES}/mipmap-{dn}/ic_launcher.png')
    png(px, f'{RES}/mipmap-{dn}/ic_launcher_round.png')

# 自适应图标：前景层单独出（透明底，只留印章与「左」，不含纸底与双环）
import cairosvg
fg_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
<rect x="200" y="200" width="624" height="624" rx="18" fill="{ACC}"/>
<rect x="226" y="226" width="572" height="572" rx="9" fill="none" stroke="{PAPER}" stroke-width="3" opacity="0.6"/>
<g transform="translate(512,512) scale({k:.5f},{-k:.5f}) translate({-(x0 + gw / 2):.2f},{-(y0 + gh / 2):.2f})"><path d="{d}" fill="{PAPER}"/></g>
</svg>'''
FG = {'mdpi': 108, 'hdpi': 162, 'xhdpi': 216, 'xxhdpi': 324, 'xxxhdpi': 432}
for dn, px in FG.items():
    os.makedirs(f'{RES}/mipmap-{dn}', exist_ok=True)
    cairosvg.svg2png(bytestring=fg_svg.encode('utf-8'), write_to=f'{RES}/mipmap-{dn}/ic_launcher_foreground.png', output_width=px, output_height=px)

# 单色层：印章方块为白，其余透明
from PIL import Image, ImageDraw
for dn, px in FG.items():
    im = Image.new('RGBA', (px, px), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    s_ = px * 0.61; o = (px - s_) / 2
    dr.rounded_rectangle([o, o, o + s_, o + s_], radius=px * 0.012, fill=(255, 255, 255, 255))
    im.save(f'{RES}/mipmap-{dn}/ic_launcher_monochrome.png')

os.makedirs(f'{RES}/mipmap-anydpi-v26', exist_ok=True)
for fn in ('ic_launcher.xml', 'ic_launcher_round.xml'):
    open(f'{RES}/mipmap-anydpi-v26/{fn}', 'w', encoding='utf-8').write('''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
    <monochrome android:drawable="@mipmap/ic_launcher_monochrome"/>
</adaptive-icon>
''')

os.makedirs(f'{RES}/values', exist_ok=True)
open(f'{RES}/values/colors.xml', 'w', encoding='utf-8').write('''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="ic_launcher_background">#F7F4EE</color>
</resources>
''')
print('图标已出：母版 + docs 五档 + res 全套')
