# 99_Meta

## Overview

The knowledge base's back office. It holds the corpus tooling and the files that tooling reads and writes: the KB index, channel overview, video inventory, theme map, corpus stats, classification JSON, the corpus-quality floor, the redaction list and the prose-slop ceiling. Most of these notes are generated. Edit the script, not the note.

`transcripts/` is gitignored and large. `batches/` and `audits/` hold generated reports. None of them carry code.

Two config files are ratchets rather than settings, and both are read by a gate that exits 1 when the file and the corpus disagree: `corpus-quality.json` holds the enriched-note floor, `prose-slop.json` holds the weak-or-fail paragraph ceiling and the sha256 of the detector that measured it.

## Subdirectories & Boundaries

- [scripts](./scripts/README.md): ingest pipeline (`ingest_ai_engineer_videos.py`, `update_ai_engineer_channel.py`, `retry_ingest.py`), corpus gates (`corpus_health.py`, `check_note_frontmatter.py`, `check_prose_slop.py`), book classifiers and website exports. Its `anchor/` folder ties quotes to transcripts and checks ledgers and prose.
- `vendor/de_slop`: [./vendor/de_slop/PROVENANCE.md](./vendor/de_slop/PROVENANCE.md) — one verbatim third-party file, `flag_slop.py`, the surface-tell detector `check_prose_slop.py` imports. Copied rather than installed because the alternative is a network call inside an offline gate. No contract file: it is upstream's code, and editing it here is reverted by the next refresh.
