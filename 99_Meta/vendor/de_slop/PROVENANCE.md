# Vendored: de-slop surface-tell detector

`flag_slop.py` is a verbatim copy. Do not edit it here — edit it upstream and
re-vendor, or the next refresh silently reverts the change.

| | |
|---|---|
| Upstream | https://github.com/isatimur/de-slop |
| File | `scripts/flag_slop.py` |
| Version | 0.7.0 |
| Commit | `05bd7dafe6e5ed232a87de38b42c4cb7738bd6f0` |
| sha256 | `b83e5737cd2340de2f4eafab33a427e250cf5cc0c491e1b2fbb1f12bf8a5b4d2` |

`99_Meta/prose-slop.json` carries the same sha256, and
`check_prose_slop.py` compares the two on every run. A refresh that changes
the detector's rules therefore has to be acknowledged in the config file, in
the same commit, rather than moving every band under a gate nobody re-read.

## Why vendored rather than installed

The detector imports only the standard library, so a copy costs one file and
no resolver. de-slop is not on PyPI, so the alternative is fetching a raw URL
at gate time — a network call and a supply-chain surface inside a check whose
whole job is to be trustworthy offline.

## Refreshing it

```bash
cd /path/to/de-slop && git pull
cp scripts/flag_slop.py <lab>/99_Meta/vendor/de_slop/flag_slop.py
shasum -a 256 <lab>/99_Meta/vendor/de_slop/flag_slop.py   # paste into prose-slop.json
python3 99_Meta/scripts/check_prose_slop.py               # read what moved before committing
```

Expect bands to move. The detector's rule set grows, so a refresh is a prose
review, not a dependency bump.

## State of this copy

Commit `05bd7da` is the head of upstream **PR #23, which is open and not yet
merged**. It is vendored ahead of the merge on purpose: `main` at v0.7.0 reads
a markdown table's empty cells (`—`) as em-dash theatrics and bands ROADMAP.md
`fail` on one 4,927-word pseudo-paragraph. Gating on that version would mean
the gate's first act is to fail on a table. Re-vendor from `main` once #23
lands; the file should not change.
