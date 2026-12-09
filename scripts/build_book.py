#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建《润泽说 道可道之左传》卷首页与站首页。

源：book/*.md（前言、序、体例、篇目表）；篇文件 book/CJ###-*.md（有则并入目录）
产出：docs/book.html（封面·扉页·前言·序·体例·篇目表）、docs/index.html（目录入口）
用法：python3 scripts/build_book.py
"""
from datetime import date
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import daokedao_book as kit  # noqa: E402

SITE = "https://q1z2q3-debug.github.io/daokedao-zuozhuan"
REPO = "https://github.com/q1z2q3-debug/daokedao-zuozhuan"
VER = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()
def _build_date():
    try:
        return subprocess.check_output(['git', 'log', '-1', '--format=%cd', '--date=short'],
                                       text=True).strip() or date.today().isoformat()
    except Exception:
        return date.today().isoformat()


DATE = _build_date()


def _apk_info():
    cands = sorted(glob.glob(os.path.join(ROOT, "dist", "daokedao-zuozhuan-*.apk")),
                   key=lambda p: [int(x) for x in os.path.basename(p).split("-v")[1].split(".apk")[0].split(".")])
    if not cands:
        return "daokedao-zuozhuan.apk", "—", "—"
    p = cands[-1]
    mb = os.path.getsize(p) / 1048576.0
    import hashlib
    sha = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    return os.path.basename(p), ("%.1f MB" % mb), sha[:8]


APK_NAME, APK_SIZE, APK_SHA = _apk_info()
SINGLE_NAME = "daokedao-zuozhuan-quanben-v%s.html" % open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()
CSS = open(os.path.join(ROOT, "scripts/_style.css"), encoding="utf-8").read()
CSS += "\n.wrap table.t{width:100%;table-layout:fixed}\n.wrap table.t td,.wrap table.t th{word-break:break-word}\n"
book = os.path.join(ROOT, "book")
docs = os.path.join(ROOT, "docs")


def md2html(path):
    return subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--no-highlight", path],
                          capture_output=True, text=True, check=True).stdout


COVER = kit.cover(
    title="左传",
    sub="春秋左传 · 编年通释读本",
    tag="十 二 公 · 二 百 五 十 五 年",
    seal="左",
    gatha_first=("国之大事", "在祀与戎"),
    gatha_second=("信，国之宝", "民之所庇"),
    meta=["底本　《春秋左传正义》（杜预注 · 孔颖达疏）", "参校　《国语》互见、清华简《系年》、竹书纪年",
          "体例　一公为卷 · 一年为格 · 每格十四节 · 双图双版", "v" + VER + " · 二〇二六"],
)

FRONTIS = kit.frontis(
    title="润泽说 道可道之左传",
    sub="春秋左传 · 编年通释读本",
    lines=[
        ("底本", "《左传》，依《春秋左传正义》（杜预集解、孔颖达疏），经文取《春秋》经传本"),
        ("参校", "《国语》互见、《清华简·系年》、今本《竹书纪年》（异文入校勘，不改传文）"),
        ("体例", "十二公为卷、一公二十余年、一年为格，共二百五十五格（与《春秋》CJ001–CJ255 同号对读）；每格十四节：经传、章旨、传文、校勘、字义与句读、今译、史要、三传异同、义理、时代之问、跨典、存疑、双卡、少年读"),
        ("篇次", "ZZ001–ZZ255，依隐、桓、庄、闵、僖、文、宣、成、襄、昭、定、哀十二公编年连排"),
        ("图", "图一「故事图」单文件 HTML（本事时序，取《左传》实有之事），图二「义理图」手写 SVG（一句断语压底）；一图一体，不混用"),
        ("版本", "v%s · 二〇二六" % VER),
    ],
)

SECTIONS = [("前言", "前言-读左传之前.md"), ("序", "序-为什么读左传.md"),
            ("体例", "体例.md"), ("篇目表", "卷表.md"),
            ("卷末小结 · 桓公卷", "卷末小结-桓公.md"),
            ("卷末小结 · 庄公卷", "卷末小结-庄公.md"),
            ("卷末小结 · 闵公卷", "卷末小结-闵公.md"),
            ("卷末小结 · 僖公卷", "卷末小结-僖公.md"),
            ("卷末小结 · 文公卷", "卷末小结-文公.md"),
            ("卷末小结 · 宣公卷", "卷末小结-宣公.md"),
            ("卷末小结 · 成公卷", "卷末小结-成公.md"),
            ("卷末小结 · 襄公卷", "卷末小结-襄公.md"),
            ("卷末小结 · 昭公卷", "卷末小结-昭公.md"),
            ("卷末小结 · 定公卷", "卷末小结-定公.md"),
            ("卷末小结 · 哀公卷（并全书终）", "卷末小结-哀公.md")]
body = []
for name, fn in SECTIONS:
    p = os.path.join(book, fn)
    if os.path.exists(p):
        body.append('<section class="ch" id="%s">%s</section>' % (name, md2html(p)))

TPL = open(os.path.join(ROOT, "scripts/_shell_book.html"), encoding="utf-8").read()
SHELL = (TPL.replace("__COVER__", COVER).replace("__FRONTIS__", FRONTIS)
            .replace("__BODY__", "\n".join(body))
            .replace("__VER__", VER).replace("__DATE__", DATE)
            .replace("__APK__", APK_NAME).replace("__APKSZ__", APK_SIZE))
os.makedirs(docs, exist_ok=True)
open(os.path.join(docs, "book.html"), "w", encoding="utf-8").write(SHELL)

d = json.load(open(os.path.join(book, "chapters.json"), encoding="utf-8"))
done = sum(1 for c in d["chapters"] if glob.glob(os.path.join(book, c["id"] + "-*.md")))
total = len(d["chapters"])

groups = []
for c in d["chapters"]:
    if not glob.glob(os.path.join(book, c["id"] + "-*.md")):
        continue
    if not groups or groups[-1][0] != c["公"]:
        groups.append((c["公"], []))
    groups[-1][1].append(c)
grp_html = "".join(
    '<h3>%s</h3><ul class="list">%s</ul>' % (
        g, "".join('<li><a href="%s">%s　%s</a></li>'
                   % (c["page"], c["id"], c["章题"]) for c in cs))
    for g, cs in groups) or '<ul class="list"><li class="todo">正文尚未开笔。</li></ul>'

INDEX = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>润泽说 道可道之左传</title>
<style>%s</style>
</head>
<body>
<div class="bar"><div></div><div><span class="bname">润 泽 说 · 道 可 道 之 孙 子 兵 法</span></div></div>
<div class="wrap">
<h1 class="ch">润泽说 道可道之左传</h1>
<p>《左传》以二百五十五年编年，把《春秋》那一行行「某事某」的干字，还原成有人说话、有人犹豫、有人失手的过程。此本一公为卷、一年为格，共二百五十五格，与已刊《春秋》同号对读：经看笔法，传看人事，三传异同另列一节，最后落到「分寸与边界」——哪一句是当时的礼，哪一句只是当时的利害。</p>
<p><a href="book.html">▸ 进入卷首（封面 · 扉页 · 前言 · 序 · 体例 · 篇目表）</a></p>
<p class="t">已成 %d 章 / 共 %d 章　·　v%s</p>
<!-- apk-dl:start -->
<div class="apk-dl"><p><a class="apk-btn" href="dl/__APK__">下载安卓安装包（APK）↓　__APKSZ__</a></p>
<p class="note">零权限、断网可读，含全书全文与双图；校验值见 <a href="dl/SHA256SUMS.txt">SHA256SUMS</a>（SHA-256 __APKSHA__…）。</p>
<p class="note">也可不装包，直接读单文件全本：<a href="dl/__SINGLE__">__SINGLE__</a>（零外链，一个文件装下二百五十五格）。</p></div>
<!-- apk-dl:end -->
<h2>已成章目</h2>
%s
<div class="foot"><div>润泽说 道可道之左传　v%s　（%s）</div>
<div><a href="book.html">卷首</a><a href="%s">GitHub</a></div></div>
</div>
</body>
</html>
""" % (CSS, done, total, VER, grp_html, VER, DATE, REPO)

INDEX = (INDEX.replace("__APK__", APK_NAME).replace("__APKSZ__", APK_SIZE)
         .replace("__APKSHA__", APK_SHA).replace("__SINGLE__", SINGLE_NAME))
open(os.path.join(docs, "index.html"), "w", encoding="utf-8").write(INDEX)
open(os.path.join(docs, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE)
print("book.html / index.html 已出，已成 %d/%d 章" % (done, total))
