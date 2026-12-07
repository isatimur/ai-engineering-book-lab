#!/usr/bin/env python3
"""Gate: no published paragraph may read as AI slop.

The lab gates what a sentence *claims* — that a quote is on the tape, that a
claim carries its support, that a figure's numbers match the corpus. Nothing
gated how the prose *reads*. This is that gate.

It scores every paragraph of the three book sources and the docs with the
vendored de-slop detector and fails when any paragraph lands in the `weak` or
`fail` band. The ceiling lives in `99_Meta/prose-slop.json` and is 0: at the
time of writing, 88 files and 85,499 words contained no such paragraph, so a
zero ceiling costs nothing today and blocks the first one that appears.

Three things this deliberately does NOT do:

  * It does not gate the `moderate` band. 27 paragraphs sit there, mostly on
    em dashes inside a speaker's quotation, which is protected text nobody
    should edit. A gate that fires on those is a gate that gets switched off.
  * It does not gate a *share*. The count is the ratchet, the same rule
    `corpus_health.py` uses for enrichment: new chapters are free, a new weak
    paragraph is not.
  * It does not judge whether a paragraph has a point. The detector measures
    surface tells only — a paragraph with zero tells can still be hollow. This
    gate catches the slop a machine can see and claims nothing more.

Run: python3 99_Meta/scripts/check_prose_slop.py [--json] [--config PATH]
Exit: 0 within ceiling, 1 over it, on a detector that moved, or on no files.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
VENDOR = REPO / "99_Meta" / "vendor" / "de_slop"
CONFIG = REPO / "99_Meta" / "prose-slop.json"

sys.path.insert(0, str(VENDOR))

import flag_slop  # noqa: E402

FAILING_BANDS = ("weak", "fail")


def detector_fingerprint() -> str:
    """sha256 of the vendored detector, as the config records it."""
    return hashlib.sha256((VENDOR / "flag_slop.py").read_bytes()).hexdigest()


def gated_files(config: dict) -> list[Path]:
    """Every file the configured surfaces match, deduplicated and sorted.

    A surface naming one file is as valid as a glob: book 1's prose lives in a
    single compiled manuscript, and `public/drafting/` is generated from it, so
    gating both would report one defect twice and tempt an edit to the copy a
    sync silently reverts.
    """
    found: set[Path] = set()
    for pattern in config["surfaces"]:
        direct = REPO / pattern
        if direct.is_file():
            found.add(direct)
            continue
        found.update(p for p in REPO.glob(pattern) if p.is_file())
    return sorted(found)


def scan(paths: list[Path]) -> tuple[list[dict], dict]:
    """Score every path. Returns (offending paragraphs, totals)."""
    offenders: list[dict] = []
    words = hits = paragraphs = 0
    for path in paths:
        scored = flag_slop.score(path.read_text(encoding="utf-8"))
        for para in scored["paragraphs"]:
            words += para["words"]
            hits += len(para["hits"])
            paragraphs += 1
            if para["slop_band"] in FAILING_BANDS:
                offenders.append({
                    "file": str(path.relative_to(REPO)),
                    "line": para["line_start"],
                    "band": para["slop_band"],
                    "score": para["slop_score"],
                    "tells": para["by_type"],
                })
    totals = {
        "files": len(paths), "paragraphs": paragraphs,
        "words": words, "hits": hits,
        "hits_per_1k": round(hits / words * 1000, 2) if words else 0.0,
    }
    return offenders, totals


def run(config_path: Path) -> tuple[int, dict]:
    config = json.loads(config_path.read_text(encoding="utf-8"))
    problems: list[str] = []

    pinned = config.get("detector_sha256")
    actual = detector_fingerprint()
    if pinned != actual:
        problems.append(
            f"the vendored detector is not the one this ceiling was measured "
            f"against: config pins {pinned}, file is {actual}. Re-read the "
            f"bands before trusting the ceiling (see vendor/de_slop/PROVENANCE.md)."
        )

    paths = gated_files(config)
    if not paths:
        problems.append(
            "no files matched any surface in prose-slop.json — refusing to "
            "pass vacuously. A gate that scans nothing is not a gate."
        )

    offenders, totals = scan(paths)
    ceiling = config["weak_or_fail_ceiling"]
    if len(offenders) > ceiling:
        problems.append(
            f"{len(offenders)} paragraph(s) in the {FAILING_BANDS} bands, "
            f"ceiling is {ceiling}."
        )

    report = {
        "totals": totals, "ceiling": ceiling,
        "offenders": offenders, "problems": problems,
        "detector_version": getattr(flag_slop, "__version__", "unknown"),
    }
    return (1 if problems else 0), report


def _human(report: dict) -> None:
    t = report["totals"]
    print(f"prose-slop gate — detector v{report['detector_version']}")
    print(f"  {t['files']} files, {t['paragraphs']} paragraphs, {t['words']} words")
    print(f"  {t['hits']} surface tells ({t['hits_per_1k']} per 1k words)")
    print(f"  {len(report['offenders'])} weak/fail paragraph(s), ceiling "
          f"{report['ceiling']}")
    for o in report["offenders"]:
        tells = ", ".join(f"{k}:{v}" for k, v in sorted(o["tells"].items()))
        print(f"    {o['file']}:{o['line']}  {o['band']} ({o['score']})  {tells}")
    for p in report["problems"]:
        print(f"::error::prose-slop: {p}")
    if not report["problems"]:
        print("OK — every gated paragraph reads at moderate or better.")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--config", type=Path, default=CONFIG)
    ap.add_argument("--json", action="store_true", help="machine-readable report")
    args = ap.parse_args(argv)
    code, report = run(args.config)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        _human(report)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
