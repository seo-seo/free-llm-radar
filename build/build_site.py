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

CSS = """
:root{--bg:#0b1017;--bg2:#121a24;--bg3:#18232f;--fg:#e8eef6;--fg2:#a6b6c8;--fg3:#8595a8;
--line:#22303f;--line2:#31445a;--ac:#f7c052;--ac2:#ffd88a;--ok:#6ee7a8;--no:#ff8a7a;--wa:#ffc46b;--ln:#7cc4ff}
@media (prefers-color-scheme:light){:root{--bg:#ffffff;--bg2:#f5f8fb;--bg3:#e9eff5;--fg:#101820;--fg2:#41505e;--fg3:#586675;
--line:#dbe3ea;--line2:#c4d0dc;--ac:#7a4a00;--ac2:#5c3800;--ok:#0b6b41;--no:#a3241a;--wa:#7a4a00;--ln:#0b4f82}}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);color:var(--fg);font:16px/1.7 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--ln);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1080px;margin:0 auto;padding:0 22px 90px}
header.top{border-bottom:1px solid var(--line);padding:20px 0 16px;margin-bottom:34px}
.bar{display:flex;flex-wrap:wrap;gap:16px;align-items:baseline;justify-content:space-between}
.brand{font-size:19px;font-weight:800;color:var(--fg);letter-spacing:-.01em}
.brand span{color:var(--ac)}
nav.main{display:flex;flex-wrap:wrap;gap:14px;font-size:14px}
nav.main a{color:var(--fg2)}nav.main a:hover{color:var(--fg)}
h1{font-size:clamp(26px,4vw,38px);line-height:1.24;font-weight:800;letter-spacing:-.015em;margin-bottom:14px}
h1 em{font-style:normal;color:var(--ac)}
.lede{color:var(--fg2);font-size:17px;max-width:760px;margin-bottom:26px}
h2{font-size:22px;font-weight:800;margin:44px 0 14px;letter-spacing:-.01em}
h3{font-size:17px;font-weight:700;margin:26px 0 10px}
p{color:var(--fg2);margin-bottom:14px}
strong,b{color:var(--fg);font-weight:700}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(178px,1fr));gap:14px;margin:24px 0}
.card{background:var(--bg2);border:1px solid var(--line);border-radius:10px;padding:18px 20px}
.card .k{font-size:11.5px;letter-spacing:.11em;text-transform:uppercase;color:var(--fg3);font-weight:700;margin-bottom:7px}
.card .v{font-size:27px;font-weight:800;line-height:1.15;color:var(--fg)}
.card .v small{font-size:13px;font-weight:600;color:var(--fg2);margin-left:4px}
.card .n{font-size:12.5px;color:var(--fg3);margin-top:6px}
table{width:100%;border-collapse:collapse;margin:18px 0;font-size:14px}
th,td{text-align:left;padding:10px 11px;border-bottom:1px solid var(--line);vertical-align:top}
th{background:var(--bg3);font-size:12px;letter-spacing:.04em;text-transform:uppercase;font-weight:700;color:var(--fg);white-space:nowrap}
td{color:var(--fg2)}td b{color:var(--fg)}
tbody tr:hover{background:var(--bg2)}
.scroll{overflow-x:auto}
.tag{display:inline-block;font-size:11.5px;font-weight:700;padding:2px 8px;border-radius:5px;margin:2px 5px 2px 0;border:1px solid}
.t-ok{color:var(--ok);border-color:var(--ok)}
.t-no{color:var(--no);border-color:var(--no)}
.t-mid{color:var(--fg);opacity:.62;border-color:currentColor}
details{margin:6px 0;border-left:3px solid var(--ac);padding:4px 0 4px 12px}
details summary{cursor:pointer;font-size:14.5px;line-height:1.5}
details[open] summary{margin-bottom:4px}
details p{font-size:13.5px;line-height:1.6}
.t-wa{color:var(--wa);border-color:var(--wa)}
.t-nu{color:var(--fg3);border-color:var(--line2)}
ul,ol{margin:0 0 18px 0;padding-left:22px}
li{color:var(--fg2);margin-bottom:9px}
.item{border:1px solid var(--line);border-radius:10px;padding:16px 18px;margin:12px 0;background:var(--bg2)}
.item h3{margin:0 0 6px;font-size:16.5px}
.item .meta{font-size:13px;color:var(--fg3)}
.note{background:var(--bg2);border-left:3px solid var(--ac);border-radius:0 8px 8px 0;padding:14px 18px;margin:18px 0;font-size:14.5px;color:var(--fg2)}
.note.warn{border-left-color:var(--no)}
.note.ok{border-left-color:var(--ok)}
code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.88em;background:var(--bg3);border:1px solid var(--line);border-radius:4px;padding:1px 5px;color:var(--ac2)}
pre{background:var(--bg2);border:1px solid var(--line);border-radius:8px;padding:14px 16px;overflow-x:auto;font-size:12.5px;margin:14px 0}
pre code{background:none;border:none;padding:0;color:var(--fg2)}
.langs{display:flex;flex-wrap:wrap;gap:7px;margin:12px 0 0}
.langs a{font-size:12.5px;color:var(--fg2);border:1px solid var(--line);border-radius:5px;padding:3px 9px}
.langs a:hover{border-color:var(--ac);color:var(--fg);text-decoration:none}
footer{border-top:1px solid var(--line);margin-top:56px;padding-top:24px;font-size:13px;color:var(--fg3)}
footer p{font-size:13px;color:var(--fg3)}
.pager{display:flex;justify-content:space-between;gap:16px;margin:30px 0 0;font-size:14px}
.rtl{direction:rtl;text-align:right}
.rtl .langs{direction:rtl}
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
        cls = ' style="border-color:var(--ac);color:var(--fg)"' if slug == cur else ""
        items.append(f'<a href="/{slug}{path_after_lang}" hreflang="{hl}"{cls}>{esc(name)}</a>')
    return f'<div class="langs">{"".join(items)}</div>'


def page(lang, path_after_lang, title, desc, body, jsonld=None, rtl=False):
    d = t(lang, "site_name")
    # description 兜底：过短时补站点描述，保证各语种都够长
    desc = (desc or "").strip()
    if len(desc) < 70:
        desc = f"{desc} — {t(lang,'site_desc')}" if desc else t(lang, "site_desc")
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
    <div class="brand"><a href="/{lang}/" style="color:inherit">{esc(d)}</a> <span>·</span> {esc(t(lang,'site_tagline'))}</div>
  </div>
  <nav class="main" style="margin-top:12px">
    <a href="/{lang}/">{esc(t(lang,'nav_home'))}</a>
    <a href="/{lang}/models/">{esc(t(lang,'nav_models'))}</a>
    <a href="/{lang}/daily/">{esc(t(lang,'nav_daily'))}</a>
    <a href="/{lang}/overlap/">{esc(t(lang,'nav_overlap'))}</a>
    <a href="/{lang}/dead-ends/">{esc(t(lang,'nav_dead'))}</a>
    <a href="/methodology/">{esc(t(lang,'nav_method'))}</a>
  </nav>
</header>
{body}
<footer>
  <p><b>{esc(t(lang,'license_note'))}</b></p>
  <p style="margin-top:8px">{esc(t(lang,'disclaimer'))}</p>
  <p style="margin-top:8px">{esc(t(lang,'updated'))} {TODAY} · {esc(t(lang,'translated_note'))}</p>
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

def load():
    with open(DATA, encoding="utf-8") as f:
        raw = json.load(f)
    with open(DAILY, encoding="utf-8") as f:
        daily = json.load(f)
    entries = []
    for e in raw["entries"]:
        e = dict(e)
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


def yn(lang, b):
    return {"yes": t(lang, "yes"), "no": t(lang, "no")}.get(b, t(lang, "unknown"))


# ---------- 视图 ----------

def view_home(lang, raw, daily, entries, rtl):
    live = [e for e in entries if e["status_key"] == "st_active"]
    days = daily["days"]
    latest = days[-1]
    n_days = len(days)

    rows = []
    for e in live[:12]:
        rows.append(f"""<tr>
