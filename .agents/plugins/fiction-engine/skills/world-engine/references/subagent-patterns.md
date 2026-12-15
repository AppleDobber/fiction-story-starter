# Subagent Patterns for World Simulation

Use Antigravity's `invoke_subagent` to keep adjudication, faction reasoning, and continuity auditing strictly isolated from prose-writing momentum.

## 1. Cold Adjudicator (Anti-Protagonist-Bias Check)
Use before drafting high-stakes, contested, or potentially lethal turns.
- **Type:** `research` (read-only) — Model: `inherit`
- **Prompt pattern:**
  > Read `canon/state.md`, `canon/clocks.json`, `canon/knowledge.md`, and relevant `canon/npcs/` files. The PC attempts: `<declared intent>`. Do NOT write prose. Return a terse 5-line adjudication memo:
  > 1. Key situational factors (for/against)
  > 2. Outcome band (clean success / success with cost / mixed / failure with foothold / clean failure)
  > 3. Concrete physical & social consequences
  > 4. Which off-screen clock or NPC project advances this turn
  > 5. Whether a lethal signal-stack warning is triggered

## 2. Epistemically Isolated Faction / NPC Strategist
Use between scenes or when an off-screen rival/institution decides its next move without metagaming.
- **Type:** `research` (read-only) — Model: `inherit`
- **Prompt pattern:**
  > Read ONLY `canon/institutions.md`, `canon/npcs/<target>.md`, and the entries in `canon/knowledge.md` attributed to `<faction/NPC>`. Do NOT read `canon/gm_secrets.md` unless `<faction/NPC>` owns that secret, and do NOT read other factions' private notes. Based solely on what `<faction/NPC>` knows and believes right now, return their next concrete action, resource spent, and expected timeline.

## 3. Continuity & Veil Auditor (Every ~10 Turns)
Use periodically to catch drift without polluting the main play context.
- **Type:** `research` (read-only) — Model: `inherit`
- **Prompt pattern:**
  > Compare the recent scenes in `sessions/` against `canon/state.md`, `canon/knowledge.md`, `canon/npcs/`, and `canon/gm_secrets.md`. Flag:
  > 1. Vanished injuries, objects, or positional impossibilities
  > 2. Any NPC acting on information not justified in `canon/knowledge.md`
  > 3. Any veiled payload from `canon/gm_secrets.md` that leaked prematurely
  > 4. Queued consequences in `canon/ledger.md` overdue to land

## 4. Blind Reader Veil Test
Use on a drafted chapter to test whether concealment feels tense without giving away the secret.
- **Type:** `research` (read-only) — Model: `flash`
- **Prompt pattern:**
  > Read ONLY `sessions/<chapter>.md` (do NOT read `canon/`). Report: which characters seem to be hiding something, what specific tells signaled it, and what you guess they are hiding.
