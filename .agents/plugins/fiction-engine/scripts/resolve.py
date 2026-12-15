#!/usr/bin/env python3
"""Optional unbiased bell-curve adjudicator for contested World Engine turns.

Uses 2d6 + bounded situational modifier (-3..+3) so uncertainty naturally clusters
in the middle (mixed / success with cost / failure with foothold), reserving clean
triumph and clean catastrophe for extremes. Keep results private from prose.
"""

from __future__ import annotations

import argparse
import json
import random
from datetime import datetime, timezone
from pathlib import Path


def classify(total: int) -> tuple[str, str]:
    if total <= 3:
        return ("clean_disaster", "Outcome fails hard; full situational hazard lands.")
    if total <= 5:
        return ("failure_with_foothold", "Primary intent fails, but leaves leverage, information, or a partial escape.")
    if total <= 7:
        return ("mixed", "Partial progress entangled with an immediate complication or trade-off.")
    if total <= 9:
        return ("success_with_cost", "Primary intent lands, but spends resources, time, injury, or exposure.")
    if total == 10:
        return ("solid_success", "Primary intent succeeds cleanly with minor environmental friction.")
    return ("clean_triumph", "Primary intent succeeds decisively with earned positional advantage.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Middle-weighted 2d6 situational adjudicator.")
    parser.add_argument("--action", required=True, help="Brief description of the contested move.")
    parser.add_argument("--pro", action="append", default=[], help="Concrete factor favoring the actor (repeatable).")
    parser.add_argument("--con", action="append", default=[], help="Concrete factor opposing the actor (repeatable).")
    parser.add_argument("--seed", type=int, default=None, help="Optional RNG seed for reproducible testing.")
    parser.add_argument("--log", default="", help="Optional JSONL file to append the resolution record.")
    args = parser.parse_args()

    rng = random.Random(args.seed)
    d1, d2 = rng.randint(1, 6), rng.randint(1, 6)
    raw_mod = len(args.pro) - len(args.con)
    mod = max(-3, min(3, raw_mod))
    total = d1 + d2 + mod
    band, guidance = classify(total)

    result = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "action": args.action,
        "pros": args.pro,
        "cons": args.con,
        "dice": [d1, d2],
        "modifier": mod,
        "total": total,
        "band": band,
        "guidance": guidance,
    }

    if args.log:
        log_path = Path(args.log)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        with log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(result) + "\n")

    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