<td><a href="/{lang}/models/{e['id']}/"><b>{esc(e['short'])}</b></a></td>
<td>{esc(t(lang,e['type_key']))}</td>
<td>{esc(t(lang,e['mode_key']))}</td>
<td>{e['live_days'] if e['live_days'] is not None else '—'}</td>
<td>{esc(e.get('last_verified') or '—')}</td></tr>""")

    # 时间线：条目数曲线（纯 CSS 柱状）
    maxv = max((d["entry_count"] or 0) for d in days) or 1
    bars = []
    for d in days[-30:]:
        v = d["entry_count"] or 0
        hgt = int(round(v / maxv * 100))
        bars.append(f'<div title="{d["date"]}: {v}" style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;height:100px">'
                    f'<div style="height:{hgt}%;min-height:2px;background:var(--ac);border-radius:2px 2px 0 0"></div></div>')
    chart = ('<div style="display:flex;gap:2px;align-items:flex-end;height:110px;margin:18px 0 6px">'
             + "".join(bars) + "</div>"
             + f'<p style="font-size:12.5px;color:var(--fg3);margin:0 0 4px">{esc(days[-30]["date"])} → {esc(days[-1]["date"])} · {esc(t(lang,"lbl_total"))}: {maxv}</p>')

    body = f"""
