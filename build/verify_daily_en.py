#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""日报英文锚稿的自证门禁。

用法：python3 build/verify_daily_en.py src/daily_en_part1.json 0 18
  第 2 个参数是 part 文件路径，第 3/4 个是该 part 覆盖的 days 索引区间（左闭右开）。

校验项：
  1. 日期集合与区间完全一致（不多不少）
  2. 结构逐层相同：非文本字段值必须与原文一致，数组长度一致
  3. 所有可显示文本必须无中文字符、无全角标点、无 · 、无 — / –
  4. 原文文本里出现的 2 位以上数字（含小数、千分位）必须原样出现在同一位置的译文中
退出码 0 = 全绿。
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CJK = re.compile(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]")
BAD_PUNCT = re.compile(r"[·—–]")
NUM = re.compile(r"\d+(?:[.,]\d+)*")

# 这些键是结构/标识，不翻译，值必须与原文完全一致
STRUCT_KEYS = {"date", "no", "cls", "entry_count", "picks_total", "bytes"}


def walk_cmp(src, out, path, problems):
    if type(src) is not type(out):
        problems.append(f"{path}: 类型不同 {type(src).__name__} vs {type(out).__name__}")
        return
    if isinstance(src, dict):
        if set(src) != set(out):
            problems.append(f"{path}: 键不同 缺={sorted(set(src) - set(out))} 多={sorted(set(out) - set(src))}")
            return
        for k in src:
            walk_cmp(src[k], out[k], f"{path}.{k}", problems)
    elif isinstance(src, list):
        if len(src) != len(out):
            problems.append(f"{path}: 长度不同 {len(src)} vs {len(out)}")
            return
        for i, (a, b) in enumerate(zip(src, out)):
            walk_cmp(a, b, f"{path}[{i}]", problems)
    elif isinstance(src, str):
        leaf = path.split(".")[-1]
        if leaf in STRUCT_KEYS:
            if src != out:
                problems.append(f"{path}: 结构字段被改写 {src!r} -> {out!r}")
            return
        if not out.strip():
            problems.append(f"{path}: 译文为空")
            return
        if CJK.search(out):
            problems.append(f"{path}: 仍有中文 -> {out[:40]!r}")
        if BAD_PUNCT.search(out):
            problems.append(f"{path}: 含 · 或破折号 -> {out[:40]!r}")
        missing = [
            n for n in NUM.findall(src)
            if len(re.sub(r"[.,]", "", n)) >= 2 and n not in out
        ]
        if missing:
            problems.append(f"{path}: 数字丢失 {missing[:4]}")


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        return 2
    part, start, end = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    data = json.load(open(os.path.join(ROOT, "build", "daily_index.json"), encoding="utf-8"))
    days = data["days"][start:end]
    path = part if os.path.isabs(part) else os.path.join(ROOT, part)
    out = json.load(open(path, encoding="utf-8"))
    want = [d["date"] for d in days]
    print(f"expect {len(want)} days, got {len(out)}")
    print("missing", [d for d in want if d not in out])
    print("extra", [d for d in out if d not in want])
    problems = []
    for d in days:
        if d["date"] in out:
            walk_cmp(d, out[d["date"]], d["date"], problems)
    print(f"problems {len(problems)}")
    for p in problems[:12]:
        print("  -", p)
    ok = not problems and not [d for d in want if d not in out] and not [d for d in out if d not in want]
    print("GATE", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
