# Free LLM Radar · free.viviai.com

A daily-verified tracker of **free LLM API quotas**: which are still live today, how long they have been live, and what we tried that failed.

Live site: **https://free.viviai.com** — 17 languages, no JavaScript required.

## Why another free-LLM list

Most lists tell you what is free *right now*. That answer decays in days. Two questions actually decide whether you can build on a quota:

1. **How long has it been live?** A quota that survived 40 days is a different product from one seen yesterday.
2. **What died, and how?** Quota exhausted, endpoint closed, moved to paid, card now required, blocked by a WAF — five different deaths, five different decisions.

This project has been recording both since **2026-11-01** without a gap. That archive is the part that cannot be copied in a day.

## What is in here

| | |
|---|---|
| Entries | 100 tracked, each with last-checked date, days live and an evidence grade |
| Daily archive | 55 consecutive days (2026-11-01 → 2026-12-25) |
| Languages | 17 (en, zh-CN, zh-TW, ja, ko, es, fr, de, pt, ru, ar, he, hi, th, vi, id, tl) |
| Pages | 2,722 static URLs |
| Keyless gateways | 32 entries — the category most lists skip, because it needs actual probing |
| Corrections | 7 logged corrections, 5 kinds — every reversal kept, not deleted |

## Repository layout

```
build/parse_reports.py   turn daily HTML reports into a structured time series
build/build_site.py      static site generator (no framework, no JS bundle)
build/gates.py           deploy gates: contrast, hreflang, thin pages, JSON-LD
src/i18n.py              17-language UI dictionary
src/*_i18n.py            per-page dictionaries (dead-ends, redundancy, evidence grades)
data/                    current snapshot + redundancy probe result (see licence note)
```

## Redundancy, not provider count

`https://free.viviai.com/en/overlap/` intersects the free model lists of 16 keyless
gateways. It exists because a count of integrations answers nothing: filtering on a
`:free` suffix makes one gateway look 100% contained in another, while counting every
zero-priced id shows each side owning ids the other lacks. Both numbers are published.

## Reproduce

```bash
python3 build/parse_reports.py
python3 build/build_site.py
python3 build/gates.py        # exits non-zero if any gate fails
```

`gates.py` refuses the build on: WCAG-AA contrast failures in either theme, missing hreflang, thin pages, malformed JSON-LD, unbalanced tags.

## Licence

Full terms: https://free.viviai.com/licensing/

- **Code** — MIT (see `LICENSE`).
- **Recent snapshots** (data current within 7 days) — CC BY 4.0. Use it, cite it.
- **Full history and API** — by licence. The time series is the product; a single snapshot is not.

We do not distribute API keys and we do not proxy anyone's traffic.

## Verification rules

Every figure carries the day it was read. A single 4xx/5xx is always re-probed before it is recorded. A 503 whose body reads `upstream connect error` is a gateway failure, not a blocked client — this project got that wrong once and wrote the correction into the method page.

See https://free.viviai.com/methodology/

## Status

Early. 84 entries is small on purpose: each one was probed, not scraped from another list.
