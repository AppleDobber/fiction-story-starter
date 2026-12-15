#!/usr/bin/env python3
"""Scaffold an isolated story project workspace for use with the fiction-engine plugin.

Creates a lean Layer 2 setting GEMINI.md, canon/ templates, and sessions/ directory
without overwriting existing files unless --force is passed.

Usage:
    python3 scripts/init_story.py --target ./story-first-lander --title "First Lander"
"""

from __future__ import annotations

import argparse
from pathlib import Path


def templates(title: str) -> dict[str, str]:
    return {
        "GEMINI.md": f"""# Setting Rule — {title} (Layer 2)

> Layer 1 (prose craft, anti-slop, epistemic discipline) is supplied by the `fiction-engine` plugin.
> Keep this file strictly scoped to **{title}** (~1–2 KB).

## World Physics & Material Constraints
- **Core premise / speculative mechanism:** `<replace>`
- **Scarcity & logistics:** `<what is scarce, expensive, slow, or lethal here>`
- **Hard limits:** `<what cannot be bypassed by willpower or tech>`

## Cognitive Register & Local Vocabulary
- **How locals think and speak:** `<metaphors, superstitions, institutional jargon, taboos>`
- **What outsiders misread:** `<specific cross-cultural or institutional blind spots>`

## Active Power Landscape
- **Primary factions / institutions:** `<2–4 groups with conflicting incentives>`
- **Baseline threat environment:** `<biohazard, surveillance, orbital reach, scarcity, etc.>`
""",
        "canon/state.md": f"""# World State — {title} (Authoritative Canon)

- **Setting / Campaign:** `{title}`
- **Current Timestamp:** `<day / shift / season / time>`
- **Active Scene Location:** `<location>`
- **Environment & Hazards:** `<lighting, weather, surveillance, containment status, terrain>`

## Player Character
- **Position:** `<where in scene>`
- **Physical Condition:** `<injuries, fatigue, hunger, exposure, status>`
- **Carried Objects:** `<items>`
- **Active Signal Stack (Lethal Warnings):** `0`

## Present NPCs
| Name | Position | Condition | Immediate Focus |
| :--- | :--- | :--- | :--- |
| `<NPC>` | `<spot>` | `<condition>` | `<what they are doing right now>` |

## Recent Continuity Log (Last 5 Beats)
- *(Seeded at scene start)*
""",
        "canon/clocks.json": """{
  "clocks": [
    {
      "id": "example_clock",
      "name": "Example Countdown (replace when seeding scenario)",
      "current": 4,
      "max": 4,
      "at_zero": "Describe the concrete world event triggered at 0.",
      "visibility": "hidden",
      "active": false
    }
  ]
}
""",
        "canon/knowledge.md": """# Epistemic Ledger (Who Knows What)

Every significant fact must record **how** a character or faction learned it. Unlisted characters do not know it.

## Player Character Knowledge
- **Confirmed facts:** *(none yet)*
- **Suspicions / theories:** *(player-supplied only)*

## NPC & Faction Knowledge
| Holder | Fact or Belief | Truth Status | Source / Channel | When Learned |
| :--- | :--- | :--- | :--- | :--- |
| `<NPC/Faction>` | `<fact or rumor>` | `true / partial / false` | `<witnessed / log / rumor>` | `<timestamp>` |
""",
        "canon/institutions.md": """# Institutions & Factions

| Institution | Core Goal | Calendar / Deadline | Current Pressure | Next Move | Stance Toward PC |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `<Faction>` | `<objective>` | `<date/cycle>` | `<strain or threat>` | `<concrete action>` | `<observed posture>` |
""",
        "canon/ledger.md": """# Consequence & Standing Ledger

## Queued Consequences (Pending Echoes)
| Trigger / Cause | Channel | Expected Timing | Concrete Effect When Landed | Status |
| :--- | :--- | :--- | :--- | :--- |
| `<prior action>` | `<rumor / audit / third party>` | `<turns or date>` | `<specific lateral cost>` | `pending` |

## Active Debts, Grudges & Promises
| Between | Kind | Terms / Weight | Last Tested |
| :--- | :--- | :--- | :--- |
| `<A -> B>` | `debt / grudge / promise` | `<concrete obligation>` | `<timestamp>` |
""",
        "canon/gm_secrets.md": """# GM Secrets (Veiled Payloads)

> **STRICT VEIL:** Payloads listed here never appear directly in prose or OOC recaps.
> Render only the *process of concealment* and observable tells until uncovered in fiction.

| Secret ID | Holder(s) | Veiled Payload | Observable Tell(s) | Exposure Risk / Channel |
| :--- | :--- | :--- | :--- | :--- |
| `SEC-01` | `<NPC>` | `<the hidden truth>` | `<rehearsed cover, skipped beat, physical habit>` | `<how it could leak>` |
""",
        "canon/npcs/_template.md": """# NPC: `<Name>`

- **Role / Position:** `<in-world role>`
- **Cognitive Register:** `<education, cultural frame, jargon, stress response>`
- **Current Condition:** `<physical & emotional state>`

## Drives & Limits
- **Core Want:** `<something they cannot simply take>`
- **Off-Screen Project:** `<active pursuit unrelated to the PC>`
- **Finite Resources:** `<people, access, leverage, time—and what spending them costs>`
- **Limit / Flaw:** `<blind spot, compulsion, constraint>`
- **History as Habit / Object:** `<1–2 concrete behavioral tells or possessions>`

## Behavioral Standing Toward PC
- **Current Posture:** `<trusting / wary / transactional / hostile>`
- **Observed History:** `<actions they actually witnessed or heard about>`
- **Will Risk:** `<what they will spend or do for the PC right now>`
- **Will Refuse / Breaking Point:** `<where their cooperation stops>`

## Veil Pointer
- **Secret ID(s):** `<reference to canon/gm_secrets.md, or none>`
""",
        "sessions/README.md": f"""# {title} — Sessions

Rendered scenes and chapter logs live here (e.g., `sessions/01-opening.md`).
Start a fresh conversation every chapter/arc whenever context grows heavy—`canon/` on disk is authoritative.
""",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold an isolated story project workspace.")
    parser.add_argument("--target", default=".", help="Target story project directory.")
    parser.add_argument("--title", default="Untitled Story", help="Story/setting title.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files.")
    args = parser.parse_args()

    root = Path(args.target).resolve()
    created: list[str] = []
    skipped: list[str] = []

    for rel, content in templates(args.title).items():
        dest = root / rel
        if dest.exists() and not args.force:
            skipped.append(rel)
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8")
        created.append(rel)

    print(f"Initialized story workspace at {root}")
    print(f"  Created: {len(created)} file(s)")
    if skipped:
        print(f"  Skipped existing: {len(skipped)} file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