<h1>{esc(t(lang,'h_home'))}</h1>
<p class="lede">{esc(t(lang,'site_desc'))}</p>

<div class="cards">
  <div class="card"><div class="k">{esc(t(lang,'lbl_total'))}</div><div class="v">{len(entries)}</div><div class="n">{len(live)} {esc(t(lang,'lbl_instock'))}</div></div>
  <div class="card"><div class="k">{esc(t(lang,'lbl_days'))}</div><div class="v">{n_days}</div><div class="n">{esc(days[0]['date'])} → {esc(latest['date'])}</div></div>
  <div class="card"><div class="k">{esc(t(lang,'lbl_last_verified'))}</div><div class="v">{esc(latest['date'])}</div><div class="n">{esc(t(lang,'daily_entries'))}: {latest['entry_count']}</div></div>
</div>

<h2>{esc(t(lang,'h_models'))}</h2>
<p style="font-size:13px;color:var(--fg3)">{esc(t(lang,'since_note'))}</p>
<div class="scroll"><table>
<thead><tr><th>{esc(t(lang,'lbl_provider'))}</th><th>{esc(t(lang,'lbl_type'))}</th><th>{esc(t(lang,'lbl_quota'))}</th><th>{esc(t(lang,'lbl_in_stock_days'))}</th><th>{esc(t(lang,'lbl_last_verified'))}</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div>
<p><a href="/{lang}/models/">{esc(t(lang,'nav_models'))} →</a></p>

<h2>{esc(t(lang,'h_daily'))}</h2>
{chart}
<p><a href="/{lang}/daily/">{esc(t(lang,'nav_daily'))} →</a> · <a href="/{lang}/daily/{latest['date']}/">{esc(latest['date'])}</a></p>

<h2>{esc(t(lang,'h_dead'))}</h2>
<p>{esc(t(lang,'dead_intro'))}</p>
<p><a href="/{lang}/dead-ends/">{esc(t(lang,'nav_dead'))} →</a></p>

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
    return page(lang, "/", f"{t(lang,'site_name')} — {t(lang,'site_tagline')}", t(lang, "site_desc"), body, ld, rtl)


