#!/usr/bin/env python3
"""把 52 份日报 HTML 解析成结构化时间序列 daily_index.json。

日报结构（52 份高度一致）：
<section>
  <div class="sec-head"><span class="no">01</span><h2>标题</h2><span class="sub">副标题</span></div>
  <div class="picks">
    <div class="pick">
      <div class="top"><h3>名称</h3><span class="tag hot|free|dead|warn">标签</span>…</div>
      <p>正文</p><div class="meta">备注</div>
    </div>
"""
import re, json, glob, os, html, sys
from datetime import date

REPORTS = os.path.join(os.path.dirname(__file__), "..", "..", "_github_repo", "reports")


def clean(s):
    s = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def parse_one(path):
    h = open(path, encoding="utf-8", errors="ignore").read()
    m = re.search(r"免费羊毛日报-(\d{4}-\d{2}-\d{2})", os.path.basename(path))
    d = m.group(1) if m else None

    title = clean(re.search(r"<title[^>]*>(.*?)</title>", h, re.S).group(1)) if re.search(r"<title", h) else ""

    sections = []
    for sm in re.finditer(r"<section[^>]*>(.*?)</section>", h, re.S):
        body = sm.group(1)
        head = re.search(r'<div class="sec-head">(.*?)</div>', body, re.S)
        no = title_s = sub = ""
        if head:
            hb = head.group(1)
            no = (re.search(r'<span class="no">(.*?)</span>', hb, re.S) or [None, ""])[1].strip()
            title_s = clean((re.search(r"<h2>(.*?)</h2>", hb, re.S) or [None, ""])[1])
            sub = clean((re.search(r'<span class="sub">(.*?)</span>', hb, re.S) or [None, ""])[1])

        picks = []
        for pm in re.finditer(r'<div class="pick">(.*?)(?=<div class="pick">|</div>\s*</section>|\Z)', body, re.S):
            pb = pm.group(1)
            top = re.search(r'<div class="top">(.*?)</div>', pb, re.S)
            name = clean((re.search(r"<h3>(.*?)</h3>", top.group(1), re.S) or [None, ""])[1]) if top else ""
            tags = []
            if top:
                for tm in re.finditer(r'<span class="tag ([a-z]+)">(.*?)</span>', top.group(1), re.S):
                    tags.append({"cls": tm.group(1), "text": clean(tm.group(2))})
            p = re.search(r"<p>(.*?)</p>", pb, re.S)
            meta = re.search(r'<div class="meta">(.*?)</div>', pb, re.S)
            if name:
                picks.append({
                    "name": name,
                    "tags": tags,
                    "body": clean(p.group(1)) if p else "",
                    "meta": clean(meta.group(1)) if meta else "",
                })

        # 非 picks 结构（gw / charts / ideas / alerts）也保留可读内容
        extra = []
        if not picks:
            for am in re.finditer(r'<div class="(?:alert|gw-item|idea)[^"]*">(.*?)</div>', body, re.S):
                t = clean(am.group(1))
                if t:
                    extra.append(t[:240])
            if not extra:
                for hm in re.finditer(r"<h3[^>]*>(.*?)</h3>", body, re.S):
                    t = clean(hm.group(1))
                    if t:
                        extra.append(t)

        # 有些 section 不是 picks 结构（如数据分布图），仍收录标题
        sections.append({"no": no, "title": title_s, "sub": sub, "picks": picks, "extra": extra[:8]})

    # 条目数：优先取第一段 picks 之外出现的「N 条」或统计卡
    entry_count = None
    for pat in (r">\s*(\d{2,3})\s*<[^>]*>\s*条", r"(\d{2,3})\s*条", r"entry_count[^0-9]{0,8}(\d{2,3})"):
        mm = re.search(pat, h)
        if mm:
            entry_count = int(mm.group(1))
            break

    return {
        "date": d,
        "title": title,
        "entry_count": entry_count,
        "sections": sections,
        "picks_total": sum(len(s["picks"]) for s in sections),
        "bytes": len(h.encode()),
    }


def main():
    files = sorted(glob.glob(os.path.join(REPORTS, "*.html")))
    out = []
    for f in files:
        try:
            out.append(parse_one(f))
        except Exception as e:
            print("FAIL", f, e, file=sys.stderr)
    payload = {
        "generated": date.today().isoformat(),
        "count": len(out),
        "days": out,
    }
    dst = os.path.join(os.path.dirname(__file__), "..", "build", "daily_index.json")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)
    print(f"解析 {len(out)} 天 → {dst}")
    # 质量抽查
    ok = sum(1 for d in out if d["picks_total"] > 0)
    print(f"有卡片的天数: {ok}/{len(out)}")
    print(f"总卡片数: {sum(d['picks_total'] for d in out)}")
    print(f"有 entry_count: {sum(1 for d in out if d['entry_count'])}/{len(out)}")
    for d in out[:2] + out[-2:]:
        print(f"  {d['date']} 条目={d['entry_count']} 卡片={d['picks_total']} section={[s['title'] for s in d['sections']][:5]}")


if __name__ == "__main__":
    main()
