---
name: story-init
description: >-
  Scaffold a brand-new, isolated story project workspace with a Layer 2 setting GEMINI.md,
  clean canon/ templates, and sessions/ directory. Activate when initializing a new story or
  setting folder under the fiction-engine plugin.
---

# Story Project Initializer

Use this skill when starting a new isolated story project so its setting rules, lore, and `canon/` stay completely separated from every other world.

## Steps
1. **Run the bundled scaffolder** [init_story.py](../../scripts/init_story.py) against the target story directory (defaults to the current working directory):
   ```bash
   python3 <plugin_dir>/scripts/init_story.py --target <story_dir> --title "<Story Title>"
   ```
   The script is non-destructive by default (it will not overwrite existing files unless `--force` is passed).
2. **Populate Layer 2 (`<story_dir>/GEMINI.md`)** with *only* this setting's specifics:
   - Material/speculative physics and constraints
   - Dominant cultural/cognitive registers and local vocabulary
   - Institutional/faction landscape and baseline threats
   - Keep it lean (~1–2 KB); Layer 1 prose and simulation rules already come from the `fiction-engine` plugin.
3. **Optional setting-only lore pack:** If the setting has bulky reference material (e.g., containment logs, genetic tables, magitech schematics), create `<story_dir>/.agents/skills/<setting-lore>/SKILL.md` with `references/` so it loads on demand and never bleeds into other story projects.
4. **Seed NPCs by tier:** Use `canon/npcs/_template.md` (full behavioral goal/stress/wiring card) for major recurring cast, and `canon/npcs/_lite_template.md` for minor or single-scene NPCs so ensemble context stays sharp. Keep veiled payloads strictly in `canon/gm_secrets.md` (referenced via `Veil pointer`).
5. **Verify readiness:** Confirm `canon/clocks.json` is valid JSON and `canon/state.md` exists before seeding Turn 1 via `world-engine`.
