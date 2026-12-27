#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""free.viviai.com 静态站点生成器。

输入：../免费模型福利数据源.json + build/daily_index.json + src/i18n.py
输出：dist/**（纯静态，无 JS 依赖）
"""
import json, os, re, html, shutil, sys
from datetime import date, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PROJ = os.path.dirname(ROOT)
DATA = os.path.join(PROJ, "免费模型福利数据源.json")
OVERLAP_FILE = os.path.join(ROOT, "data", "overlap.json")
DAILY = os.path.join(HERE, "daily_index.json")
DIST = os.path.join(ROOT, "dist")
BASE = "https://free.viviai.com"

sys.path.insert(0, os.path.join(ROOT, "src"))
from i18n import LANGS, T, t, section_label  # noqa: E402

TODAY = date.today().isoformat()

# ---------- 归一化 ----------

def esc(s):
    return html.escape(str(s or ""), quote=True)


def short_name(name, limit=46):
    """从长标题里取一个短名：截到第一个分隔符。"""
    s = re.split(r"[·（(]", str(name))[0].strip()
    s = re.sub(r"\s+", " ", s)
    return s[:limit].rstrip(" -—、,")


def norm_bool(v):
    s = str(v or "")
    if s.startswith("否") or s.startswith("无") or s.startswith("不需要"):
        return "no"
    if s.startswith("是") or s.startswith("需要") or s.startswith("须"):
        return "yes"
    return "unknown"


TYPE_MAP = {"免密网关": "ty_keyless", "注册免费层": "ty_register",
            "福利活动": "ty_promo", "聚合项目": "ty_aggregator"}
MODE_MAP = {"速率受限": "fm_rate_limited", "一次": "fm_onetime",
            "限时": "fm_limited_time", "永久": "fm_permanent"}
STATUS_MAP = {"有效": "st_active", "失效": "st_retired", "波动": "st_flapping"}
TOS_MAP = {"低": "tos_low", "中": "tos_mid", "高": "tos_high"}


def norm_type(v):
    return TYPE_MAP.get(str(v).strip(), "ty_aggregator")


def norm_mode(v):
    s = str(v or "")
    for k, val in MODE_MAP.items():
        if k in s:
            return val
    return "fm_rate_limited"


def norm_status(v):
    return STATUS_MAP.get(str(v).strip(), "st_active")


def norm_tos(v):
    s = str(v or "")
    for k, val in TOS_MAP.items():
        if k in s:
            return val
    return "tos_low"


def days_live(first_found, last=TODAY):
    try:
        a = datetime.strptime(first_found, "%Y-%m-%d").date()
        b = datetime.strptime(last, "%Y-%m-%d").date()
        return max(0, (b - a).days)
    except Exception:
        return None


def quota_line(e, lang):
    lim = e.get("limits") or {}
    parts = []
    for k, lbl in (("RPM", "lbl_rpm"), ("RPD", "lbl_rpd"), ("TPM", "lbl_tpm"), ("concurrent", "lbl_concurrent")):
        v = str(lim.get(k) or "").strip()
        if v and v not in ("—", "-", "未公开", "未知"):
            parts.append(f"{t(lang,lbl)} {esc(v)}")
    if not parts:
        return t(lang, "unknown")
    return " · ".join(parts)


# ---------- 样式 ----------

_SECNO = re.compile(r"^\s*(\d{2})\s*[\u2014\u2013-]\s*")

def h2(text):
    """章节标题：把前导 "01 — " 编号剥到 .secno，正文只留标题本身。"""
    m = _SECNO.match(text or "")
    if m:
        return f'<h2><span class="secno">{m.group(1)}</span> {esc(_SECNO.sub("", text).strip())}</h2>'
    return f"<h2>{esc(text)}</h2>"

CSS = """/* Hallmark · macrostructure: Ledger · tone: austere · anchor hue: 40 · surface: tinted · nav: N2 · footer: Ft1 · hero: Colophon · posture: restrained · shape: data ledger, hairlines over cards */
/* Hallmark · gate 67 · provider acronyms (LLMTR and the like) are institution names, kept in caps but wrapped in <abbr> at render time, so the caps are a name and not a tracked label. Not waived: the gate is Floor; the markup is the fix. */
:root{
--f-body:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue","PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans SC","Noto Sans Arabic","Noto Sans Hebrew","Noto Sans Thai","Noto Sans Devanagari",sans-serif;
--f-mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
--s1:4px;--s2:8px;--s3:12px;--s4:16px;--s5:20px;--s6:24px;--s8:32px;--s10:40px;--s12:48px;--s16:64px;--s20:80px;
--bg:#0b1220;--bg2:#111a2b;--bg3:#18233a;--fg:#e8eef7;--fg2:#a9b8cb;--fg3:#8698ad;
--line:#1f2c40;--line2:#2f3f58;--ac:#e0ad52;--ac2:#f0c983;--ok:#63e0a2;--no:#ff9a8a;--wa:#e8bd6d;--ln:#93bde0
}
@media (prefers-color-scheme:light){:root{--bg:#f6f9fc;--bg2:#eef3f9;--bg3:#e3eaf3;--fg:#0d253d;--fg2:#3b4e65;--fg3:#54687e;
--line:#e3e8ee;--line2:#c3cfdd;--ac:#855611;--ac2:#6b4510;--ok:#0f6b45;--no:#a3241a;--wa:#7a4a00;--ln:#0b4f82}}
*{box-sizing:border-box;margin:0;padding:0}
html,body{overflow-x:clip}
body{background:var(--bg);color:var(--fg);font:15.5px/1.62 var(--f-body);-webkit-font-smoothing:antialiased;font-weight:400}
a{color:var(--ln);text-decoration:none}
a:hover{text-decoration:underline;text-underline-offset:3px}
:focus-visible{outline:2px solid var(--ac);outline-offset:2px}
a:active,summary:active,.langs a:active{opacity:.7}
.wrap{max-width:1080px;margin:0 auto;padding:0 var(--s6) var(--s20)}
header.top{border-bottom:1px solid var(--line);padding:var(--s4) 0 var(--s3);margin-bottom:var(--s12)}
.bar{display:flex;flex-wrap:wrap;gap:var(--s4);align-items:baseline;justify-content:space-between}
.brand{font-size:17.5px;font-weight:420;color:var(--fg);letter-spacing:-.012em}
.brand a{color:var(--fg)}
.tagline{font-size:12.5px;color:var(--fg3);max-width:42ch;text-align:right}
.spark{display:flex;gap:2px;align-items:flex-end;height:44px;margin:var(--s4) 0 var(--s2)}
.sparkbar{flex:1;display:flex;flex-direction:column;justify-content:flex-end;height:100%}
.sparkbar i{display:block;background:var(--fg3);opacity:.55;min-height:2px}
.sparkcap{display:flex;flex-wrap:wrap;gap:var(--s1) var(--s4);font-size:12.5px;color:var(--fg3);margin:0 0 var(--s3)}
.sparkcap span+span{padding-left:var(--s4);border-left:1px solid var(--line2)}
nav.main{display:flex;flex-wrap:wrap;gap:var(--s5);font-size:13.5px}
nav.main a{color:var(--fg2);border-bottom:1px solid transparent;padding-bottom:var(--s1)}
nav.main a:hover{color:var(--fg);border-bottom-color:var(--line2);text-decoration:none}
h1{font-size:clamp(31px,4.6vw,51px);line-height:1.06;font-weight:300;letter-spacing:-.028em;margin-bottom:var(--s4);text-wrap:balance;max-width:26ch}
.lede{color:var(--fg2);font-size:17px;line-height:1.55;font-weight:380;max-width:60ch;margin-bottom:var(--s8)}
h2{font-size:20px;font-weight:420;margin:var(--s10) 0 var(--s3);letter-spacing:-.015em;text-wrap:balance}
h3{font-size:16px;font-weight:520;margin:var(--s6) 0 var(--s2);letter-spacing:-.008em;text-wrap:balance}
p{color:var(--fg2);margin-bottom:var(--s3);max-width:70ch}
strong,b{color:var(--fg);font-weight:560}
.secno{display:block;font-size:12px;font-weight:600;color:var(--fg3);font-variant-numeric:tabular-nums;margin-bottom:var(--s1);letter-spacing:0}
.count{display:inline-block;margin-left:var(--s3);font-variant-numeric:tabular-nums;color:var(--fg3);font-size:15px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(164px,1fr));gap:0;margin:var(--s6) 0 var(--s8);border-top:1px solid var(--line2);border-bottom:1px solid var(--line2)}
.card{padding:var(--s4) var(--s5) var(--s4) 0;border:0;border-radius:0;background:none}
.card + .card{border-left:1px solid var(--line);padding-left:var(--s5)}
.card .k{font-size:12.5px;letter-spacing:0;text-transform:none;color:var(--fg3);font-weight:500;margin-bottom:var(--s1)}
.card .v{font-size:29px;font-weight:340;line-height:1.1;color:var(--fg);font-variant-numeric:tabular-nums;letter-spacing:-.022em}
.card .v.date{font-size:20px;font-weight:340;letter-spacing:-.012em}
.card .v small{font-size:13px;font-weight:600;color:var(--fg2);margin-left:var(--s1)}
.card .n{display:block;font-size:13px;color:var(--fg3);margin:0 0 var(--s3)}
.note-x{font-size:12.5px;color:var(--fg3);margin-top:var(--s2);max-width:30ch}
table{width:100%;border-collapse:collapse;margin:var(--s5) 0 var(--s6);font-size:13px}
th,td{text-align:left;padding:var(--s2) var(--s3);border-bottom:1px solid var(--line);vertical-align:middle}

td{font-size:13px;line-height:1.45}
td .tag{border:0;padding:0;background:none;font-size:12.5px;font-weight:600;margin:0}
th{font-size:12.5px;letter-spacing:0;text-transform:none;font-weight:500;color:var(--fg3);background:none;border-bottom:1px solid var(--line2);white-space:nowrap}
td{color:var(--fg2);font-variant-numeric:tabular-nums}
td b{color:var(--fg)}
td.nm a{color:var(--fg);font-weight:500}
td.nm a:hover{color:var(--ac2)}
tbody tr:hover{background:var(--bg2)}
.scroll{overflow-x:auto}
.tag{display:inline-block;font-size:11.5px;font-weight:600;padding:1px var(--s2);border-radius:3px;margin:0 var(--s1) 0 0;border:1px solid;letter-spacing:0}
.t-ok{color:var(--ok);border-color:currentColor}
.t-no{color:var(--no);border-color:currentColor}
.t-mid{color:var(--fg2);border-color:currentColor}
.t-wa{color:var(--wa);border-color:currentColor}
.t-nu{color:var(--fg3);border-color:var(--line2)}
details{margin:0;border-top:1px solid var(--line);padding:0}
details summary{cursor:pointer;font-size:14px;line-height:1.5;padding:var(--s3) 0 var(--s3) 0;list-style:none;display:flex;gap:var(--s3);align-items:baseline}
details summary::-webkit-details-marker{display:none}
details summary::before{content:"+";color:var(--fg3);font-variant-numeric:tabular-nums;font-weight:600}
details[open] summary::before{content:"−"}
details p{font-size:13.5px;line-height:1.6;padding-bottom:var(--s3);max-width:70ch}
ul,ol{margin:0 0 var(--s5) 0;padding-left:var(--s5)}
li{color:var(--fg2);margin-bottom:var(--s2)}
.item{border:0;border-top:1px solid var(--line);border-radius:0;padding:var(--s4) 0;margin:0;background:none}
.item h3{margin:0 0 var(--s1);font-size:16px}
.item .meta{font-size:13px;color:var(--fg3);font-variant-numeric:tabular-nums}
.note{background:none;border:1px solid var(--line);border-radius:0;padding:var(--s4) var(--s5);margin:var(--s5) 0;font-size:14.5px;color:var(--fg2);position:relative}
.note::before{content:"";position:absolute;left:-1px;top:-1px;width:6px;height:6px;background:var(--ac)}
.note.warn::before{background:var(--no)}
.note.ok::before{background:var(--ok)}
.note p:last-child{margin-bottom:0}
.cnt{color:var(--fg3);font-variant-numeric:tabular-nums;font-weight:500;font-size:13px;margin:0 0 var(--s3)}
.corr{position:relative;padding-left:var(--s5)}
.corr::before{content:"";position:absolute;left:0;top:22px;width:6px;height:6px;background:var(--corr,var(--ac))}
.corr .tag{margin-top:0}
.corr h3{margin-bottom:var(--s2)}
.itemh{font-size:17px;font-weight:420;margin:0 0 var(--s1);letter-spacing:-.012em}
.meta{display:flex;flex-wrap:wrap;gap:var(--s1) var(--s3);font-size:13px;color:var(--fg3);font-variant-numeric:tabular-nums}
.meta span+span{padding-left:var(--s3);border-left:1px solid var(--line)}
.qa{margin:var(--s4) 0 var(--s6);max-width:74ch}
.qa dt{font-weight:520;color:var(--fg);padding-top:var(--s4);border-top:1px solid var(--line);font-size:15px}
.qa dt:first-child{border-top:0;padding-top:0}
.qa dd{color:var(--fg2);padding:var(--s2) 0 var(--s4);margin:0;font-size:14.5px;line-height:1.62}
.metric{display:flex;flex-wrap:wrap;gap:var(--s2) var(--s4);align-items:baseline;font-size:14px;margin:0 0 var(--s2);color:var(--fg2)}
.metric span+span{padding-left:var(--s4);border-left:1px solid var(--line2)}
.metalist{display:flex;flex-wrap:wrap;gap:var(--s2) var(--s5);font-size:12.5px;color:var(--fg3)}
.metalist span+span{position:relative;padding-left:var(--s5)}
.metalist span+span::before{content:"";position:absolute;left:0;top:.62em;width:8px;height:1px;background:var(--line2)}
code{font-family:var(--f-mono);font-size:.88em;background:var(--bg3);border:1px solid var(--line);border-radius:3px;padding:1px var(--s1);color:var(--ac2)}
pre{background:var(--bg2);border:1px solid var(--line);border-radius:0;padding:var(--s4);overflow-x:auto;font-size:12.5px;margin:var(--s4) 0}
pre code{background:none;border:none;padding:0;color:var(--fg2)}
.langs{display:flex;flex-wrap:wrap;gap:var(--s2) var(--s3);margin:var(--s6) 0 0;align-items:baseline}
.langs a{font-size:12.5px;color:var(--fg2);padding:0}
.langs a.on{color:var(--fg);font-weight:650;text-decoration:underline;text-underline-offset:3px}
.langs a:hover{color:var(--fg)}

footer{border-top:1px solid var(--line);margin-top:var(--s16);padding-top:var(--s6);font-size:13px;color:var(--fg3)}
footer p{font-size:13px;color:var(--fg3);max-width:74ch}
.pager{display:flex;justify-content:space-between;gap:var(--s4);margin:var(--s8) 0 0;font-size:14px}
.rtl{direction:rtl;text-align:right}
.rtl .langs{direction:rtl}
.rtl .card + .card{border-left:0;border-right:1px solid var(--line);padding-left:0;padding-right:var(--s5)}
.rtl .metric span+span{border-left:0;border-right:1px solid var(--line2);padding-left:0;padding-right:var(--s4)}
@media (min-width:721px){table.nw td:nth-child(n+2):nth-child(-n+8){white-space:nowrap}}
table{width:100%}
table td{vertical-align:top}
table td:first-child,table th:first-child{min-width:150px}
table td:last-child{min-width:120px}
table .wide{white-space:normal!important;min-width:280px}
@media (max-width:640px){
body{font-size:15px;line-height:1.58}
.wrap{padding:0 var(--s4) var(--s16)}
h1{font-size:26px;line-height:1.2}
.lede{font-size:15px;margin-bottom:var(--s6)}
h2{margin-top:var(--s8)}
.cards{grid-template-columns:1fr;margin-bottom:var(--s8)}
.card{padding:var(--s2) 0}
.card + .card{border-left:0;border-top:1px solid var(--line);padding-left:0}
.card .v{font-size:21px}
.card .v.date{font-size:18px}
nav.main{gap:0 var(--s4);font-size:13px;margin-top:var(--s2)!important;overflow-x:auto;flex-wrap:nowrap;scrollbar-width:none;-webkit-overflow-scrolling:touch}
nav.main::-webkit-scrollbar{display:none}
nav.main a{white-space:nowrap}
.brand{font-size:17px}
header.top{margin-bottom:var(--s6);padding:var(--s3) 0 var(--s2)}
table{font-size:12.5px;min-width:620px}
bdi{white-space:nowrap}
th,td{padding:var(--s2)}
td{font-size:12.5px}
.spark{height:34px}
.pager{margin-top:var(--s6)}
footer{margin-top:var(--s12)}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
"""


# ---------- 布局 ----------

def hreflang_block(path_after_lang, extra=""):
    """17 语种 + x-default 互指。path_after_lang 形如 '/models/' 或 '/models/fm-1/'"""
    out = []
    for slug, _, hl, _ in LANGS:
        out.append(f'<link rel="alternate" hreflang="{hl}" href="{BASE}/{slug}{path_after_lang}">')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}/en{path_after_lang}">')
    return "\n".join(out)


def lang_switch(cur, path_after_lang):
    items = []
    for slug, name, hl, _ in LANGS:
        cls = ' class="on"' if slug == cur else ""
        items.append(f'<a href="/{slug}{path_after_lang}" hreflang="{hl}"{cls}>{esc(name)}</a>')
    return f'<div class="langs">{"".join(items)}</div>'


def footer_meta(lang):
    """页脚：许可分层、免责、更新日。按 "·" 拆成 span，避免中圆点连排（gate 63）。"""
    parts = [x.strip() for x in t(lang, "license_note").split("\u00b7") if x.strip()]
    spans = "".join(f"<span>{esc(x)}</span>" for x in parts)
    tail = f'<p style="margin-top:8px">{esc(t(lang,"updated"))} {TODAY}</p>'
    if lang != "en":
        tail = (f'<p style="margin-top:8px">{esc(t(lang,"updated"))} {TODAY} \u00b7 '
                f'{esc(t(lang,"translated_note"))}</p>')
    return ('<p class="metalist">' + spans + "</p>"
            + f'<p style="margin-top:8px">{esc(t(lang,"disclaimer"))}</p>'
            + tail)


def page(lang, path_after_lang, title, desc, body, jsonld=None, rtl=False):
    d = t(lang, "site_name")
    # description 兜底：过短时补站点描述，保证各语种都够长
    desc = (desc or "").strip()
    _sd = t(lang, "site_desc")
    if len(desc.encode("utf-8")) < 110 and desc != _sd and _sd not in desc:
        desc = f"{desc} · {_sd}" if desc else _sd
    canon = f"{BASE}/{lang}{path_after_lang}"
    ld = ""
    if jsonld:
        for obj in (jsonld if isinstance(jsonld, list) else [jsonld]):
            ld += '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"
    dirattr = ' dir="rtl"' if rtl else ""
    return f"""<!DOCTYPE html>
<html lang="{dict((s,h) for s,_,h,_ in LANGS)[lang]}"{dirattr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
{hreflang_block(path_after_lang)}
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<style>{CSS}</style>
{ld}</head>
<body class="{'rtl' if rtl else ''}">
<div class="wrap">
<header class="top">
  <div class="bar">
    <div class="brand"><a href="/{lang}/">{esc(d)}</a></div>
  </div>
  <nav class="main" style="margin-top:12px">
    <a href="/{lang}/">{esc(t(lang,'nav_home'))}</a>
    <a href="/{lang}/models/">{esc(t(lang,'nav_models'))}</a>
    <a href="/{lang}/daily/">{esc(t(lang,'nav_daily'))}</a>
    <a href="/{lang}/overlap/">{esc(t(lang,'nav_overlap'))}</a>
    <a href="/{lang}/dead-ends/">{esc(t(lang,'nav_dead'))}</a>
    <a href="/{lang}/stale-claims/">{esc(t(lang,'nav_stale'))}</a>
    <a href="/methodology/">{esc(t(lang,'nav_method'))}</a>
  </nav>
</header>
{body}
<footer>
{footer_meta(lang)}
</footer>
</div>
</body>
</html>
"""


def write(relpath, content):
    p = os.path.join(DIST, relpath.lstrip("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)


# ---------- 数据加载 ----------

def load_records_en():
    """记录正文的英文锚稿（src/record_en_part*.json，由译校分批产出）。

    英文是站点的参照语种；记录正文（名称/地区/可信度/供应链/限额说明）只有中文原稿，
    因此统一用英文锚稿渲染所有语种，UI 文案仍按语种本地化。缺件时回落到中文原值。
    """
    out = {}
    for i in (1, 2, 3):
        p = os.path.join(ROOT, "src", "record_en_part%d.json" % i)
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                out.update(json.load(f))
    return out


REC_EN = load_records_en()


def load_endpoint_en():
    """端点/URL 注释的英文锚稿（src/endpoint_en.json）。"""
    p = os.path.join(ROOT, "src", "endpoint_en.json")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {}


EP_EN = load_endpoint_en()


def load_limits_en():
    """限额取值的英文锚稿（src/limits_en.json）。"""
    p = os.path.join(ROOT, "src", "limits_en.json")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {}


LIM_EN = load_limits_en()


def load():
    with open(DATA, encoding="utf-8") as f:
        raw = json.load(f)
    with open(DAILY, encoding="utf-8") as f:
        daily = json.load(f)
    entries = []
    for e in raw["entries"]:
        e = dict(e)
        o = REC_EN.get(e.get("id") or "") or {}
        if o:
            if o.get("name"):
                e["name"] = o["name"]
            if o.get("region"):
                e["region"] = o["region"]
            if o.get("credibility"):
                e["credibility"] = o["credibility"]
            if o.get("supply_chain"):
                e["supply_chain"] = o["supply_chain"]
            if o.get("notes"):
                e["limits"] = dict(e.get("limits") or {}, notes=o["notes"])
        lim = LIM_EN.get(e.get("id") or "") or {}
        if lim:
            e["limits"] = dict(e.get("limits") or {}, **lim)
        x = EP_EN.get(e.get("id") or "") or {}
        if x.get("upstream_endpoint"):
            e["upstream_endpoint"] = x["upstream_endpoint"]
        if x.get("url"):
            e["url"] = x["url"]
        e["short"] = short_name(e["name"])
        e["type_key"] = norm_type(e.get("type"))
        e["mode_key"] = norm_mode(e.get("free_mode"))
        e["status_key"] = norm_status(e.get("status"))
        e["tos_key"] = norm_tos((e.get("tos_risk") or {}).get("level"))
        e["key_b"] = norm_bool(e.get("key_required"))
        e["card_b"] = norm_bool(e.get("credit_card_required"))
        e["phone_b"] = norm_bool(e.get("phone_required"))
        e["train_b"] = norm_bool(e.get("data_training"))
        e["live_days"] = days_live(e.get("first_found"))
        entries.append(e)
    entries.sort(key=lambda x: (x["status_key"] != "st_active", x.get("first_found") or "", x["id"]), reverse=False)
    entries.sort(key=lambda x: x["status_key"] != "st_active")
    return raw, daily, entries


_CAPSW = re.compile(r"\b([A-Z]{2,})\b")


def nm(text):
    """名称渲染：纯大写缩写包 <abbr>（品牌真名不改写，也不让它冒充 uppercase 标签）。"""
    return _CAPSW.sub(r'<abbr>\1</abbr>', esc(text))


def tv(lang, key, fallback=""):
    """取译文：目标语种 → 英文 → 兜底值。用于数据自带的英文正文（死因、更正记录）。"""
    v = (T.get(lang) or {}).get(key) or T.get("en", {}).get(key)
    return v if v else fallback


_CJK = re.compile(r"[\u4e00-\u9fff]")


def clean_url(u):
    """数据里的 URL 有时被人工追加了中文备注（…/v1/models（当日实测 200））。
    备注不是路径，直接截断，避免生成带中文的坏链接。"""
    u = str(u or "").strip()
    m = _CJK.search(u)
    if m:
        u = u[: m.start()]
    return re.split(r"[（(，,;；]\s*$", u.rstrip("）) ,.;"))[0]


def src_label(lang, s):
    """引文标签：中文标题只在中文页显示，其它语种回落到域名+路径。

    来源标题是中文原始记录，无法逐条翻译成 17 语种；引用本身的价值在 URL，
    因此非中文页用 URL 作锚文本，避免英文页夹中文。
    """
    url = clean_url(s if isinstance(s, str) else (s.get("url") or ""))
    title = "" if isinstance(s, str) else (s.get("title") or "")
    if title and (lang in ("zh-cn", "zh-tw") or not _CJK.search(title)):
        return title
    host = re.sub(r"^https?://", "", url).rstrip("/")
    return host or title or url


def lv(v, lang):
    """限额取值渲染：纯数字区间里的连接号读作 to（英文正文不使用破折号）。"""
    if v is None or v == "":
        return t(lang, "unknown")
    s = str(v)
    s = re.sub(r"(\d)\s*[\u2013\u2014]\s*(\d)", r"\1 to \2", s)
    return s


def yn(lang, b):
    return {"yes": t(lang, "yes"), "no": t(lang, "no")}.get(b, t(lang, "unknown"))


# ---------- 视图 ----------

def view_home(lang, raw, daily, entries, rtl):
    live = [e for e in entries if e["status_key"] == "st_active"]
    days = daily["days"]
    latest = days[-1]
    n_days = len(days)

    rows = []
    for e in live[:7]:
        rows.append(f"""<tr>
<td class="nm"><a href="/{lang}/models/{e['id']}/">{nm(e['short'])}</a></td>
<td>{esc(t(lang,e['type_key']))}</td>
<td>{esc(t(lang,e['mode_key']))}</td>
<td><bdi>{e['live_days'] if e['live_days'] is not None else '—'}</bdi></td>
<td><bdi>{esc(e.get('last_verified') or '—')}</bdi></td></tr>""")

    # 时间线：条目数曲线（纯 CSS 柱状）
    maxv = max((d["entry_count"] or 0) for d in days) or 1
    bars = []
    for d in days[-30:]:
        v = d["entry_count"] or 0
        hgt = int(round(v / maxv * 100))
        bars.append(f'<div class="sparkbar" title="{d["date"]}: {v}"><i style="height:{hgt}%"></i></div>')
    chart = ('<div class="spark">' + "".join(bars) + "</div>"
             + f'<p class="sparkcap"><span dir="ltr"><bdi>{esc(days[-30]["date"])}</bdi> - <bdi>{esc(days[-1]["date"])}</bdi></span>'
             + f'<span>{esc(t(lang,"lbl_total"))} {maxv}</span></p>')

    dead_n = (raw.get("status_counts") or {}).get("失效", 0) or sum(1 for e in entries if e.get("status") == "失效")
    flip_n = sum(1 for c in raw.get("correction_log", []) if c.get("kind") == "verdict_flip")

    # FAQ：17 语种全部有问答（文案在 src/pages_*.py），同时输出 FAQPage
    QA = [(t(lang, f"faq_q{i}"), t(lang, f"faq_a{i}")) for i in range(1, 6)]
    items = "".join(f"<dt>{esc(q)}</dt><dd>{esc(a)}</dd>" for q, a in QA)
    faq_html = f'<h2>{esc(t(lang,"faq_h"))}</h2><dl class="qa">{items}</dl>'
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": dict((s, h) for s, _, h, _ in LANGS)[lang],
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in QA
        ],
    }

    body = f"""
<h1>{esc(t(lang,'h_home'))}</h1>
<p class="lede">{esc(t(lang,'site_desc'))}</p>

<div class="cards">
  <div class="card"><div class="k">{esc(t(lang,'lbl_total'))}</div><div class="v"><bdi>{len(entries)}</bdi></div><div class="n"><bdi>{len(live)}</bdi> {esc(t(lang,'lbl_instock'))}</div></div>
  <div class="card"><div class="k">{esc(t(lang,'lbl_days'))}</div><div class="v"><bdi>{n_days}</bdi></div><div class="n"><span dir="ltr"><bdi>{esc(days[0]['date'])}</bdi> - <bdi>{esc(latest['date'])}</bdi></span></div></div>
  <div class="card"><div class="k">{esc(t(lang,'lbl_last_verified'))}</div><div class="v date"><bdi>{esc(latest['date'])}</bdi></div><div class="n">{esc(t(lang,'daily_entries'))}: {latest['entry_count']}</div></div>
</div>

<h2>{esc(t(lang,'h_models'))}</h2>
<p class="n">{esc(t(lang,'since_note'))}</p>
<div class="scroll"><table class="nw">
<thead><tr><th>{esc(t(lang,'lbl_provider'))}</th><th>{esc(t(lang,'lbl_type'))}</th><th>{esc(t(lang,'lbl_quota'))}</th><th>{esc(t(lang,'lbl_in_stock_days'))}</th><th>{esc(t(lang,'lbl_last_verified'))}</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div>
<p><a href="/{lang}/models/">{esc(t(lang,'nav_models'))}</a></p>

<h2>{esc(t(lang,'h_daily'))}</h2>
{chart}
<p><a href="/{lang}/daily/">{esc(t(lang,'nav_daily'))}</a> <a class="sub" href="/{lang}/daily/{latest['date']}/">{esc(latest['date'])}</a></p>

<h2>{esc(t(lang,'h_dead'))}</h2>
<p>{esc(t(lang,'dead_intro'))}</p>
<p class="metric"><span><b>{dead_n}</b> {esc(t(lang,'dead_stat_gone'))}</span><span><b>{flip_n}</b> {esc(t(lang,'dead_stat_revived'))}</span></p>
<p><a href="/{lang}/dead-ends/">{esc(t(lang,'nav_dead'))}</a></p>
{faq_html}
{lang_switch(lang, "/")}
"""
    ld = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": t(lang, "site_name"),
        "description": t(lang, "site_desc"),
        "url": f"{BASE}/{lang}/",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "isAccessibleForFree": True,
        "creator": {"@type": "Organization", "name": "Viviai", "url": "https://viviai.com"},
        "dateModified": TODAY,
        "variableMeasured": ["free tier quota", "rate limit", "days live", "retirement status"],
    }
    if faq_ld:
        ld = {"@context": "https://schema.org", "@graph": [ld, faq_ld]}
    return page(lang, "/", f"{t(lang,'site_tagline')} · {t(lang,'site_name')}", t(lang, "site_desc"), body, ld, rtl)


def view_models(lang, entries, rtl):
    L = ' dir="ltr" style="text-align:left"' if rtl else ""
    VCLS = {"L1": "t-ok", "L2": "t-mid", "L3": "t-mid", "L4": "t-no"}
    rows = []
    for e in entries:
        cls = "t-ok" if e["status_key"] == "st_active" else "t-no"
        v = e.get("verifiability") or "—"
        rows.append(f"""<tr>
<td class="nm"><a href="/{lang}/models/{e['id']}/">{nm(e['short'])}</a></td>
<td>{esc(t(lang,e['type_key']))}</td>
<td>{esc(t(lang,e['mode_key']))}</td>
<td><span class="tag {cls}">{esc(t(lang,e['status_key']))}</span></td>
<td{L}><span class="tag {VCLS.get(v,'t-mid')}">{esc(v)}</span></td>
<td>{esc(t(lang,e['key_b']))}</td>
<td><bdi>{e['live_days'] if e['live_days'] is not None else '—'}</bdi></td>
<td{L}><bdi>{esc(e.get('last_verified') or '—')}</bdi></td></tr>""")

    groups = {k: [e for e in entries if (e.get("verifiability") or "") == k]
              for k in ("L1", "L2", "L3", "L4")}
    fold = ""
    for k in ("L1", "L2", "L3", "L4"):
        g = groups[k]
        names = "、 ".join(
            f'<a href="/{lang}/models/{e["id"]}/">{nm(e["short"])}</a>' for e in g[:12])
        more = f" … +{len(g)-12}" if len(g) > 12 else ""
        fold += (f'<details><summary><b>{esc(t(lang,"vfy_"+k))}</b>'
                 f' <span class="tag {VCLS[k]}">{len(g)}</span></summary>'
                 f'<p style="margin:8px 0 0">{names}{more or ""}</p></details>')

    body = f"""
<h1>{esc(t(lang,'h_models'))}</h1>
<p class="lede">{esc(t(lang,'table_hint'))}</p>
<h2>{esc(t(lang,'lbl_verifiability'))}</h2>
<p>{esc(t(lang,'vfy_h'))}</p>
<div style="margin:12px 0 28px">{fold}</div>
<div class="scroll"><table class="nw">
<thead><tr>
<th>{esc(t(lang,'lbl_provider'))}</th><th>{esc(t(lang,'lbl_type'))}</th><th>{esc(t(lang,'lbl_quota'))}</th>
<th>{esc(t(lang,'lbl_status'))}</th><th>{esc(t(lang,'lbl_verifiability'))}</th>
<th>{esc(t(lang,'lbl_key'))}</th><th>{esc(t(lang,'lbl_in_stock_days'))}</th><th>{esc(t(lang,'lbl_last_verified'))}</th>
</tr></thead><tbody>{''.join(rows)}</tbody></table></div>
{lang_switch(lang, "/models/")}
"""
    return page(lang, "/models/", f"{t(lang,'h_models')} · {t(lang,'site_name')}", t(lang, "site_desc"), body, None, rtl)


def view_entry(lang, e, rtl):
    lim = e.get("limits") or {}
    srcs = e.get("sources") or []
    src_html = "".join(
        f'<li><a href="{esc(clean_url(s if isinstance(s,str) else s.get("url","")))}" rel="nofollow noopener">{esc(src_label(lang, s))}</a></li>'
        for s in srcs) or f"<li>{esc(t(lang,'unknown'))}</li>"

    def row(label, val):
        return f'<tr><th style="width:34%">{esc(label)}</th><td>{val}</td></tr>'

    notes = esc((lim.get("notes") or "").strip()[:1200])
    rows = "".join([
        row(t(lang, "lbl_type"), esc(t(lang, e["type_key"]))),
        row(t(lang, "lbl_status"), f'<span class="tag {"t-ok" if e["status_key"]=="st_active" else "t-no"}">{esc(t(lang,e["status_key"]))}</span>'),
        row(t(lang, "lbl_quota"), esc(t(lang, e["mode_key"]))),
        row(t(lang, "lbl_rpm"), esc(lv(lim.get("RPM"), lang))),
        row(t(lang, "lbl_rpd"), esc(lv(lim.get("RPD"), lang))),
        row(t(lang, "lbl_tpm"), esc(lv(lim.get("TPM"), lang))),
        row(t(lang, "lbl_concurrent"), esc(lv(lim.get("concurrent"), lang))),
        row(t(lang, "lbl_key"), esc(t(lang, e["key_b"]))),
        row(t(lang, "lbl_card"), esc(t(lang, e["card_b"]))),
        row(t(lang, "lbl_phone"), esc(t(lang, e["phone_b"]))),
        row(t(lang, "lbl_training"), esc(t(lang, e["train_b"]))),
        row(t(lang, "lbl_tos"), esc(t(lang, e["tos_key"]))),
        row(t(lang, "lbl_region"), esc(e.get("region") or t(lang, "unknown"))),
        row(t(lang, "lbl_endpoint"), f'<code>{esc(e.get("upstream_endpoint") or "—")}</code>'),
        row(t(lang, "lbl_first_found"), esc(e.get("first_found") or "—")),
        row(t(lang, "lbl_in_stock_days"), (str(e["live_days"]) + f' <span style="font-size:12px;color:var(--fg3)">({esc(t(lang,"since_note"))})</span>') if e["live_days"] is not None else "—"),
        row(t(lang, "lbl_last_verified"), esc(e.get("last_verified") or "—")),
        row(t(lang, "lbl_cred"), esc(e.get("credibility") or "—")),
        row(t(lang, "lbl_chain"), esc(e.get("supply_chain") or "—")),
    ])

    body = f"""
<p style="font-size:13.5px"><a href="/{lang}/models/">← {esc(t(lang,'nav_models'))}</a></p>
<h1>{esc(e['short'])}</h1>
<p class="lede">{esc(e['name'])}</p>
<p><a href="{esc(e.get('url') or '#')}" rel="nofollow noopener">{esc(e.get('url') or '')}</a></p>
<div class="scroll"><table class="nw"><tbody>{rows}</tbody></table></div>
<h3>{esc(t(lang,'lbl_notes'))}</h3>
<pre><code>{notes or esc(t(lang,'unknown'))}</code></pre>
<p style="font-size:12.5px;color:var(--fg3)">{esc(t(lang,'translated_note'))}</p>
<h3>{esc(t(lang,'lbl_sources'))}</h3>
<ul>{src_html}</ul>
{lang_switch(lang, f"/models/{e['id']}/")}
"""
    ld = {
        "@context": "https://schema.org",
        "@type": "TechArticle",
        "headline": e["short"],
        "about": e["name"],
        "dateModified": e.get("last_verified") or TODAY,
        "datePublished": e.get("first_found") or TODAY,
        "isPartOf": {"@type": "Dataset", "name": t(lang, "site_name"), "url": f"{BASE}/{lang}/"},
    }
    return page(lang, f"/models/{e['id']}/", f"{e['short']} · {t(lang,'site_name')}", e["name"][:180], body, ld, rtl)


def view_daily_index(lang, daily, rtl):
    days = list(reversed(daily["days"]))
    items = []
    for d in days:
        top = d["sections"][0]["picks"][0]["name"] if d["sections"] and d["sections"][0]["picks"] else ""
        items.append(f"""<div class="item"><h2 class="itemh"><a href="/{lang}/daily/{d['date']}/">{esc(d['date'])}</a></h2>
<div class="meta"><span>{esc(t(lang,'daily_entries'))} <b>{d['entry_count'] or '0'}</b></span>{('<span>' + esc(top) + '</span>') if top else ''}</div></div>""")
    body = f"""
<h1>{esc(t(lang,'h_daily'))}</h1>
<p class="lede">{esc(t(lang,'daily_index_title'))}<span class="count">{len(days)}</span></p>
{''.join(items)}
{lang_switch(lang, "/daily/")}
"""
    return page(lang, "/daily/", f"{t(lang,'h_daily')} · {t(lang,'site_name')}", t(lang, "daily_index_title"), body, None, rtl)


def view_daily_day(lang, day, prev_d, next_d, rtl):
    secs = []
    for s in day["sections"]:
        if not s["title"]:
            continue
        lbl = section_label(lang, s["title"])
        inner = []
        for p in s["picks"]:
            tags = "".join(f'<span class="tag {"t-no" if x["cls"]=="dead" else ("t-wa" if x["cls"] in ("warn","hot") else "t-ok")}">{esc(x["text"])}</span>' for x in p["tags"])
            inner.append(f'<div class="item"><h3>{esc(p["name"])}</h3><div>{tags}</div>'
                         f'<p style="margin:8px 0 6px">{esc(p["body"][:700])}</p>'
                         f'<p style="font-size:13px;color:var(--fg3);margin:0">{esc(p["meta"][:420])}</p></div>')
        if not inner and s.get("extra"):
            for x in s["extra"]:
                inner.append(f'<div class="item"><p style="margin:0">{esc(x)}</p></div>')
        if inner:
            secs.append(f'<h2>{esc(lbl)}</h2><p style="font-size:13.5px;color:var(--fg3);margin-top:-6px">{esc(s["sub"])}</p>{"".join(inner)}')

    pager = ['<div class="pager">']
    pager.append(f'<div>{("← " + f"<a href=\"/{lang}/daily/{prev_d}/\">{prev_d}</a>") if prev_d else ""}</div>')
    pager.append(f'<div>{("'" + f'<a href="/{lang}/daily/{next_d}/">{next_d}</a>') if next_d else ""}</div>')
    pager.append("</div>")

    body = f"""
<p style="font-size:13.5px"><a href="/{lang}/daily/">← {esc(t(lang,'nav_daily'))}</a></p>
<h1>{esc(day['date'])}</h1>
<p class="lede">{esc(t(lang,'daily_entries'))}: <b>{day['entry_count'] or '—'}</b> · {esc(t(lang,'date_label'))} {esc(day['date'])}</p>
<div class="note">{esc(t(lang,'zh_source_note'))}</div>
{''.join(secs)}
{''.join(pager)}
{lang_switch(lang, f"/daily/{day['date']}/")}
"""
    ld = {"@context": "https://schema.org", "@type": "BlogPosting",
          "headline": f"{day['date']} · {t(lang,'h_daily')}", "datePublished": day["date"],
          "dateModified": day["date"], "inLanguage": dict((s,h) for s,_,h,_ in LANGS)[lang]}
    return page(lang, f"/daily/{day['date']}/", f"{day['date']} · {t(lang,'h_daily')} · {t(lang,'site_name')}",
                f"{t(lang,'daily_entries')}: {day['entry_count']}", body, ld, rtl)


CAUSE_ORDER = ["monetized", "shutdown", "capacity", "model_retired", "barrier"]
KIND_TAG = {
    "cause_misdiagnosis": "dk_cause_misdiagnosis",
    "domain_typo": "dk_domain_typo",
    "same_name_trap": "dk_same_name_trap",
    "source_quality": "dk_source_quality",
}


def _corr_card(lang, c, accent, rtl=False, idx=0):
    """一条更正记录：当时写了什么 / 其实是什么 / 为什么错 / 新增规则 / 证据"""
    d = ' dir="ltr" style="text-align:left"' if rtl else ""

    def row(label, val):
        return f'<tr><th style="width:20%">{esc(label)}</th><td{d}>{esc(val)}</td></tr>'

    def fld(name):
        return tv(lang, "cr%d_%s" % (idx, name), c.get(name, ""))

    rows = (row(t(lang, "corr_wrong"), fld("wrong"))
            + row(t(lang, "corr_right"), fld("right"))
            + row(t(lang, "corr_cause"), fld("cause"))
            + row(t(lang, "corr_rule"), fld("rule")))
    if c.get("evidence"):
        rows += row(t(lang, "corr_evidence"), fld("evidence"))
    tag = KIND_TAG.get(c.get("kind"), "")
    badge = f'<span class="tag t-wa">{esc(t(lang, tag))}</span>' if tag else ""
    tid, _, tname = c.get("target", "").partition(" / ")
    if not tname:
        tid, tname = "", tid
    return (f'<div class="item corr" style="--corr:{accent}">'
            f'<h3>{esc(tname or tid)}</h3>{badge}'
            f'<table style="margin:10px 0 0"><tbody>{rows}</tbody></table>'
            f'<p class="meta" style="margin:8px 0 0"><code>{esc(tid)}</code> · {esc(c.get("date", ""))}</p></div>')


def view_dead(lang, raw, entries, rtl):
    dead = [e for e in entries if e["status_key"] == "st_retired"]
    by_cause = {}
    for e in dead:
        by_cause.setdefault(e.get("death_cause") or "other", []).append(e)

    dnote = ' dir="ltr" style="text-align:left;font-size:13px"' if rtl else ' style="font-size:13px"'
    groups = []
    for cause in CAUSE_ORDER:
        rows = by_cause.get(cause) or []
        if not rows:
            continue
        trs = "".join(
            f'<tr><td class="nm"><a href="/{lang}/models/{e["id"]}/">{nm(e["short"])}</a></td><td>{esc(t(lang,e["type_key"]))}</td>'
            f'<td{dnote}>{esc(tv(lang, "dn_" + e["id"], e.get("death_note") or ""))}</td>'
            f'<td style="white-space:nowrap;font-size:13px">{esc(e.get("last_verified") or "—")}</td></tr>'
            for e in rows)
        groups.append(
            f'<h3>{esc(t(lang,"dc_"+cause))}</h3><p class="cnt">{len(rows)}</p>'
            f'<div class="scroll"><table class="nw"><thead><tr>'
            f'<th>{esc(t(lang,"lbl_provider"))}</th><th>{esc(t(lang,"lbl_type"))}</th>'
            f'<th>{esc(t(lang,"lbl_death"))}</th><th>{esc(t(lang,"lbl_last_verified"))}</th>'
            f'</tr></thead><tbody>{trs}</tbody></table></div>')

    corrs = raw.get("correction_log") or []
    flips = [c for c in corrs if c.get("kind") == "verdict_flip"]
    others = [c for c in corrs if c.get("kind") != "verdict_flip"]

    buried = "".join(_corr_card(lang, c, "--ok", rtl, corrs.index(c) + 1) for c in flips)
    causes = "".join(_corr_card(lang, c, "--wa", rtl, corrs.index(c) + 1) for c in others)

    stats = f"""
<div class="cards">
  <div class="card"><div class="k">{esc(t(lang,'dead_stat_gone'))}</div><div class="v">{len(dead)}</div><div class="n">{len(groups)} {esc(t(lang,'dead_stat_causes'))}</div></div>
  <div class="card"><div class="k">{esc(t(lang,'dead_stat_revived'))}</div><div class="v">{len(flips)}</div><div class="n">{esc(t(lang,'dead_buried_note'))}</div></div>
  <div class="card"><div class="k">{esc(t(lang,'dead_stat_causes'))}</div><div class="v">{len(groups)}</div><div class="n">{esc(t(lang,'dc_' + max(by_cause, key=lambda k: len(by_cause[k]))))} × {max(len(v) for v in by_cause.values())}</div></div>
</div>"""

    rules = "".join(f"<li>{esc(t(lang,'dead_rule_%d' % (i+1)))}</li>" for i in range(3))

    body = f"""
<h1>{esc(t(lang,'h_dead'))}</h1>
<p class="lede">{esc(t(lang,'dead_intro'))}</p>
{stats}

{h2(t(lang,'dead_h_confirmed'))}
<p>{esc(t(lang,'dead_d_confirmed'))}</p>
{''.join(groups)}

{h2(t(lang,'dead_h_buried'))}
<p>{esc(t(lang,'dead_d_buried'))}</p>
{buried or f"<p>{esc(t(lang,'unknown'))}</p>"}

{h2(t(lang,'dead_h_cause'))}
<p>{esc(t(lang,'dead_d_cause'))}</p>
{causes or f"<p>{esc(t(lang,'unknown'))}</p>"}

{h2(t(lang,'dead_h_rules'))}
<p>{esc(t(lang,'dead_d_rules'))}</p>
<ol>{rules}</ol>

{lang_switch(lang, "/dead-ends/")}
"""
    ld = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": t(lang, "h_dead"),
        "description": t(lang, "dead_d_confirmed"),
        "numberOfItems": len(dead) + len(flips) + len(others),
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": c.get("target", "")}
            for i, c in enumerate(corrs)
        ],
    }
    return page(lang, "/dead-ends/", f"{t(lang,'h_dead')} · {t(lang,'site_name')}",
                t(lang, "dead_desc"), body, ld, rtl)


def view_stale(lang, rtl):
    """失效说法页：被广泛转载但已经不成立的免费渠道。每条给来源说法 / 我方实测日 / 错误码 / 失效原因 / 还剩下什么。"""
    d = ' dir="ltr" style="text-align:left"' if rtl else ""

    heads = "".join(f"<th{d}>{esc(t(lang, 's%d_name' % i))}</th>" for i in (1, 2, 3))
    rows = ""
    for key in ("claim", "tested", "code", "why", "alive"):
        cells = "".join(f"<td{d}>{esc(t(lang, 's%d_%s' % (i, key)))}</td>" for i in (1, 2, 3))
        rows += f'<tr><th style="width:18%">{esc(t(lang, "stale_lbl_" + key))}</th>{cells}</tr>'

    body = f"""
<h1>{esc(t(lang,'h_stale'))}</h1>
<p class="lede">{esc(t(lang,'stale_intro'))}</p>
<p>{esc(t(lang,'stale_d_how'))}</p>
<div class="scroll"><table class="nw">
<thead><tr><th>{esc(t(lang,'stale_h_how'))}</th>{heads}</tr></thead>
<tbody>{rows}</tbody></table></div>
{lang_switch(lang, "/stale-claims/")}
"""
    ld = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": t(lang, "h_stale"),
        "description": t(lang, "stale_desc"),
        "numberOfItems": 3,
        "itemListElement": [
            {"@type": "ListItem", "position": i,
             "name": t(lang, "s%d_name" % i),
             "description": t(lang, "s%d_code" % i)}
            for i in (1, 2, 3)
        ],
    }
    return page(lang, "/stale-claims/", f"{t(lang,'h_stale')} · {t(lang,'site_name')}",
                t(lang, "stale_desc"), body, ld, rtl)


def load_overlap():
    if not os.path.isfile(OVERLAP_FILE):
        return None
    with open(OVERLAP_FILE, encoding="utf-8") as f:
        return json.load(f)


def view_overlap(lang, ov, rtl):
    if not ov:
        return page(lang, "/overlap/", t(lang, "h_overlap"),
                    t(lang, "ov_intro"),
                    f"<h1>{esc(t(lang,'h_overlap'))}</h1><p>{esc(t(lang,'unknown'))}</p>"
                    + lang_switch(lang, "/overlap/"), None, rtl)

    gws = [g for g in ov["gateways"] if g["free"] > 0]
    total_free = sum(g["free"] for g in gws)
    L = ' dir="ltr" style="text-align:left"' if rtl else ""
    stats = f"""
<div class="cards">
  <div class="card"><div class="k">{esc(t(lang,'ov_stat_gw'))}</div><div class="v">{len(ov['gateways'])}</div><div class="n"><span dir="ltr">200 OK × {len(ov['gateways'])}</span></div></div>
  <div class="card"><div class="k">{esc(t(lang,'ov_stat_free'))}</div><div class="v">{total_free}</div><div class="n"><span dir="ltr">Σ union · {len(gws)}/{len(ov['gateways'])}</span></div></div>
  <div class="card"><div class="k">{esc(t(lang,'ov_stat_dup'))}</div><div class="v">{len(ov['dominated'])}</div><div class="n"><span dir="ltr">A ⊂ B = ∅</span></div></div>
</div>"""

    pool_rows = "".join(
        f'<tr><td{L}><b>{esc(g["name"])}</b></td><td{L}>{g["models"]}</td>'
        f'<td{L}>{g["n_colon"]}</td><td{L}>{g["n_zero"]}</td><td{L}><b>{g["free"]}</b></td>'
        f'<td{L}><code>{esc(g["signature"])}</code></td></tr>'
        for g in sorted(gws, key=lambda x: -x["free"]))
    pool = f"""<div class="scroll"><table class="nw">
<thead><tr><th>{esc(t(lang,'lbl_provider'))}</th><th>{esc(t(lang,'lbl_total'))}</th>
<th><span dir="ltr">{esc(t(lang,'lbl_colon'))}</span></th><th>{esc(t(lang,'lbl_zero'))}</th>
<th>{esc(t(lang,'lbl_union'))}</th><th>{esc(t(lang,'lbl_sig'))}</th></tr></thead>
<tbody>{pool_rows}</tbody></table></div>"""

    pairs = [p for p in ov["pairs"] if p["inter"] >= 2][:10]
    pair_rows = "".join(
        f'<tr><td{L}><b>{esc(p["a"])}</b></td><td{L}><b>{esc(p["b"])}</b></td>'
        f'<td{L}>{p["inter"]}</td><td{L}>{p["union"]}</td>'
        f'<td{L}>{p["jaccard"]:.3f}</td>'
        f'<td{L}><span dir="ltr">{p["cover_a"]*100:.0f}% / {p["cover_b"]*100:.0f}%</span></td></tr>'
        for p in pairs)
    pair_tbl = f"""<div class="scroll"><table class="nw">
<thead><tr><th>A</th><th>B</th><th>{esc(t(lang,'lbl_inter'))}</th>
<th>{esc(t(lang,'lbl_union'))}</th><th><span dir="ltr">Jaccard</span></th>
<th>{esc(t(lang,'lbl_cover'))}</th></tr></thead>
<tbody>{pair_rows}</tbody></table></div>"""

    top = pairs[0] if pairs else None
    caveat = f"""<div class="note warn">
<p class="metric" dir="ltr"><span><b>{esc(t(lang,'lbl_colon'))}</b></span><span>{esc(t(lang,'lbl_jaccard'))} {top['colon_jaccard']:.3f}</span><span>{top['colon_inter']} / {top['colon_a']}</span></p>
<p style="margin:0">{esc(t(lang,'ov_d_caveat'))}</p></div>""" if top else ""

    body = f"""
<h1>{esc(t(lang,'h_overlap'))}</h1>
<p class="lede">{esc(t(lang,'ov_intro'))}</p>
{stats}

{h2(t(lang,'ov_h_pool'))}
<p>{esc(t(lang,'ov_d_pool'))}</p>
{pool}

{h2(t(lang,'ov_h_pairs'))}
<p>{esc(t(lang,'ov_d_pairs'))}</p>
{pair_tbl}

{h2(t(lang,'ov_h_caveat'))}
{caveat}

{h2(t(lang,'ov_h_verdict'))}
<p>{esc(t(lang,'ov_d_verdict'))}</p>

{lang_switch(lang, "/overlap/")}
"""
    ld = {"@context": "https://schema.org", "@type": "Dataset",
          "name": t(lang, "h_overlap"), "description": t(lang, "ov_intro"),
          "url": f"{BASE}/{lang}/overlap/", "dateModified": ov.get("generated", TODAY),
          "isAccessibleForFree": True,
          "variableMeasured": ["free model id intersection", "Jaccard overlap"]}
    return page(lang, "/overlap/", f"{t(lang,'h_overlap')} · {t(lang,'site_name')}",
                t(lang, "ov_intro"), body, ld, rtl)


def view_method():
    body = """
<h1>How we verify</h1>
<p class="lede">Every figure on this site carries the day it was read and the method used to read it. Nothing here is copied from another aggregator without a second source.</p>

<h2>1. Probe first, trust later</h2>
<p>Each entry is reached with a direct request (proxy variables cleared), follow-redirects on, recording status code, bytes downloaded, elapsed time and remote IP. A first 5xx or 4xx is always re-probed before it is recorded. A single failure is not evidence.</p>

<h2>2. Read the body, not the status</h2>
<p>A 503 with a 91-byte body and a 503 with a 120 KB body are different events. We fetch and read the body: a gateway error page (<code>upstream connect error</code>) means the site’s own backend is down, not that our exit IP was blocked. The two were confused once; this section exists because of it.</p>

<h2>3. Two independent sources, or it is labelled</h2>
<p>Anything not published by the provider itself is marked as single-source. Where a provider page and a third party disagree, the provider wins and the conflict is recorded.</p>

<h2>4. Count the days, not the list</h2>
<p>Every entry carries the date it was first seen. A quota that has been live 40 days and one seen yesterday are different products, and the page shows which is which.</p>

<h2>5. Deduplicate upstream, not downstream</h2>
<p>Two gateways offering the "same" free model may share one upstream. Before any total is quoted, free slots are intersected across providers; one pair was found to overlap 11 of 12 slots (Jaccard 0.688).</p>

<h2>6. Publish the failures</h2>
<p>The <a href="/en/dead-ends/">dead ends</a> page lists what we tried and what did not work. Negative results cost the same probe as positive ones and are far harder to copy.</p>

<h2>Limits of this dataset</h2>
<ul>
<li>Quota figures are <b>published values</b>, not measured throughput.</li>
<li>Reachability is checked from one network location in Beijing; a block seen here may not apply to you.</li>
<li>Free tiers change without notice. Always confirm on the provider's own page before depending on one.</li>
<li>We do not distribute API keys and we do not proxy anyone's traffic.</li>
</ul>
<p style="margin-top:24px"><a href="/en/">← Free LLM Radar</a></p>
"""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Method · Free LLM Radar</title>
<meta name="description" content="How free.viviai.com verifies free LLM API quotas: probe first, read the body, two sources, count the days.">
<link rel="canonical" href="{BASE}/methodology/">
{hreflang_block("/methodology/")}
<style>{CSS}</style></head>
<body><div class="wrap"><header class="top"><div class="bar"><div class="brand"><a href="/en/" style="color:inherit">Free LLM Radar</a> <span>·</span> which quotas are still live</div></div></header>
{body}
<footer>{footer_meta("en")}</footer></div></body></html>
"""


def view_licensing():
    body = """
<h1>Licensing</h1>
<p class="lede">A snapshot of free quotas is worth almost nothing a week later. What has value here is the record of change, and that part is licensed, not given away.</p>

<table><thead><tr><th>Tier</th><th>What you get</th><th>Terms</th></tr></thead><tbody>
<tr><td><b>Code</b></td><td>Generator, parsers, deploy gates</td><td>MIT. Use it, fork it, ship it.</td></tr>
<tr><td><b>Recent snapshot</b></td><td>The dataset as verified within the last 7 days</td><td>CC BY 4.0. Commercial use fine, attribution required.</td></tr>
<tr><td><b>Full history &amp; API</b></td><td>The complete time series: every status change, revival, retirement, plus machine access</td><td>By written licence.</td></tr>
</tbody></table>

<h2>What the licensed tier actually contains</h2>
<ul>
<li><b>Continuous time series</b>: daily state for every tracked entry, 2026-11-01 onward, no gaps.</li>
<li><b>Transition records</b>: the date each entry moved between live / rate-limited / card-required / gateway-error / retired, with the probe evidence behind the change.</li>
<li><b>Days-live distribution</b>: how long a free tier tends to survive, per provider type. This is the number that predicts whether a quota you find today will still exist next month.</li>
<li><b>Dead-end dataset</b>: what was tried and failed, with the failure class (quota exhausted / endpoint closed / moved to paid / card now required / WAF blocked). Negative results are the expensive half.</li>
<li><b>Structured export or API</b>: JSON, 25-field schema, stable field names.</li>
</ul>

<h2>Typical uses</h2>
<p>Routing decisions, cost baselines, procurement comparison, and research on how free-tier offerings decay over time.</p>

<h2>What is not for sale</h2>
<ul>
<li>API keys. This project distributes none and proxies no traffic.</li>
<li>Anything that would let a buyer present our verification as their own without attribution.</li>
</ul>

<h2>Pricing</h2>
<p>Three tiers, one of them free. No figure here is a quote: the owner has not signed off a price, so every paid cell reads “pending” until one is set. A number we cannot honour is worse than no number.</p>
<table><thead><tr><th>Tier</th><th>What it covers</th><th>Price</th><th>Billed</th></tr></thead><tbody>
<tr><td><b>Code</b></td><td>Generator, parsers, deploy gates</td><td>Free</td><td>Not applicable</td></tr>
<tr><td><b>Recent snapshot</b></td><td>The dataset as verified within the last 7 days</td><td>Free with attribution</td><td>Per publication</td></tr>
<tr><td><b>Full history and API</b></td><td>Continuous time series, transition records, dead-end set, machine access</td><td><b>Pending</b>, price not set</td><td>Per year or per dataset, undecided</td></tr>
</tbody></table>
<p>Two choices are still open, and this page will not guess them: whether history is billed per seat or per dataset, and whether machine access is bundled or quoted separately. Both are the owner's call, not ours to invent.</p>

<h2>Attribution</h2>
<p>For any use of the recent snapshot: <code>Source: Free LLM Radar, free.viviai.com (verified YYYY-MM-DD)</code></p>

<h2>中文说明</h2>
<p>分层授权：<b>代码 MIT</b>；<b>近 7 天快照 CC BY 4.0</b>（可商用，需署名）；<b>全量历史时间序列与 API 需单独书面授权</b>。免费额度表的单次快照会在一周内失效，真正有商业价值的是「变化记录」与「在架天数分布」，因此仅历史层收费。本站不分发任何 API Key。</p>

<h2>Contact</h2>
<p>Licence enquiries: the contact address on <a href="https://viviai.com">viviai.com</a>.</p>

<p style="margin-top:24px"><a href="/en/">← Free LLM Radar</a> · <a href="/methodology/">Method</a></p>
"""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Licensing · Free LLM Radar</title>
<meta name="description" content="Layered licence for free.viviai.com: code MIT, recent snapshots CC BY 4.0, full history and API by written licence.">
<link rel="canonical" href="{BASE}/licensing/">
{hreflang_block("/licensing/")}
<style>{CSS}</style></head>
<body><div class="wrap"><header class="top"><div class="bar"><div class="brand"><a href="/en/" style="color:inherit">Free LLM Radar</a> <span>·</span> licensing</div></div></header>
{body}
<footer>{footer_meta("en")}</footer></div></body></html>
"""


# ---------- 输出 ----------

def build():
    raw, daily, entries = load()
    ov_data = load_overlap()
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST, exist_ok=True)

    # 静态托管元文件：不参与页面生成，但必须进 dist（Cloudflare 静态资产会读 _headers）
    for meta in ("_headers", "_redirects"):
        src = os.path.join(ROOT, meta)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(DIST, meta))
    # IndexNow 校验文件：{key}.txt 必须可公开访问
    for fn in os.listdir(ROOT):
        if fn.endswith(".txt") and len(fn) == 36 and all(c in "0123456789abcdef" for c in fn[:-4]):
            shutil.copy2(os.path.join(ROOT, fn), os.path.join(DIST, fn))

    urls = []
    days = daily["days"]
    # 排除掉日报覆盖不到的日子：daily 只有 52 天，用它在站点上展示

    for slug, name, hl, d in LANGS:
        rtl = d == "rtl"
        write(f"{slug}/index.html", view_home(slug, raw, daily, entries, rtl))
        write(f"{slug}/models/index.html", view_models(slug, entries, rtl))
        write(f"{slug}/daily/index.html", view_daily_index(slug, daily, rtl))
        write(f"{slug}/dead-ends/index.html", view_dead(slug, raw, entries, rtl))
        write(f"{slug}/overlap/index.html", view_overlap(slug, ov_data, rtl))
        write(f"{slug}/stale-claims/index.html", view_stale(slug, rtl))
        urls += [f"/{slug}/", f"/{slug}/models/", f"/{slug}/daily/",
                 f"/{slug}/dead-ends/", f"/{slug}/overlap/", f"/{slug}/stale-claims/"]
        for e in entries:
            write(f"{slug}/models/{e['id']}/index.html", view_entry(slug, e, rtl))
            urls.append(f"/{slug}/models/{e['id']}/")
        for i, day in enumerate(days):
            prev_d = days[i - 1]["date"] if i > 0 else None
            next_d = days[i + 1]["date"] if i < len(days) - 1 else None
            write(f"{slug}/daily/{day['date']}/index.html", view_daily_day(slug, day, prev_d, next_d, rtl))
            urls.append(f"/{slug}/daily/{day['date']}/")

    write("methodology/index.html", view_method())
    urls.append("/methodology/")
    write("licensing/index.html", view_licensing())
    urls.append("/licensing/")

    # 根重定向
    write("index.html", f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Free LLM Radar</title><link rel="canonical" href="{BASE}/en/">
<meta http-equiv="refresh" content="0;url=/en/">
<link rel="alternate" hreflang="x-default" href="{BASE}/en/">
</head><body style="font-family:system-ui;max-width:40rem;margin:5rem auto;padding:0 1.5rem">
<p>Redirecting to <a href="/en/">English</a>.</p></body></html>""")

    # 404
    write("404.html", f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>404 · Free LLM Radar</title><style>{CSS}</style></head><body><div class="wrap" style="padding-top:80px">
<h1>404</h1><p>That page does not exist. Start from <a href="/en/">the front page</a>.</p>
</div></body></html>""")

    # sitemap
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u in urls:
        sm.append(f"<url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm))

    write("robots.txt", f"""User-agent: *
Allow: /
Disallow: /404.html

Sitemap: {BASE}/sitemap.xml
""")

    # llms.txt
    llms = [f"# {t('en','site_name')}", "",
            f"> {t('en','site_desc')}", "",
            "## What this is",
            "A daily-verified tracker of free LLM API tiers, keyless gateways and signup credits.",
            f"Entries: {len(entries)} ({sum(1 for e in entries if e['status_key']=='st_active')} live). Days archived: {len(days)} ({days[0]['date']} to {days[-1]['date']}).",
            "", "## Key pages", ""]
    for slug, name, hl, _ in LANGS:
        llms.append(f"- [{name}]({BASE}/{slug}/): front page in {name}")
    llms += ["", f"- [All entries]({BASE}/en/models/): every tracked entry with days live",
             f"- [Daily archive]({BASE}/en/daily/): one page per verified day",
             f"- [Dead ends]({BASE}/en/dead-ends/): what we tried and what failed",
             f"- [Method]({BASE}/methodology/): how each figure is verified", "",
             "## Notes", "",
             "- Quota figures are published values, not measured throughput.",
             "- Code is MIT; recent snapshots are CC BY 4.0; full history and API are licensed.",
             "- We do not distribute API keys."]
    write("llms.txt", "\n".join(llms))

    # llms-full.txt
    full = ["# Free LLM Radar · full listing", "", f"Generated {TODAY}", ""]
    for e in entries:
        full += [f"## {e['short']}",
                 f"- id: {e['id']}",
                 f"- type: {e['type']}",
                 f"- status: {e['status']}",
                 f"- free mode: {e['free_mode']}",
                 f"- key required: {e['key_required']}",
                 f"- first found: {e['first_found']}",
                 f"- last verified: {e.get('last_verified')}",
                 f"- days live: {e['live_days']}",
                 f"- url: {e.get('url')}",
                 f"- shape: {e['name']}", ""]
    write("llms-full.txt", "\n".join(full))

    n_files = sum(len(fs) for _, _, fs in os.walk(DIST))
    print(f"生成完成：{n_files} 个文件，{len(urls)} 个 URL")
    print(f"  语种 {len(LANGS)} · 条目 {len(entries)} · 日报天 {len(days)}")
    print(f"  站点页 {len(urls)}（含根重定向 1）")


if __name__ == "__main__":
    build()
