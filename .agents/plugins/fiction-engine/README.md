# `fiction-engine` Antigravity Plugin

Reusable Layer 1 fiction & world-simulation engine designed to pair with **isolated per-story Antigravity projects** (zero precedent bleed, minimal always-on token draw).

## Contents
- `plugin.json` — Plugin manifest
- `rules/AGENTS.md` — Layer 1 universal fiction baseline & Gemini anti-slop calibration
- `hooks.json` + `scripts/turn_tracker.py` — `PreInvocation` hook that tracks turns and watches `<story>/canon/clocks.json` (silently no-ops outside folders with `canon/`)
- `scripts/init_story.py` — One-command scaffolder for brand-new isolated story workspaces
- `scripts/prose_linter.py` — Flags DeepSeek stock filler, Gemini tics, and erotica clichés
- `scripts/resolve.py` — Optional unbiased 2d6 middle-weighted adjudicator
- `skills/` — Progressive-disclosure skills:
  - `prose-engine`
  - `world-engine` (+ `references/subagent-patterns.md`)
  - `intimate-scenes`
  - `world-audit`
  - `story-init`

## Installing Globally on Your Machine
Copy this directory into Antigravity's global plugins folder so every story project inherits it automatically:

```bash
mkdir -p ~/.gemini/config/plugins
cp -r /path/to/fiction-engine ~/.gemini/config/plugins/fiction-engine
```

### Toggling Off for Non-Fiction Work
In Antigravity Settings → **Plugins**, toggle `fiction-engine` off, or add to `~/.gemini/config/config.json`:

```json
{
  "plugins": {
    "fiction-engine": { "enabled": false }
  }
}
```

*(Note: Even when enabled, `turn_tracker.py` silently no-ops in any project that does not have a `canon/` directory.)*

## Starting a New Isolated Story Project
1. Create a fresh folder/repo for the story (e.g. `~/stories/first-lander/`) and open it as its own Project in Antigravity.
2. Run:
   ```bash
   python3 ~/.gemini/config/plugins/fiction-engine/scripts/init_story.py --target . --title "First Lander"
   ```
   (Or simply ask the agent: *"Initialize a new story workspace here"* to invoke `story-init`.)
3. Fill in the lean Layer 2 setting `GEMINI.md` (~1–2 KB) and optionally add setting-only lore skills under `.agents/skills/<setting-lore>/`.