def view_models(lang, entries, rtl):
    L = ' dir="ltr" style="text-align:left"' if rtl else ""
    VCLS = {"L1": "t-ok", "L2": "t-mid", "L3": "t-mid", "L4": "t-no"}
    rows = []
    for e in entries:
        cls = "t-ok" if e["status_key"] == "st_active" else "t-no"
        v = e.get("verifiability") or "—"
        rows.append(f"""<tr>
<td><a href="/{lang}/models/{e['id']}/"><b>{esc(e['short'])}</b></a></td>
<td>{esc(t(lang,e['type_key']))}</td>
<td>{esc(t(lang,e['mode_key']))}</td>
<td><span class="tag {cls}">{esc(t(lang,e['status_key']))}</span></td>
<td{L}><span class="tag {VCLS.get(v,'t-mid')}">{esc(v)}</span></td>
<td>{esc(t(lang,e['key_b']))}</td>
<td>{e['live_days'] if e['live_days'] is not None else '—'}</td>
<td{L}>{esc(e.get('last_verified') or '—')}</td></tr>""")

    groups = {k: [e for e in entries if (e.get("verifiability") or "") == k]
              for k in ("L1", "L2", "L3", "L4")}
    fold = ""
    for k in ("L1", "L2", "L3", "L4"):
        g = groups[k]
        names = "、 ".join(
            f'<a href="/{lang}/models/{e["id"]}/">{esc(e["short"])}</a>' for e in g[:12])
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
<div class="scroll"><table>
<thead><tr>
<th>{esc(t(lang,'lbl_provider'))}</th><th>{esc(t(lang,'lbl_type'))}</th><th>{esc(t(lang,'lbl_quota'))}</th>
<th>{esc(t(lang,'lbl_status'))}</th><th>{esc(t(lang,'lbl_verifiability'))}</th>
<th>{esc(t(lang,'lbl_key'))}</th><th>{esc(t(lang,'lbl_in_stock_days'))}</th><th>{esc(t(lang,'lbl_last_verified'))}</th>
</tr></thead><tbody>{''.join(rows)}</tbody></table></div>
{lang_switch(lang, "/models/")}
"""
    return page(lang, "/models/", f"{t(lang,'h_models')} — {t(lang,'site_name')}", t(lang, "site_desc"), body, None, rtl)


def view_entry(lang, e, rtl):
    lim = e.get("limits") or {}
    srcs = e.get("sources") or []
    src_html = "".join(
        f'<li><a href="{esc(s if isinstance(s,str) else s.get("url",""))}" rel="nofollow noopener">{esc(s if isinstance(s,str) else (s.get("title") or s.get("url","")))}</a></li>'
        for s in srcs) or f"<li>{esc(t(lang,'unknown'))}</li>"

    def row(label, val):
        return f'<tr><th style="width:34%">{esc(label)}</th><td>{val}</td></tr>'

    notes = esc((lim.get("notes") or "").strip()[:1200])
    rows = "".join([
        row(t(lang, "lbl_type"), esc(t(lang, e["type_key"]))),
        row(t(lang, "lbl_status"), f'<span class="tag {"t-ok" if e["status_key"]=="st_active" else "t-no"}">{esc(t(lang,e["status_key"]))}</span>'),
        row(t(lang, "lbl_quota"), esc(t(lang, e["mode_key"]))),
        row(t(lang, "lbl_rpm"), esc(lim.get("RPM") or t(lang, "unknown"))),
        row(t(lang, "lbl_rpd"), esc(lim.get("RPD") or t(lang, "unknown"))),
        row(t(lang, "lbl_tpm"), esc(lim.get("TPM") or t(lang, "unknown"))),
        row(t(lang, "lbl_concurrent"), esc(lim.get("concurrent") or t(lang, "unknown"))),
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
<div class="scroll"><table><tbody>{rows}</tbody></table></div>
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
    return page(lang, f"/models/{e['id']}/", f"{e['short']} — {t(lang,'site_name')}", e["name"][:180], body, ld, rtl)


def view_daily_index(lang, daily, rtl):
    days = list(reversed(daily["days"]))
    items = []
    for d in days:
        top = d["sections"][0]["picks"][0]["name"] if d["sections"] and d["sections"][0]["picks"] else ""
        items.append(f"""<div class="item"><h3><a href="/{lang}/daily/{d['date']}/">{esc(d['date'])}</a></h3>
<div class="meta">{esc(t(lang,'daily_entries'))}: <b>{d['entry_count'] or '—'}</b>{(' · ' + esc(top)) if top else ''}</div></div>""")
    body = f"""
