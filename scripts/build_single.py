# -*- coding: utf-8 -*-
"""生成离线单文件全本 HTML：内联 255 篇正文、255 张义理图 SVG，故事图以 srcdoc 内嵌，零外链。"""
import json, re, os, html, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

meta = json.load(open('book/chapters.json', encoding='utf-8'))
ver = open('VERSION', encoding='utf-8').read().strip()
chapters = meta['chapters']

probe = open('docs/ch/zz001.html', encoding='utf-8').read()
css = re.search(r'<style>(.*?)</style>', probe, re.S).group(1)

def body(htmltext):
    m = re.search(r'<div class="wrap">(.*?)\n<div class="foot">', htmltext, re.S)
    t = m.group(1)

    def inline(mo):
        src = mo.group(1)
        path = os.path.join('docs', os.path.normpath(os.path.join('ch', src)))
        sh = open(path, encoding='utf-8').read()
        return 'srcdoc="%s"' % html.escape(sh, quote=True)

    t = re.sub(r'src="(\.\./fig/[^"]+\.html)"', inline, t)
    t = re.sub(r'<a[^>]*>(?:原图|单独打开)[^<]*↗?</a>', '', t)
    t = re.sub(r'href="(?!\#)[^"]*"', 'href="#"', t)
    return t.strip()

PIAN = {}
for c in chapters:
    PIAN.setdefault(c['公'], []).append(c)

toc = ['<nav class="toc"><h1 class="title">润泽说 道可道之左传</h1>',
       '<p class="sub">全本离线版　v%s　十二公　%d 格　自「隐」至「哀」</p>' % (ver, len(chapters)),
       '<div class="dukes">']
for duke, cs in PIAN.items():
    toc.append('<div class="duke"><h3>%s<span>%d 章</span></h3><ul>' % (duke, len(cs)))
    for c in cs:
        n = c['id'][2:]
        toc.append('<li><a href="#sz%s">%s</a></li>' % (n, c['章题']))
    toc.append('</ul></div>')
toc.append('</div></nav>')

secs = []
for c in chapters:
    n = c['id'][2:]
    h = open('docs/' + c['page'], encoding='utf-8').read()
    secs.append('<section class="chap" id="sz%s"><div class="wrap">%s</div></section>' % (n, body(h)))

out = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>润泽说 道可道之左传 · 全本离线版 v%s</title>
<meta name="author" content="润泽">
<style>
%s
.toc{max-width:980px;margin:0 auto;padding:40px 22px 24px;border-bottom:2px solid #DCD5C8}
.toc .title{font-size:26px;letter-spacing:.06em;margin:0 0 8px}
.toc .sub{color:#7C6D5C;font-size:13px;letter-spacing:.08em;margin:0 0 22px}
.dukes{display:flex;flex-wrap:wrap;gap:24px 34px}
.duke{flex:1 1 200px;min-width:180px}
.duke h3{font-size:15px;margin:0 0 6px;padding-bottom:4px;border-bottom:1px solid #E6E0D4}
.duke h3 span{font-size:11px;color:#9A8B77;font-weight:400;margin-left:8px;letter-spacing:.04em}
.duke ul{list-style:none;padding:0;margin:0}
.duke li{font-size:12.5px;line-height:1.95;color:#7C6D5C}
.chap{border-bottom:1px solid #E6E0D4;padding-top:8px}
.foot{max-width:780px;margin:0 auto;padding:24px 22px 60px;color:#7C6D5C;font-size:12px}
body{overflow-x:hidden}html{overflow-x:hidden}
iframe{border:1px solid #DCD5C8;background:#F7F4EE;width:100%%}
</style>
</head>
<body>
""" % (ver, css) + '\n'.join(toc) + '\n' + '\n'.join(secs) + """
<div class="foot">润泽说 道可道之左传　全本离线版 v%s　2026-12-02　CC BY-NC-SA 4.0</div>
</body>
</html>
""" % ver

os.makedirs('dist', exist_ok=True)
fp = 'dist/daokedao-zuozhuan-v%s-quanben.html' % ver
open(fp, 'w', encoding='utf-8').write(out)
print(fp, '%.1f MB' % (os.path.getsize(fp) / 1048576), '篇', len(secs))
dl = os.path.join('docs', 'dl')
os.makedirs(dl, exist_ok=True)
dln = 'daokedao-zuozhuan-quanben-v%s.html' % ver
shutil.copyfile(fp, os.path.join(dl, dln))
print('站内副本 docs/dl/' + dln)
