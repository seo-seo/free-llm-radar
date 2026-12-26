#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""站点门禁：对比度 / hreflang 互指 / 结构完整性 / 空页 / JSON-LD。

任何一项 FAIL 即退出码 1，禁止部署。
"""
import os, re, sys, json, glob, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DIST = os.path.join(ROOT, "dist")
sys.path.insert(0, os.path.join(ROOT, "src"))
from i18n import LANGS  # noqa: E402

fails, warns = [], []


def fail(m): fails.append(m)
def warn(m): warns.append(m)


# ---------- 1. 对比度 ----------
def lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def cr(a, b):
    l1, l2 = sorted([lum(a), lum(b)], reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


import re as _re
_html = open(os.path.join(DIST, "en/index.html"), encoding="utf-8").read()
_css = _re.search(r"<style>(.*?)</style>", _html, _re.S).group(1)


def _tokens(block):
    return dict(_re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", block))


_root = _re.search(r":root\{([^}]*)\}", _css).group(1)
_light = _css.split("prefers-color-scheme:light")[1]
_light = _light[_light.index("{"):_light.index("}")]
DARK = _tokens(_root)
LIGHT = _tokens(_root + _light)
DARK_PAL, LIGHT_PAL = DARK, LIGHT
PAIRS = [("fg", "bg"), ("fg2", "bg"), ("fg3", "bg"), ("fg", "bg2"), ("fg2", "bg2"),
         ("fg2", "bg3"), ("fg", "bg3"), ("ac", "bg"), ("ac", "bg2"), ("ac", "bg3"),
         ("ac2", "bg3"), ("ln", "bg"), ("ln", "bg2"), ("fg3", "bg2"), ("fg3", "bg3"),
         ("ok", "bg"), ("no", "bg"), ("wa", "bg"), ("ok", "bg2"), ("no", "bg2")]
for nm, pal in (("dark", DARK_PAL), ("light", LIGHT_PAL)):
    for f, b in PAIRS:
        r = cr(pal[f], pal[b])
        if r < 4.5:
            fail(f"对比度 {nm}: {f}({pal[f]}) on {b}({pal[b]}) = {r:.2f} < 4.5")


# ---------- 2/3/4. 页面检查 ----------
pages = glob.glob(os.path.join(DIST, "**", "index.html"), recursive=True)
if not pages:
    fail("dist 为空")

slug_by_hl = {hl: s for s, _, hl, _ in LANGS}
n_langpages = 0
empty = []

for p in pages:
    rel = os.path.relpath(p, DIST).replace("\\", "/")
    src = open(p, encoding="utf-8").read()
    # 根 index 无 hreflang 组（重定向页，允许）
    if rel == "index.html":
        continue
    n_langpages += 1
    # hreflang 互指
    got = re.findall(r'<link rel="alternate" hreflang="([^"]+)"', src)
    need = {hl for _, _, hl, _ in LANGS} | {"x-default"}
    miss = need - set(got)
    if miss:
        fail(f"{rel} hreflang 缺 {sorted(miss)}")
    # canonical 自指
    m = re.search(r'<link rel="canonical" href="([^"]+)"', src)
    if not m:
        fail(f"{rel} 缺 canonical")
    if not re.search(r"<title>[^<]{8,}</title>", src):
        fail(f"{rel} title 过短")
    if not re.search(r'<meta name="description" content="[^"]{20,}"', src):
        fail(f"{rel} description 过短")
    # 空页 / 薄页
    text = re.sub(r"<script.*?</script>|<style.*?</style>", "", src, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", html.unescape(text)).strip()
    if len(text) < 420:
        empty.append((rel, len(text)))
    # 标签配平（粗查）
    for tag in ("div", "table", "ul", "section"):
        o = len(re.findall(rf"<{tag}[\s>]", src))
        c = len(re.findall(rf"</{tag}>", src))
        if o != c:
            fail(f"{rel} <{tag}> 不配平 {o}/{c}")
    # JSON-LD 可解析
    for lm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', src, re.S):
        try:
            json.loads(lm.group(1))
        except Exception as e:
            fail(f"{rel} JSON-LD 解析失败: {e}")

if empty:
    for rel, n in empty[:12]:
        fail(f"薄页 {rel} 仅 {n} 字符")
    if len(empty) > 12:
        fail(f"…另有 {len(empty)-12} 个薄页")

# ---------- 5. 必需文件 ----------
for f in ("sitemap.xml", "robots.txt", "llms.txt", "llms-full.txt", "404.html",
          "methodology/index.html", "en/index.html"):
    path = os.path.join(DIST, f)
    if not os.path.exists(path):
        fail(f"缺文件 {f}")

# sitemap 条数
sm = open(os.path.join(DIST, "sitemap.xml"), encoding="utf-8").read()
n_url = sm.count("<loc>")
if n_url < 2000:
    fail(f"sitemap 仅 {n_url} 条 URL")

print(f"页面数 {len(pages)}（含根重定向）· 语种页 {n_langpages} · sitemap {n_url}")
print(f"FAIL {len(fails)} · WARN {len(warns)}")
for m in fails[:25]:
    print("  FAIL", m)
if len(fails) > 25:
    print(f"  …另 {len(fails)-25} 条")
for m in warns[:10]:
    print("  WARN", m)
sys.exit(1 if fails else 0)