<h1>{esc(t(lang,'h_daily'))}</h1>
<p class="lede">{esc(t(lang,'daily_index_title'))} — {len(days)}</p>
{''.join(items)}
{lang_switch(lang, "/daily/")}
"""
    return page(lang, "/daily/", f"{t(lang,'h_daily')} — {t(lang,'site_name')}", t(lang, "daily_index_title"), body, None, rtl)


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
    pager.append(f'<div>{("'" + f'<a href="/{lang}/daily/{next_d}/">{next_d}</a> →') if next_d else ""}</div>')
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
          "headline": f"{day['date']} — {t(lang,'h_daily')}", "datePublished": day["date"],
          "dateModified": day["date"], "inLanguage": dict((s,h) for s,_,h,_ in LANGS)[lang]}
    return page(lang, f"/daily/{day['date']}/", f"{day['date']} — {t(lang,'h_daily')} · {t(lang,'site_name')}",
                f"{t(lang,'daily_entries')}: {day['entry_count']}", body, ld, rtl)


CAUSE_ORDER = ["monetized", "shutdown", "capacity", "model_retired", "barrier"]
KIND_TAG = {
    "cause_misdiagnosis": "dk_cause_misdiagnosis",
    "domain_typo": "dk_domain_typo",
    "same_name_trap": "dk_same_name_trap",
    "source_quality": "dk_source_quality",
}


def _corr_card(lang, c, accent, rtl=False):
    """一条更正记录：当时写了什么 / 其实是什么 / 为什么错 / 新增规则 / 证据"""
    d = ' dir="ltr" style="text-align:left"' if rtl else ""

    def row(label, val):
        return f'<tr><th style="width:20%">{esc(label)}</th><td{d}>{esc(val)}</td></tr>'

    rows = (row(t(lang, "corr_wrong"), c.get("wrong", ""))
            + row(t(lang, "corr_right"), c.get("right", ""))
            + row(t(lang, "corr_cause"), c.get("cause", ""))
            + row(t(lang, "corr_rule"), c.get("rule", "")))
    if c.get("evidence"):
        rows += row(t(lang, "corr_evidence"), c["evidence"])
    tag = KIND_TAG.get(c.get("kind"), "")
    badge = f'<span class="tag t-wa">{esc(t(lang, tag))}</span>' if tag else ""
    tid, _, tname = c.get("target", "").partition(" / ")
    if not tname:
        tid, tname = "", tid
    return (f'<div class="item" style="border-left:3px solid var({accent})">'
            f'<h3>{esc(tname or tid)} {badge}</h3>'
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
            f'<tr><td><a href="/{lang}/models/{e["id"]}/"><b>{esc(e["short"])}</b></a></td><td>{esc(t(lang,e["type_key"]))}</td>'
            f'<td{dnote}>{esc(e.get("death_note") or "")}</td>'
            f'<td style="white-space:nowrap;font-size:13px">{esc(e.get("last_verified") or "—")}</td></tr>'
            for e in rows)
        groups.append(
            f'<h3>{esc(t(lang,"dc_"+cause))} <span class="tag t-no">{len(rows)}</span></h3>'
            f'<div class="scroll"><table><thead><tr>'
            f'<th>{esc(t(lang,"lbl_provider"))}</th><th>{esc(t(lang,"lbl_type"))}</th>'
            f'<th>{esc(t(lang,"lbl_death"))}</th><th>{esc(t(lang,"lbl_last_verified"))}</th>'
            f'</tr></thead><tbody>{trs}</tbody></table></div>')

    corrs = raw.get("correction_log") or []
    flips = [c for c in corrs if c.get("kind") == "verdict_flip"]
    others = [c for c in corrs if c.get("kind") != "verdict_flip"]

    buried = "".join(_corr_card(lang, c, "--ok", rtl) for c in flips)
    causes = "".join(_corr_card(lang, c, "--wa", rtl) for c in others)

    stats = f"""
<div class="cards">
  <div class="card"><div class="k">{esc(t(lang,'dead_stat_gone'))}</div><div class="v">{len(dead)}</div><div class="n">{len(groups)} {esc(t(lang,'dead_stat_causes'))}</div></div>
  <div class="card"><div class="k">{esc(t(lang,'dead_stat_revived'))}</div><div class="v">{len(flips)}</div><div class="n">{esc(t(lang,'dead_buried_note'))}</div></div>
  <div class="card"><div class="k">{esc(t(lang,'dead_stat_causes'))}</div><div class="v">{len(groups)}</div><div class="n">{esc(t(lang,'dc_' + max(by_cause, key=lambda k: len(by_cause[k]))))} × {max(len(v) for v in by_cause.values())}</div></div>
</div>"""

    rules = "".join(f"<li>{esc(t(lang,'dead_rule_%d' % (i+1)))}</li>" for i in range(3))

    body = f"""
