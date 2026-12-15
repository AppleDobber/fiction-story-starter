# Fiction Story Starter (1-Click Antigravity Template)

A zero-setup starter template for writing and running deep, consequence-driven adult psychological speculative fiction in **Google Antigravity** (Web, App, CLI, or IDE).

Everything—Layer 1 prose & world-simulation rules, modular progressive-disclosure skills, automated turn/clock hooks, prose slop linter, and file-backed `canon/` templates—is pre-wired to **auto-load on Turn 0** with zero setup commands.

---

## Quick Start (Antigravity Web — 30 Seconds)

1. Click the green **"Use this template"** button at the top of this page → **"Create a new repository"** (pick **Private** for your own story, e.g., `story-my-world`).
2. In **Google Antigravity**, create a new **Project** and attach **only** that new repository.
3. Open a conversation and paste your premise:
   > *"Help me fill out `GEMINI.md` and seed `canon/` for my story: [describe your setting, tone, and protagonist]. Then open Turn 1 mid-motion."*
4. **Saving progress between chats:** Whenever you finish a session (or every ~15–20 turns before opening a fresh, low-token conversation for the next arc), tell the agent:
   > *"Run `world-audit`, sync `canon/`, commit `canon/` and `sessions/`, and push to GitHub."*

---

## What's Inside

```text
.
├── GEMINI.md                     # Layer 2: YOUR story's setting rules (~1-2 KB)
├── canon/                        # Authoritative world state (replaces drifting chat memory)
│   ├── state.md                  # Positions, injuries, inventory, timestamps, lethal signal stack
│   ├── clocks.json               # Countdown clocks monitored automatically by turn_tracker.py
│   ├── knowledge.md              # Epistemic ledger (who knows what & how they learned it)
│   ├── institutions.md           # Factions, goals, calendars, current pressure
│   ├── ledger.md                 # Delayed consequences, debts, grudges, promises
│   ├── gm_secrets.md             # Veiled payloads & observable tells (strictly separated)
│   └── npcs/_template.md         # Structured NPC dossier (drives, cognitive register, standing)
├── sessions/                     # Rendered scenes and chapter logs
└── .agents/plugins/fiction-engine/
    ├── rules/AGENTS.md           # Layer 1: Universal realism, epistemic discipline & anti-slop
    ├── hooks.json                # PreInvocation hook: 10-turn audit & urgent clock alerts
    ├── scripts/                  # turn_tracker.py, prose_linter.py, resolve.py, init_story.py
    └── skills/                   # On-demand skills:
        ├── prose-engine/         # Close-third psychological prose + overlapping ensemble dialogue
        ├── world-engine/         # File-backed two-phase resolution + subagent patterns
        ├── intimate-scenes/      # Grounded consensual adult intimacy protocol
        ├── world-audit/          # 10-turn continuity, Veil & linter reconciliation
        └── story-init/           # Scaffolder for additional story workspaces
```

---

## Useful Plain-English Commands During Play

| What you want | What to say in OOC |
| :--- | :--- |
| **Unbiased high-stakes ruling** | *"Use a Cold Adjudicator subagent (or `resolve.py`) before resolving this move."* |
| **Off-screen faction scheming (no metagaming)** | *"Run an isolated faction turn for `<Faction>` reading only what they know."* |
| **Check if a secret leaked too early** | *"Run a Blind Reader Veil test on `sessions/<file>.md`."* |
| **Check prose for LLM slop / tics** | *"Run `prose_linter.py` on `sessions/`."* |
| **Sync state & start a fresh low-token chat** | *"Run `world-audit`, commit `canon/` and `sessions/`, and push."* |
| **Fork a "what-if" timeline** | *"Create a Git branch `what-if-<event>` before we play this scene."* |

---

## Customizing the Prose Voice to Your Own Taste

The bundled `prose-engine` is calibrated out of the box for rolling, comma-braided psychological prose paired with lively overlapping ensemble dialogue and minimal em-dash spam. To tune it to **your** own voice:
1. Edit `.agents/plugins/fiction-engine/skills/prose-engine/SKILL.md` (swap the literary touchstones and rhythm targets under *Gear A* and *Gear B*).
2. Replace the four short setting-neutral excerpts in `.agents/plugins/fiction-engine/skills/prose-engine/examples/style_anchors.md` with your own cadence samples (keep them anonymized and setting-neutral to prevent bleed).
3. Adjust any banned phrases or repetition crutches in `.agents/plugins/fiction-engine/scripts/prose_linter.py`.
