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
# 2026-12-27 起：:root 为浅色（Apple 光面优先），深色在 prefers-color-scheme:dark 块里覆盖
if "prefers-color-scheme:dark" in _css:
    _dark = _css.split("prefers-color-scheme:dark")[1]
    _dark = _dark[_dark.index("{"):_dark.index("}")]
    LIGHT = _tokens(_root)
    DARK = _tokens(_root + _dark)
else:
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

# ---------- 4b. 本语种内容完整性（2026-12-27） ----------
# 教训代码化：FAQ 曾经只有英文、死路页正文只有英文、失效说法页根本不存在。
for slug, _, _, _ in LANGS:
    home = open(os.path.join(DIST, slug, "index.html"), encoding="utf-8").read()
    if '"@type": "FAQPage"' not in home:
        fail(f"{slug}/ 缺 FAQPage 结构化数据")
    if home.count('"@type": "Question"') < 5:
        fail(f"{slug}/ FAQ 问题数 {home.count('"@type": "Question"')} < 5")
    dead = os.path.join(DIST, slug, "dead-ends", "index.html")
    if not os.path.exists(dead):
        fail(f"{slug}/dead-ends/ 缺失")
    else:
        dsrc = open(dead, encoding="utf-8").read()
        if "English only" in dsrc or "仅提供英文" in dsrc or "只有英文" in dsrc:
            fail(f"{slug}/dead-ends/ 仍在声明英文正文")
        if dsrc.count("<tr>") < 10:
            fail(f"{slug}/dead-ends/ 表格行过少，正文可能缺失")
    stale = os.path.join(DIST, slug, "stale-claims", "index.html")
    if not os.path.exists(stale):
        fail(f"{slug}/stale-claims/ 缺失")
    else:
        ssrc = open(stale, encoding="utf-8").read()
        if ssrc.count("<tr>") < 5:
            fail(f"{slug}/stale-claims/ 条目行不足 5")

# ---------- 4c. 记录正文语言（2026-12-27 教训） ----------
# 教训：数据记录（名称/地区/可信度/供应链/限额说明）只有中文原稿，曾直接铺到 /en/ 详情页，
# 造成英文页夹中文。现用英文锚稿渲染所有语种，中文只允许出现在 zh-cn / zh-tw 与日报原文。
import glob as _glob
CJK = re.compile(r"[\u4e00-\u9fff]")
# 日文正文本来就用汉字，不能用 CJK 区间判；只查「简体专属字」（日文从不这样写）。
SIMP_ONLY = re.compile(
    "[这说们时个为关开对从门问题实际经历发现应该还让觉东车电话读听语认识习见种样网络员银钱购买卖单据简复杂额证编无变]"
)
zh_ok = {"zh-cn", "zh-tw"}
offenders = []
for slug, _, _, _ in LANGS:
    if slug in zh_ok:
        continue
    for f in _glob.glob(os.path.join(DIST, slug, "**", "*.html"), recursive=True):
        if os.sep + "daily" + os.sep in f:
            continue
        txt = open(f, encoding="utf-8").read()
        txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", txt, flags=re.S)
        # 语言切换器按惯例用各语言自身文字标注（简体中文/日本語/한국어），不算夹中文
        txt = re.sub(r'<a[^>]*hreflang="[^"]*"[^>]*>.*?</a>', " ", txt, flags=re.S)
        txt = re.sub(r"<[^>]+>", " ", txt)
        probe = SIMP_ONLY if slug == "ja" else CJK
        m = probe.search(txt)
        if m:
            offenders.append(os.path.relpath(f, DIST) + " :: " + txt[max(0, m.start() - 20):m.start() + 20].strip())
if offenders:
    fail(f"{len(offenders)} 个非中文页夹中文：{offenders[:6]}")

REC_FILES = [os.path.join(ROOT, "src", "record_en_part%d.json" % i) for i in (1, 2, 3)]
if all(os.path.exists(f) for f in REC_FILES):
    cov = {}
    for f in REC_FILES:
        cov.update(json.load(open(f, encoding="utf-8")))
    raw = json.load(open(os.path.join(os.path.dirname(ROOT), "免费模型福利数据源.json"), encoding="utf-8"))
    want = [e["id"] for e in raw["entries"]]
    miss = [i for i in want if i not in cov]
    if miss:
        fail(f"英文记录锚稿缺 {len(miss)} 条：{miss[:5]}")
    for i in want:
        v = cov.get(i) or {}
        for k in ("name", "region", "credibility", "supply_chain", "notes"):
            if not str(v.get(k, "")).strip():
                fail(f"英文记录锚稿 {i} 缺字段 {k}")
else:
    warn("英文记录锚稿文件不全，回落中文原值")

# ---------- 5. 必需文件 ----------
for f in ("sitemap.xml", "robots.txt", "llms.txt", "llms-full.txt", "404.html",
          "methodology/index.html", "en/index.html"):
    path = os.path.join(DIST, f)
    if not os.path.exists(path):
        fail(f"缺文件 {f}")

# sitemap 条数
sm = open(os.path.join(DIST, "sitemap.xml"), encoding="utf-8").read()
n_url = sm.count("<loc>")
# 语言只加不减：URL 总数不得低于 2026-12-27 的 2875（加页可以，掉页不行）
MIN_URLS = 2875
if n_url < MIN_URLS:
    fail(f"sitemap 仅 {n_url} 条 URL，低于下限 {MIN_URLS}")
if n_url != len(urls := sorted(set(re.findall(r"<loc>[^<]+</loc>", sm)))):
    fail(f"sitemap 有重复 URL：{n_url} 条 loc，去重后 {len(urls)}")

print(f"页面数 {len(pages)}（含根重定向）· 语种页 {n_langpages} · sitemap {n_url}")
print(f"FAIL {len(fails)} · WARN {len(warns)}")
for m in fails[:25]:
    print("  FAIL", m)
if len(fails) > 25:
    print(f"  …另 {len(fails)-25} 条")
for m in warns[:10]:
    print("  WARN", m)
sys.exit(1 if fails else 0)
