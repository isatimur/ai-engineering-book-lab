<div align="center">

# From Copilot to Colleague

**A public experiment: can autonomous research loops produce a real, source-anchored book on AI engineering?**

[![Read it online](https://img.shields.io/badge/Read%20it-fromcopilottocolleague.com-1A1A1A?style=for-the-badge)](https://fromcopilottocolleague.com/)
&nbsp;
[![GitHub stars](https://img.shields.io/github/stars/isatimur/ai-engineering-book-lab?style=for-the-badge&color=c2410c&label=Star)](https://github.com/isatimur/ai-engineering-book-lab/stargazers)
&nbsp;
[![License: MIT](https://img.shields.io/badge/License-MIT-555.svg?style=for-the-badge)](LICENSE)
&nbsp;
[![Built with autoresearch](https://img.shields.io/badge/Method-autoresearch-c2410c?style=for-the-badge)](programs/book_autoresearch.md)
&nbsp;
[![Claims verified](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fisatimur%2Fai-engineering-book-lab%2Fmain%2F.ledger%2Fbadge.json)](https://fromcopilottocolleague.com/read/graph)
&nbsp;
[![claims-ledger](https://img.shields.io/badge/CI-claims--ledger-orange)](https://github.com/isatimur/claims-ledger)

<sub>A book on AI engineering where **every claim links to the exact second of the talk it came from** — distilled from **794** practitioner talks, and graded by a **panel of three rival AI models** so no single model gets to flatter the prose.</sub>

</div>

<br>

![The Autoresearch Knowledge Machine](diagrams/02-autoresearch-machine.png)

<br>

> **Models create possibility. Scaffolding creates trust. Organizations decide whether that trust compounds.**
>
> The thesis of the manuscript, in one line. The repo is the system that produced it.

---

## Why this exists

Most "AI-written" books produce slop because they have no source of truth — the model just remixes what it was trained on. **The Lab** is a different bet: a corpus of practitioner talks (the AI Engineer YouTube channel, **794 videos**), a bounded autonomous research loop, and a discipline that **no claim ships without a source anchor** — a precise pointer to the moment in a video where it came from.

The visible output is *From Copilot to Colleague: How AI Engineering Turns Models into Dependable Systems* — a ten-chapter manuscript at [fromcopilottocolleague.com](https://fromcopilottocolleague.com/).

The actual deliverable is **The Method** — the reproducible research-and-writing machine you can read in `programs/` and watch run in `research_passes/`. The manuscript is proof that the method works.

---

## The Manuscript — read it now

[![From Copilot to Colleague](diagrams/01-book-argument-spine.png)](https://fromcopilottocolleague.com/)

Ten chapters in a four-act arc — Problem (1–2), Scaffolding Stack (3–7), Stress Test (8), Widening (9–10). Each chapter:

- opens with an **Evidence of Source** exhibit (the before-vs-after diagram, click to enlarge)
- has three inline figures at section breaks
- ends with an **Evidence Rail** — every claim links back to the exact YouTube moment it came from
- shares a glossary system: dotted-underlined terms in the prose open a side drawer with the definition plus the concept diagram

[**→ Open the book**](https://fromcopilottocolleague.com/)
&nbsp;·&nbsp;
[**→ Browse the Visual Guide (73 diagrams)**](https://fromcopilottocolleague.com/visual-guide)

---

## The Method — how the book is built

![The five-layer pipeline](diagrams/03-scaffolding-stack.png)

A five-layer pipeline governed by a small **Research-Org** control plane:

| Layer | What lives there | Repo dir |
|---|---|---|
| **Source** | Practitioner videos as the corpus of record | `01_Videos/` (notes) · channel metadata in `99_Meta/` |
| **Synthesis** | Themes, people, concepts derived from the corpus | `02_Themes/` · `03_People/` · `04_Concepts/` · public versions in `public/` |
| **Evidence** | Verified claims with anchored video timestamps | `claims/Claims Ledger.md` · `evidence/` · per-anchor JSON in `claims/anchors/` · [event ledgers](https://fromcopilottocolleague.com/ledgers) · [claims-ledger CI](https://github.com/isatimur/claims-ledger) |
| **Manuscript** | Chapter drafts that draw on evidence, never inventing | `public/drafting/` · rendered in `website/src/content/chapter-*.md` |
| **Control plane** | The agent instructions, research passes, autoresearch loop | `programs/` · `tasks/` · `research_passes/` |

The agent loop is bounded: each pass takes a specific mission ("anchor claims 16–19", "rework summaries for videos 680–687"), runs to completion, commits its result, logs the pass. Every operation is reversible and auditable in git.

Read the loop's instructions: [`programs/book_autoresearch.md`](programs/book_autoresearch.md) and [`programs/source_anchoring_pass.md`](programs/source_anchoring_pass.md).

---

## What's genuinely novel here

1. **Source Anchors as a discipline.** Every claim in the manuscript carries a `video_id` + start/end timestamp + verbatim quote. The website's Evidence Rail surfaces them under each chapter as clickable YouTube embeds. **No anchor, no claim.** The same grammar now ships as open-source CI: [claims-ledger](https://github.com/isatimur/claims-ledger) · browse [event ledgers](https://fromcopilottocolleague.com/ledgers).
2. **Quality is measured, not vibed — by a panel of rival models.** Every chapter is scored on six dimensions (humanness, voice, usefulness, evidence density, claim defensibility, redundancy) by a **cross-family LLM judge panel** — Meta Llama-3.3, Alibaba Qwen-2.5, and DeepSeek — and the **median** is the verdict. One model can't flatter prose shaped like its own output, and where the three disagree by more than 20 points, that cell is flagged as where to look. The live scorecard is at [/quality](https://fromcopilottocolleague.com/quality); the rationale is in [`docs/judge-panel-decision.md`](docs/judge-panel-decision.md).
3. **The book is the proof, not the product.** The Method (the reproducible machine) is the actual artefact. The manuscript shows it works.
4. **Method ships with the artefact.** Every agent instruction, every research pass log, every quality judge is in this repo — readable, criticisable, reproducible.
5. **73 hand-built diagrams** that argue visually instead of decorate. See [`diagrams/README.md`](diagrams/README.md) for the full visual guide.

---

## Quick tour of the repo

```
ai-engineering-book-lab/
├── .agents/skills/     # invokable agent Skills (SKILL.md + agents/openai.yaml per skill)
├── 01_Videos/          # source corpus (notes per video, 794+ entries)
├── 02_Themes/          # cross-corpus theme syntheses
├── 03_People/          # speaker profiles
├── 04_Concepts/        # concept pages (Harness, Eval, Context, etc.)
├── 99_Meta/            # corpus stats, ingest scripts, anchor builders
├── claims/             # canonical Claims Ledger + per-anchor JSON
│   ├── Claims Ledger.md
│   └── anchors/
├── diagrams/           # 73 hand-built diagrams (Excalidraw source + PNG)
│   ├── 01–14*.png      # 4 overview + 10 chapter openers
│   ├── concepts/       # 18 concept diagrams
│   ├── inline/         # 38 inline chapter figures
│   └── maps/           # 3 reader's path + methodology maps
├── docs/               # superpowers/specs and plans
├── evidence/           # evidence packs between notes and prose
├── programs/           # agent program instructions (autoresearch, anchoring)
├── public/             # public-safe curated mirror
│   ├── concepts/       # promoted concept pages
│   ├── drafting/       # chapter drafts
│   └── themes/         # promoted themes
├── remotion/           # explainer-video + OG-card renderer (React → video)
├── research_passes/    # cumulative logs of each autonomous pass
├── tasks/              # bounded agent missions
└── website/            # the Reader (React + Vite, deployed to Vercel)
    ├── src/            # catalogue, visual guide, reader pages + EvidenceRail
    ├── scripts/        # diagram sync + sitemap generators
    └── public/         # synced PNGs + manifest.json
```

A full description of public vs internal layers lives in [`PUBLIC_REPO_PLAN.md`](PUBLIC_REPO_PLAN.md). The vocabulary the experiment uses is locked in [`CONTEXT.md`](CONTEXT.md) (The Lab · The Method · The Manuscript · Claim · Source Anchor · Support level).

---

## Infrastructure — claims-ledger

The book's **Source Anchors** discipline ships as open-source CI tooling:

| Tool | What it does | Link |
|------|--------------|------|
| **claims-ledger** | CLI + GitHub Action — every strong claim carries a verbatim quote anchor; CI exits 11 when stale | [github.com/isatimur/claims-ledger](https://github.com/isatimur/claims-ledger) |
| **Event ledgers** | Standalone talk ledgers with `yt://` anchors (5 live samples) | [fromcopilottocolleague.com/ledgers](https://fromcopilottocolleague.com/ledgers) |
| **Sandbox** | Fork-and-run template — zero local install | [claims-ledger-sandbox](https://github.com/isatimur/claims-ledger-sandbox/fork) |

```bash
npx @claims-ledger/edt init   # after npm publish — see claims-ledger docs/NPM-PUBLISH.md
```

This repo gates its own claims via the same grammar — see [`.ledger/claims.md`](.ledger/claims.md) and the live badge above.

---

## Status (2026-06)

Live counts are generated into [`STATS.md`](STATS.md) on every corpus change; the figures below are a snapshot.

- **794 videos** ingested from the AI Engineer channel
- **54 claims** anchored to video timestamps (44 strong, 10 moderate); **199 anchors**, 198 high-confidence
- **50 speaker profiles** and **19 concept pages** synthesized from the corpus
- **10 chapters** — all at **Drafting** depth — render live at [fromcopilottocolleague.com/read](https://fromcopilottocolleague.com/read)
- **73 hand-built diagrams** (4 overview + 10 chapter openers + 18 concept + 38 inline + 3 maps)
- **Evidence Rail** ships per chapter — every claim renders an embedded YouTube clip at its exact timestamp
- **Cross-family judge panel** — every chapter scored on 6 dimensions by a median-of-three panel (Llama-3.3 · Qwen-2.5 · DeepSeek) so no single model grades its own style; live at [fromcopilottocolleague.com/quality](https://fromcopilottocolleague.com/quality)
- **Per-chapter SEO routes** live (36 prerendered pages + sitemap + JSON-LD); machine-readable [`/llms.txt`](https://fromcopilottocolleague.com/llms.txt) and full-text markdown for agents
- **CI/CD** wired (build/test on PR, auto-deploy on push, evidence + stats regen on corpus/claims change) — see [`DEPLOY.md`](DEPLOY.md)

---

## How you can engage

This is a public experiment. A few entry points that are genuinely useful right now:

| If you want to… | Start here |
|---|---|
| **Read the book** | [fromcopilottocolleague.com](https://fromcopilottocolleague.com/) — chapters render with their evidence rail |
| **Push back on a claim** | Open an issue with the `claim:` prefix and quote the Claims Ledger entry |
| **Add a source** | The corpus is the AI Engineer channel; for other sources, propose via an issue first — adding sources is a careful editorial call, not automatic |
| **Improve a diagram** | All 73 are editable Excalidraw JSON; open `diagrams/<name>.excalidraw` at [excalidraw.com](https://excalidraw.com) |
| **Read the method** | [`programs/book_autoresearch.md`](programs/book_autoresearch.md), [`programs/source_anchoring_pass.md`](programs/source_anchoring_pass.md), then [`research_passes/`](research_passes/) for logs of what's been tried |
| **Fork the method for your own corpus** | The MIT license lets you. The system isn't tied to AI Engineer — swap the source corpus and most of the machinery still applies |
| **Star the repo** | [⭐ Star it](https://github.com/isatimur/ai-engineering-book-lab) if a source-anchored, panel-graded book is the way AI writing *should* be built — stars are how this experiment earns the right to keep running |

---

## Inspiration

- **Autoresearch** (the underlying spirit — bounded research loops with self-improving instructions, originally from AI/ML research workflows)
- **Karpathy's *Software 2.0*** and **Sutton's *The Bitter Lesson*** (why investing in process beats investing in heroic effort)
- **Knuth's *Literate Programming*** (the idea that the artefact is a system + its derivation, not just the output)
- ***Designing Data-Intensive Applications*** (the editorial bar this manuscript aims at)
- **The AI Engineer practitioner community** for being the corpus

---

## Repository Blueprint

### System Overview

The repository turns a corpus of AI Engineer conference talks into three books and two websites. Code lives in five folders. The rest of the tree (`01_Videos/`, `02_Themes/`, `claims*/`, `evidence*/`, `public/drafting*/`, and so on) is notes and manuscript, not code.

The data flows one way:

1. `99_Meta/scripts` ingests talks with yt-dlp and rebuilds the corpus notes.
2. `99_Meta/scripts/anchor` ties ledger quotes to timed transcript anchors and writes `website/src/evidence.json`.
3. `diagrams/` and `remotion/` turn the corpus and chapters into figures, covers and videos.
4. `website/` builds the reader and the press site from all of the above.

`scripts/` holds the gates that check this chain, plus the build, cover and audiobook tools.

Those gates all ask whether a sentence is true: the quote is on the tape, the claim carries its support, the figure's numbers match the corpus. A chapter can pass every one of them and still read as if a model wrote it. `99_Meta/scripts/check_prose_slop.py` is the one gate that asks how the prose reads, scoring every paragraph of the three book sources and the docs against a vendored copy of the de-slop detector.

### Subdirectories & System Boundaries

- `99_Meta`: [./99_Meta/README.md](./99_Meta/README.md) — corpus back office. Ingest (`ingest_ai_engineer_videos.py:rebuild_corpus_artifacts`, the single writer of corpus artifacts), corpus gates, the prose gate (`check_prose_slop.py`), judge-score merging, stats and versions exports, the `anchor/` quote-to-transcript toolkit, and `vendor/de_slop/` (one vendored third-party file, see its [PROVENANCE.md](./99_Meta/vendor/de_slop/PROVENANCE.md)).
- `diagrams`: [./diagrams/README.md](./diagrams/README.md) — Excalidraw sources and their Python generators. `_update_corpus_counts.py` keeps printed corpus counts in step with `99_Meta/Corpus Stats.md` (`--check` gate). `covers/_grow_specimen.py` grows the cover plates from `01_Videos/`.
- `remotion`: [./remotion/README.md](./remotion/README.md) — Remotion project for the chapter explainer videos (`Chapter01`, `Chapter02`) and per-chapter og:image cards (`OgCard`, `npm run render:og`).
- `scripts`: [./scripts/README.md](./scripts/README.md) — integrity gates (`check_claims_integrity.py`, `check_book_consistency.py`, `verify_artifact_anchors.py`, `check_diagram_sync.py`), build, sync and cover shell scripts, `audiobook_gen/` (ACX audiobook renderer) and `mash_agent/` (agent-judged book-mash runs).
- `website`: [./website/README.md](./website/README.md) — Vite + vite-react-ssg app. One build serves fromcopilottocolleague.com (Book 1) and aiepress.com (the press); `middleware.ts` splits by host. The prebuild scripts in `website/scripts/` sync content from the folders above.

### Global Invariants

- Every claim in a ledger carries at least one anchor. `99_Meta/scripts/anchor/build_evidence.py` derives `website/src/evidence*.json` from the ledgers; the website never edits them by hand.
- Transcripts (`99_Meta/transcripts/`) are gitignored, so the quote-fidelity checks (`scripts/check_claims_integrity.py`, `99_Meta/scripts/anchor/verify_ledger.py`) must run locally. In CI they pass vacuously.
- Generated notes and data files belong to their scripts: change the script and regenerate, never the output (`99_Meta/scripts/ingest_ai_engineer_videos.py:rebuild_corpus_artifacts`, `website/scripts/gen-press-explainer.mjs`).
- Each website page has one canonical domain (`website/src/data/book.ts:publicUrl`). `PRESS_PATH_PREFIXES` has copies in `book.ts`, `middleware.ts` and `gen-sitemap.mjs` that must agree.
- Gates exit 0 on pass and 1 on drift; `check_claims_integrity.py` exits 2 when a check crashes.
- A gate that cannot fail is worse than no gate, because it looks like verification. The quote-fidelity checks pass vacuously in CI for a reason the row above records; `99_Meta/scripts/check_prose_slop.py` refuses to, and exits 1 when its `surfaces` list matches no file.
- Ratchets gate a count, never a share: `99_Meta/corpus-quality.json` holds the enriched-note floor and `99_Meta/prose-slop.json` the weak-or-fail paragraph ceiling. `prose-slop.json` also pins the sha256 of the detector that measured the ceiling, and the gate exits 1 when the pin and the vendored file disagree.

### Global Side Effects

- Network: yt-dlp (YouTube) in `99_Meta/scripts`; ElevenLabs and OpenAI TTS in `scripts/audiobook_gen`.
- Git: `scripts/commit_regenerated.sh` commits and pushes, and runs `git reset --hard origin/<branch>` when a push is rejected.
- Disk: the website prebuild writes into `website/src/` and `website/public/`; diagram and cover scripts overwrite their `.excalidraw`, `.svg` and `.png` outputs; Remotion renders write to gitignored `remotion/out/`.
- Deploy: the `website-deploy` workflow ships `website/` to Vercel.

### System Verification

- Website: `cd website && npm test && npm run lint`
- Python scripts: `for t in scripts/test_*.py 99_Meta/scripts/test_*.py; do python3 "$t"; done` (what `.github/workflows/script-tests.yml` runs)
- Anchor toolkit: `cd 99_Meta/scripts/anchor && python3 -m unittest discover -p 'test_*.py'`
- Diagram gates: `python3 diagrams/_update_corpus_counts.py --check` and `python3 diagrams/covers/_grow_specimen.py --check`
- Quote fidelity (local only): `python3 scripts/check_claims_integrity.py`
- Prose slop: `python3 99_Meta/scripts/check_prose_slop.py` (what `.github/workflows/prose-gate.yml` runs, after its negative controls)

---

## License

MIT — see [LICENSE](LICENSE). The manuscript prose is part of the experiment; if you cite or build on it, an attribution back to the experiment is appreciated but not required.

---

<div align="center">

*Built openly. Source-anchored. Continuously improving.*

[**Read the book →**](https://fromcopilottocolleague.com/)
&nbsp;·&nbsp;
[**Browse the diagrams →**](https://fromcopilottocolleague.com/visual-guide)
&nbsp;·&nbsp;
[**Inspect the method →**](programs/)

</div>
