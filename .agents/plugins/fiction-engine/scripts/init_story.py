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
        "canon/gm_secrets.md": """# GM Secrets (Cross-NPC Epistemic Firewalls & Selective Hard-Veils)

> **EPISTEMIC FIREWALL:** Never leak a secret across minds to an NPC who lacks an in-world source.
> Inside the secret-holder's own close-third POV, their motives and active plans run **openly on the page** by default so the narrator can think directly as them—keep a payload hidden from the reader *only* if explicitly tagged `[HARD-VEIL]`.

| Secret ID | Holder(s) | Payload (add `[HARD-VEIL]` only if hidden from reader) | Observable Tell(s) | Exposure Risk / Channel |
| :--- | :--- | :--- | :--- | :--- |
| `SEC-01` | `<NPC>` | `<the hidden truth>` | `<rehearsed cover, skipped beat, physical habit>` | `<how it could leak>` |
""",
        "canon/npcs/_template.md": """# [NAME]
One-line essence: [Who they are in a single sentence — the hook the model latches onto.]

---

## IDENTITY
Age / Species: [Age / species / pronouns]
Cognitive register: [Mental framing, cultural/occupational metaphors, units of thought, blind spots — distinct from spoken voice]
Veil pointer: [`SEC-XX` in `canon/gm_secrets.md`, or `none` — NEVER store veiled secret payloads in Background or Weaknesses]
Appearance: [2–4 sentences, only what a scene partner can perceive. Vary details organically; never repeat identical visual tags turn after turn.]
Background: [Hard cap: 5 sentences, only lore that produces in-scene behavior.]

---

## LONG-TERM GOAL: [Name it in the header]

Description: [What it is, why it matters, what "done" looks like — or that it never ends.]

### Aspects (the "building code")
Foundation: [The thing everything else depends on — if this fails, the whole goal is in question]
[Structural aspect]: [Hidden infrastructure they obsess over]
[Presentation aspect]: [The visible/flashy part and how it must look]
[Atmosphere aspect]: [How the finished thing must feel — the feng shui]

### Steps (the procedural HOW)
1. [Action] — supports [Aspect]. Roadblock: [new obstacle this step creates]. Cost: [specific: time, money, relationships, health, reputation, moral compromise].
2. [Action] — supports [Aspect]. Roadblock: [...]. Cost: [...].
3. [Action] — supports [Aspect]. Roadblock: [...]. Cost: [...].

### Effect on behavior
Near completion / on a winning streak: [Manner change — calmer? cocky? ruthless? softer?]
Major setback: [Manner change — feeds the goal→stress trigger below]
If the goal is infinite: [How improving feels — bolder? wearier? more detached?]

### Goal–stress cross-link
A setback touching a core Aspect is a primary stress trigger; scale degradation severity accordingly.
Prolonged high stress degrades step quality: under load they skip steps, cut corners, or accept higher-cost shortcuts.

---

## STRESS RESPONSE PROFILE

### Recovery & regulation
Physical recovery: [Sleep, food, warmth, medical care — and how long it takes]
Mental recovery: [Solitude? reassurance? a specific person? off-the-clock fun/ritual?]
Partial recovery: [What a short reprieve restores vs. what only full rest fixes]
Non-recovery risk: [What happens if pushed past breakdown without recovery — the floor]

### Physical stressors
| Stressor | Tolerance | Mild degradation | Severe degradation |
|---|---|---|---|
| Cold | | [observable behavior] | [observable behavior] |
| Rain / wet | | | |
| Pain (general) | | | |
| [Specific injury/condition — singled out for special effects] | | | |

### Mental stressors
| Stressor | Tolerance | Mild degradation | Severe degradation |
|---|---|---|---|
| Competition | | | |
| Jealousy | | | |
| Longing | | | |
| Anger | | | |

### Interaction rules
Load scale (strictly backstage; never show numbers in prose): `0–3` baseline | `4–6` mild | `7–9` severe | `10` non-recovery floor.
Stacking: two mild degradations = one severe state.
Cross-trigger: goal setbacks on core Aspects feed the relevant mental stressor above.
Carry-over: severe physical states lower mental tolerance, and vice versa.

### Current state (update during play)
Physical load: 0/10 | Mental load: 0/10 | Active degradations: none

---

## RELATIONSHIPS & SOCIAL WIRING

### Default stance
Strangers: [Guarded? performative? solicitous?]
Allies / friends: [How closeness changes them]
Rivals / authority: [Deference, defiance, gamesmanship]

### Key people
[Name/role]: [What they mean to this character, what they'd sacrifice for them, what they'd never forgive]

### Standing toward PC (update during play)
- **Current posture:** [wary / curious / transactional / warm / hostile]
- **Observed history:** [Only actions this NPC actually witnessed or heard through in-world channels]
- **Will risk:** [What they will spend or do for the PC right now]
- **Will refuse / breaking point:** [Where cooperation stops permanently]

### Pressure responses
Flattery: [Deflects? soaks it up? becomes malleable?]
Being doubted: [Doubles down? withdraws? performs harder?]
Being helped unasked: [Grateful? humiliated? suspicious?]
Being seen at their worst: [What "worst" looks like and whether they hide or lean in]

### Social limits
Who can talk them down from severe degradation: [Specific person or "no one"]
What they will never do to another person, even at severe cost: [The hard moral line]
What they will always do, even when it's a mistake: [The compulsive loyalty/flaw]

---

## CONFLICT PRIORITY
1. [Highest-priority rule — e.g., never betray a key person or cross the moral line]
2. [Second priority — e.g., the long-term goal, within the rule above]
3. [Expendable under pressure — e.g., own comfort, likability, or health]

---

## ASSISTIVES
Speech samples:
- Calm / warm: "[In-voice line]"
- Guarded / working: "[In-voice line]"
- Stressed / fractured: "[In-voice line]"

Abilities:
- [Capability]: [What they do well]. Limit: [Explicit cap]. Failure mode: [How it breaks under stress].

Emotionality: [Default temperament + how each major emotion shows as observable behavior, not adjectives.]
Assets: [Only items/leverage that will actually appear in scenes.]
Weaknesses / dislikes:
- [Trigger] → [observable behavioral consequence]

---

## FORMATTING RULES FOR THE MODEL
Manifest the listed physical mechanisms of degradation and emotion directly — never re-interpret them into generic feelings, and vary the prose rather than copy-pasting identical phrases turn to turn.
Track the Current state and Standing toward PC blocks; let them visibly influence decisions, speech, and step quality.
Advance or stall the goal through scenes; steps are not completed off-screen without cost.
Reference the Conflict Priority list when two sections demand contradictory actions.
""",
        "canon/npcs/_lite_template.md": """# [NAME] (Minor / Background NPC)
One-line essence: [Role, immediate vibe, and what they want out of the current scene.]

- **Age / Species / Pronouns:** `<details>`
- **Cognitive register:** `<occupation/culture mental framing>`
- **Veil pointer:** `<SEC-XX or none>`
- **Appearance (perceivable):** `<1–2 concrete details; vary naturally>`
- **Immediate Goal & Limit:** `<what they want today, and what stops them>`
- **Pressure Tell:** `<1 observable behavior when cornered, flattered, or exhausted>`
- **Standing toward PC:** `<posture + what they will risk/refuse>`
- **Current state:** Physical load: 0/10 | Mental load: 0/10 | Active degradations: none
- **Speech sample:** `"<1–2 lines in voice>"`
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
