#!/usr/bin/env python3
"""Prose linter flagging DeepSeek stock filler, Gemini Neon stylistic tics,
repetition crutches, and erotica clichés.

Usage:
    python3 scripts/prose_linter.py sessions/
    python3 scripts/prose_linter.py sessions/01-opening.md --crutch-limit 2
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Always-flag line-level patterns
LINE_PATTERNS: list[tuple[str, str, re.Pattern[str]]] = [
    # Stock filler (DeepSeek / general RP slop)
    ("stock-filler", "heavy-with", re.compile(r"\bheavy with\b", re.I)),
    ("stock-filler", "breath-catching", re.compile(r"\b(breath caught|caught (his|her|their) breath|let out a breath (he|she|they) didn't know)\b", re.I)),
    ("stock-filler", "chuckle-filler", re.compile(r"\b(chuckled|let out a (dry |soft |low )?chuckle)\b", re.I)),
    ("stock-filler", "generic-emotion-wave", re.compile(r"\ba wave of \w+ washed over\b", re.I)),
    ("stock-filler", "shiver-cliche", re.compile(r"\bsent a shiver down\b", re.I)),
    ("stock-filler", "animal-duality", re.compile(r"\bthe (wolf|lion|raven|prey|beast|dragon|predator) in (him|her|them)\b", re.I)),
    # Gemini Neon tics (calibrated against empirical Neon transcripts)
    ("gemini-tic", "antithesis-not-x-not-y", re.compile(r"\bNot [^.\n]{2,40}\.\s*Not [^.\n]{2,40}\.", re.I)),
    ("gemini-tic", "it-wasnt-x-it-was-y", re.compile(r"\bIt wasn['’]t [^.\n]{2,45}\.\s*It was\b", re.I)),
    ("gemini-tic", "clinical-metaphor", re.compile(r"\b(the )?(calculus|architecture|geometry|symphony|tapestry) of\b", re.I)),
    ("gemini-tic", "accounting-metaphor", re.compile(r"\b((operational|institutional|foundry|clinic|unspoken|garrison|political|survival) math|pricing out|uneven ledger)\b", re.I)),
    ("gemini-tic", "sternum-ribs-container", re.compile(r"\b(behind|beneath) (his|her|their) (sternum|ribs|collarbones?)\b", re.I)),
    ("gemini-tic", "calibrated-tic", re.compile(r"\bcalibrated\b", re.I)),
    ("gemini-tic", "hummed-with", re.compile(r"\bhummed with\b", re.I)),
    # Erotica clichés
    ("intimate-cliche", "erotica-cliche", re.compile(r"\b(electricity coursed|worlds collided|ministrations|claimed (him|her|them|his|her|their) mouth)\b", re.I)),
]

# Soft crutches: acceptable once in a scene, flagged when repeated >= crutch_limit times per file
CRUTCH_PATTERNS: list[tuple[str, str, re.Pattern[str]]] = [
    ("neon-crutch", "cleanly", re.compile(r"\bcleanly\b", re.I)),
    ("neon-crutch", "dry-dryly", re.compile(r"\bdry(ly)?\b", re.I)),
    ("neon-crutch", "dialogue-evenly", re.compile(r"\b(says|replies|answers|asks|adds|murmurs) evenly\b", re.I)),
    ("neon-crutch", "a-fraction", re.compile(r"\ba fraction\b", re.I)),
    ("neon-crutch", "beat-counting", re.compile(r"\b(half a|for two|for three|for four|two full|three full) beats?\b", re.I)),
    ("neon-crutch", "micro-measurements", re.compile(r"\b(a millimeter|quarter-inch|half an inch|three deliberate degrees)\b", re.I)),
    ("neon-crutch", "arithmetic", re.compile(r"\barithmetic\b", re.I)),
    ("neon-crutch", "sensory-triplet-smells", re.compile(r"\bsmells (faintly )?of [^.\n]{3,60},\s*[^.\n]{2,40},\s*and\b", re.I)),
    ("voice-drift", "em-dash-overuse", re.compile(r"—")),
]


def lint_file(path: Path, crutch_limit: int) -> tuple[list[tuple[int, str, str, str]], list[tuple[str, str, list[int]]]]:
    line_hits: list[tuple[int, str, str, str]] = []
    crutch_lines: dict[tuple[str, str], list[int]] = {}

    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except Exception as exc:
        print(f"[error] Could not read {path}: {exc}", file=sys.stderr)
        return line_hits, []

    for lineno, line in enumerate(lines, start=1):
        for category, label, regex in LINE_PATTERNS:
            for match in regex.finditer(line):
                snippet = line.strip()
                if len(snippet) > 100:
                    start = max(0, match.start() - 30)
                    end = min(len(line), match.end() + 40)
                    snippet = "..." + line[start:end].strip() + "..."
                line_hits.append((lineno, category, label, snippet))

        for category, label, regex in CRUTCH_PATTERNS:
            if regex.search(line):
                crutch_lines.setdefault((category, label), []).append(lineno)

    crutch_hits = [
        (category, label, nums)
        for (category, label), nums in crutch_lines.items()
        if len(nums) >= crutch_limit
    ]
    return line_hits, crutch_hits


def collect_files(targets: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in targets:
        p = Path(raw)
        if p.is_file():
            files.append(p)
        elif p.is_dir():
            files.extend(
                sorted(
                    f for f in p.rglob("*.md")
                    if f.name.lower() != "readme.md"
                )
            )
    return files


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lint fiction prose for stock filler, Gemini Neon tics, and repetition crutches."
    )
    parser.add_argument("targets", nargs="+", help="Markdown file(s) or directory to scan.")
    parser.add_argument(
        "--crutch-limit",
        type=int,
        default=2,
        help="Minimum occurrences per file before flagging soft Neon crutches (default: 2).",
    )
    args = parser.parse_args()

    files = collect_files(args.targets)
    if not files:
        print("No prose markdown files found.")
        return 0

    total_line_hits = 0
    total_crutch_hits = 0
    for path in files:
        line_hits, crutch_hits = lint_file(path, args.crutch_limit)
        for lineno, category, label, snippet in line_hits:
            print(f"{path}:{lineno} [{category}:{label}] {snippet}")
        for category, label, nums in crutch_hits:
            preview = ", ".join(f"L{n}" for n in nums[:10])
            suffix = f" (+{len(nums) - 10} more)" if len(nums) > 10 else ""
            print(f"{path} [{category}:{label}] repeated {len(nums)}x ({preview}{suffix})")
        total_line_hits += len(line_hits)
        total_crutch_hits += len(crutch_hits)

    print(
        f"\nScanned {len(files)} file(s): {total_line_hits} line flag(s), "
        f"{total_crutch_hits} repetition crutch alert(s)."
    )
    return 1 if (total_line_hits + total_crutch_hits) > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