<h1>{esc(t(lang,'dead_title'))}</h1>
<p class="lede">{esc(t(lang,'dead_intro'))}</p>
<p style="font-size:13px;color:var(--fg3)">{esc(t(lang,'english_only'))}</p>
{stats}

<h2>{esc(t(lang,'dead_h_confirmed'))}</h2>
<p>{esc(t(lang,'dead_d_confirmed'))}</p>
{''.join(groups)}

<h2>{esc(t(lang,'dead_h_buried'))}</h2>
<p>{esc(t(lang,'dead_d_buried'))}</p>
{buried or f"<p>{esc(t(lang,'unknown'))}</p>"}

<h2>{esc(t(lang,'dead_h_cause'))}</h2>
<p>{esc(t(lang,'dead_d_cause'))}</p>
{causes or f"<p>{esc(t(lang,'unknown'))}</p>"}

<h2>{esc(t(lang,'dead_h_rules'))}</h2>
<p>{esc(t(lang,'dead_d_rules'))}</p>
<ol>{rules}</ol>

{lang_switch(lang, "/dead-ends/")}
"""
    ld = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": t(lang, "dead_title"),
        "description": t(lang, "dead_d_confirmed"),
        "numberOfItems": len(dead) + len(flips) + len(others),
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": c.get("target", "")}
            for i, c in enumerate(corrs)
        ],
    }
    return page(lang, "/dead-ends/", f"{t(lang,'dead_title')} — {t(lang,'site_name')}",
                t(lang, "dead_intro"), body, ld, rtl)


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
    pool = f"""<div class="scroll"><table>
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
    pair_tbl = f"""<div class="scroll"><table>
<thead><tr><th>A</th><th>B</th><th>{esc(t(lang,'lbl_inter'))}</th>
<th>{esc(t(lang,'lbl_union'))}</th><th><span dir="ltr">Jaccard</span></th>
<th>{esc(t(lang,'lbl_cover'))}</th></tr></thead>
<tbody>{pair_rows}</tbody></table></div>"""

    top = pairs[0] if pairs else None
    caveat = f"""<div class="note warn">
<p><span dir="ltr"><b>{esc(t(lang,'lbl_colon'))} → {esc(t(lang,'lbl_jaccard'))} = {top['colon_jaccard']:.3f}</b> · {top['colon_inter']} / {top['colon_a']}</span></p>
<p style="margin:0">{esc(t(lang,'ov_d_caveat'))}</p></div>""" if top else ""

    body = f"""
<h1>{esc(t(lang,'h_overlap'))}</h1>
<p class="lede">{esc(t(lang,'ov_intro'))}</p>
{stats}

<h2>{esc(t(lang,'ov_h_pool'))}</h2>
<p>{esc(t(lang,'ov_d_pool'))}</p>
{pool}

<h2>{esc(t(lang,'ov_h_pairs'))}</h2>
<p>{esc(t(lang,'ov_d_pairs'))}</p>
{pair_tbl}

<h2>{esc(t(lang,'ov_h_caveat'))}</h2>
{caveat}

<h2>{esc(t(lang,'ov_h_verdict'))}</h2>
<p>{esc(t(lang,'ov_d_verdict'))}</p>

{lang_switch(lang, "/overlap/")}
"""
    ld = {"@context": "https://schema.org", "@type": "Dataset",
          "name": t(lang, "h_overlap"), "description": t(lang, "ov_intro"),
          "url": f"{BASE}/{lang}/overlap/", "dateModified": ov.get("generated", TODAY),
          "isAccessibleForFree": True,
          "variableMeasured": ["free model id intersection", "Jaccard overlap"]}
    return page(lang, "/overlap/", f"{t(lang,'h_overlap')} — {t(lang,'site_name')}",
                t(lang, "ov_intro"), body, ld, rtl)


