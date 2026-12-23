---
name: world-audit
description: >-
  Periodic continuity, epistemic, clock, and Veil audit workflow. Activate every 10 turns
  (or when prompted by the turn-tracker hook or user) to reconcile canon/ files against
  recent sessions/ prose and refresh world momentum.
---

# World Audit & Canon Sync

Run this workflow every 10 turns, at session end, before starting a fresh arc conversation, or whenever the user requests a canon audit.

## Steps
1. **Run the bundled prose linter** on recent scene files in `sessions/` (if any exist):
   Run [prose_linter.py](../../scripts/prose_linter.py) against `sessions/`.
2. **Audit `canon/` against recent prose** (optionally via the Continuity & Veil Auditor subagent in [subagent-patterns.md](../world-engine/references/subagent-patterns.md)):
   - `canon/state.md`: Reconcile positions, injuries, fatigue, inventory, and elapsed time.
   - `canon/knowledge.md`: Verify every new fact learned has a source and timestamp; prune outdated assumptions only when a character actually revised them.
   - `canon/clocks.json`: Check all active clocks; any clock at `0` must have its consequence scheduled in `canon/ledger.md` or resolved in-scene.
   - `canon/npcs/`: Reconcile `Current state` (`Physical load`, `Mental load`, `Active degradations`), apply `Recovery & regulation` decay if earned in-fiction, log completed/stalled `LONG-TERM GOAL` `Steps` and their costs, and update `Standing toward PC` (`Current posture`, `Observed history`, `Will risk`, `Will refuse / breaking point`) for every active NPC.
   - `canon/institutions.md`: Advance institutional calendars and pressure.
   - `canon/ledger.md`: Promote overdue delayed consequences into active pressure.
   - `canon/gm_secrets.md`: Confirm no secret leaked across minds to an NPC without an in-world source, and no `[HARD-VEIL]` payload leaked prematurely; log any newly exposed tells or uncovered truths.
3. **Summarize cleanly in OOC (only if requested or at session end):** Report canon updates made without exposing `[HARD-VEIL]` payloads from `canon/gm_secrets.md`.
