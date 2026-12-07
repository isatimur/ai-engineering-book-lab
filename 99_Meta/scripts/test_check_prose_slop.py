#!/usr/bin/env python3
"""Negative controls for check_prose_slop.py.

GATES.md ends on the rule these exist to serve: a gate that cannot fail is
worse than no gate, because it looks like verification. Four gates in this repo
have shipped unable to fail — a dormant secret, a `jq` parse, a BSD `stat`, a
hardcoded success. So the first thing proved here is that this one fails, on
slop, on a moved detector, and on an empty file list.

The second thing proved is what it must NOT fail on: a markdown table, whose
empty cells are written as em dashes. The vendored detector reads tables as
out of scope; before that fix, ROADMAP.md banded `fail` on a single
4,927-word pseudo-paragraph and the gate's first act would have been to block
a table.

Run: python3 99_Meta/scripts/test_check_prose_slop.py
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import check_prose_slop as cps  # noqa: E402

SLOP = (
    "# Draft\n"
    "\n"
    "In today's fast-paced digital landscape, it's worth noting that there are\n"
    "several key factors to consider. Let's dive in. At the end of the day, this\n"
    "truly game-changing approach empowers teams to leverage cutting-edge tooling.\n"
)

CLEAN = (
    "# Draft\n"
    "\n"
    "A cache miss costs the full computation plus the bookkeeping of storing the\n"
    "result. Caches win only when hits outnumber misses enough to pay that back.\n"
)

TABLE = (
    "## Tracking\n"
    "\n"
    "| Speaker | Channel | Sent | Reply |\n"
    "|---|---|---|---|\n"
    "| Joel Hron | — | — | — |\n"
    "| Sean Grove | — | — | — |\n"
)


class GateOnAFixture(unittest.TestCase):
    """Each test builds a one-file repo and points the gate at it."""

    def gate(self, body: str, *, ceiling: int = 0, sha: str | None = None,
             surfaces: list[str] | None = None):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        (root / "draft.md").write_text(body, encoding="utf-8")
        config = root / "prose-slop.json"
        config.write_text(json.dumps({
            "weak_or_fail_ceiling": ceiling,
            "detector_sha256": sha if sha is not None else cps.detector_fingerprint(),
            "surfaces": surfaces if surfaces is not None else ["*.md"],
        }), encoding="utf-8")
        original = cps.REPO
        cps.REPO = root
        try:
            return cps.run(config)
        finally:
            cps.REPO = original

    def test_a_slop_paragraph_fails_the_gate(self):
        code, report = self.gate(SLOP)
        self.assertEqual(code, 1, report)
        self.assertTrue(report["offenders"], "no offending paragraph reported")
        self.assertIn(report["offenders"][0]["band"], cps.FAILING_BANDS)

    def test_clean_prose_passes(self):
        code, report = self.gate(CLEAN)
        self.assertEqual(code, 0, report["problems"])
        self.assertEqual(report["offenders"], [])

    def test_a_markdown_table_is_not_prose(self):
        # Empty cells are em dashes. Scoring them as prose made a tracking
        # table read as em-dash theatrics, and a long table band `fail` on
        # length alone. Neither is a defect in the document.
        code, report = self.gate(TABLE)
        self.assertEqual(code, 0, report["problems"])
        self.assertEqual(report["totals"]["paragraphs"], 0)

    def test_the_ceiling_is_a_ceiling_not_a_floor(self):
        over, _ = self.gate(SLOP, ceiling=0)
        at, report = self.gate(SLOP, ceiling=1)
        self.assertEqual(over, 1)
        self.assertEqual(at, 0, report["problems"])

    def test_a_moved_detector_fails_before_the_bands_are_trusted(self):
        # A refresh that changes the rules moves every band. The ceiling was
        # measured against one detector; say so, rather than silently
        # re-measuring against another.
        code, report = self.gate(CLEAN, sha="0" * 64)
        self.assertEqual(code, 1)
        self.assertTrue(any("vendored detector" in p for p in report["problems"]),
                        report["problems"])

    def test_scanning_nothing_refuses_to_pass(self):
        code, report = self.gate(CLEAN, surfaces=["no/such/path/*.md"])
        self.assertEqual(code, 1)
        self.assertTrue(any("vacuously" in p for p in report["problems"]),
                        report["problems"])


class TheLiveRepo(unittest.TestCase):
    def test_the_published_prose_passes_its_own_gate(self):
        code, report = cps.run(cps.CONFIG)
        self.assertEqual(code, 0, report["problems"])

    def test_the_gate_actually_reads_the_books(self):
        # A surfaces list that quietly stops matching is the vacuous-pass bug
        # one step up: the gate still scans files, just not the ones that
        # matter. Pin that all three book sources are in scope.
        files = {str(p.relative_to(cps.REPO))
                 for p in cps.gated_files(json.loads(
                     cps.CONFIG.read_text(encoding="utf-8")))}
        self.assertIn("05_Book_Ideas/Drafting Layer/"
                      "AI Engineering Book - Manuscript Draft.md", files)
        self.assertTrue(any(f.startswith("public/drafting-2/") for f in files))
        self.assertTrue(any(f.startswith("public/drafting-3/") for f in files))


if __name__ == "__main__":
    unittest.main(verbosity=2)