def view_method():
    body = """
<h1>How we verify</h1>
<p class="lede">Every figure on this site carries the day it was read and the method used to read it. Nothing here is copied from another aggregator without a second source.</p>

<h2>1. Probe first, trust later</h2>
<p>Each entry is reached with a direct request (proxy variables cleared), follow-redirects on, recording status code, bytes downloaded, elapsed time and remote IP. A first 5xx or 4xx is always re-probed before it is recorded — a single failure is not evidence.</p>

<h2>2. Read the body, not the status</h2>
<p>A 503 with a 91-byte body and a 503 with a 120 KB body are different events. We fetch and read the body: a gateway error page (<code>upstream connect error</code>) means the site's own backend is down, not that our exit IP was blocked. The two were confused once; this section exists because of it.</p>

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
<title>Method — Free LLM Radar</title>
<meta name="description" content="How free.viviai.com verifies free LLM API quotas: probe first, read the body, two sources, count the days.">
<link rel="canonical" href="{BASE}/methodology/">
{hreflang_block("/methodology/")}
<style>{CSS}</style></head>
<body><div class="wrap"><header class="top"><div class="bar"><div class="brand"><a href="/en/" style="color:inherit">Free LLM Radar</a> <span>·</span> which quotas are still live</div></div></header>
{body}
<footer><p><b>Code MIT · Recent snapshots CC BY 4.0 · Full history and API by licence.</b></p>
<p style="margin-top:8px">Updated {TODAY}</p></footer></div></body></html>
"""


def view_licensing():
    body = """
<h1>Licensing</h1>
<p class="lede">A snapshot of free quotas is worth almost nothing a week later. What has value here is the record of change — which is licensed, not given away.</p>

<table><thead><tr><th>Tier</th><th>What you get</th><th>Terms</th></tr></thead><tbody>
<tr><td><b>Code</b></td><td>Generator, parsers, deploy gates</td><td>MIT. Use it, fork it, ship it.</td></tr>
<tr><td><b>Recent snapshot</b></td><td>The dataset as verified within the last 7 days</td><td>CC BY 4.0 — commercial use fine, attribution required.</td></tr>
<tr><td><b>Full history &amp; API</b></td><td>The complete time series: every status change, revival, retirement, plus machine access</td><td>By written licence.</td></tr>
</tbody></table>

<h2>What the licensed tier actually contains</h2>
<ul>
<li><b>Continuous time series</b> — daily state for every tracked entry, 2026-11-01 onward, no gaps.</li>
<li><b>Transition records</b> — the date each entry moved between live / rate-limited / card-required / gateway-error / retired, with the probe evidence behind the change.</li>
<li><b>Days-live distribution</b> — how long a free tier tends to survive, per provider type. This is the number that predicts whether a quota you find today will still exist next month.</li>
<li><b>Dead-end dataset</b> — what was tried and failed, with the failure class (quota exhausted / endpoint closed / moved to paid / card now required / WAF blocked). Negative results are the expensive half.</li>
<li><b>Structured export or API</b> — JSON, 24-field schema, stable field names.</li>
</ul>

<h2>Typical uses</h2>
<p>Routing decisions (is this free tier safe to depend on for a month?), cost baselines, procurement comparison, and research on how free-tier offerings decay over time.</p>

<h2>What is not for sale</h2>
<ul>
<li>API keys. This project distributes none and proxies no traffic.</li>
<li>Anything that would let a buyer present our verification as their own without attribution.</li>
</ul>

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
<title>Licensing — Free LLM Radar</title>
<meta name="description" content="Layered licence for free.viviai.com: code MIT, recent snapshots CC BY 4.0, full history and API by written licence.">
<link rel="canonical" href="{BASE}/licensing/">
{hreflang_block("/licensing/")}
<style>{CSS}</style></head>
<body><div class="wrap"><header class="top"><div class="bar"><div class="brand"><a href="/en/" style="color:inherit">Free LLM Radar</a> <span>·</span> licensing</div></div></header>
{body}
<footer><p><b>Code MIT · Recent snapshots CC BY 4.0 · Full history and API by licence.</b></p>
<p style="margin-top:8px">Updated {TODAY}</p></footer></div></body></html>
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
        urls += [f"/{slug}/", f"/{slug}/models/", f"/{slug}/daily/",
                 f"/{slug}/dead-ends/", f"/{slug}/overlap/"]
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
<title>404 — Free LLM Radar</title><style>{CSS}</style></head><body><div class="wrap" style="padding-top:80px">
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
    full = ["# Free LLM Radar — full listing", "", f"Generated {TODAY}", ""]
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
