# Contributing

## What makes a submission acceptable

A pull request that adds or changes an entry must carry **all three**:

1. **Two independent sources.** The provider's own page counts as one. A second
   source must be independent of it — another site, a repository, a status page.
   If only one exists, the entry is accepted but labelled single-source.
2. **A reproducible command.** The exact `curl` (or equivalent) you ran, with the
   response you got. "It works" is not evidence.
3. **The date you read it.** Not the date you wrote the PR.

## What gets rejected

- Figures with no source, or a source that merely repeats another aggregator.
- "Free" claims where the free tier requires a card and the card requirement is
  not stated.
- Entries for services whose ToS forbids the use being described.
- Changes that rename existing fields. Add fields instead; the 24-field schema is
  a contract.

## Field conventions

- `status` is a state, not a verdict. A site returning a gateway error page is
  `flapping`, not `retired` — probe again before you decide.
- A 503 with a body under 200 bytes is usually the site's own gateway. Read the
  body before blaming your network.
- `free_mode` distinguishes *permanently free* from *free with rate limits* from
  *one-time credit* from *time-limited*. Do not collapse them.

## Running the gates

```bash
python3 build/parse_reports.py && python3 build/build_site.py && python3 build/gates.py
```

A PR that fails `gates.py` will not be merged.
