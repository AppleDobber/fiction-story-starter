#!/usr/bin/env python3
"""Antigravity PreInvocation hook for the fiction-engine plugin.

Portable across story projects: locates the active workspace's canon/ directory
from stdin `cwd` or `workspacePaths`. Silently no-ops (`{}`) outside story
projects that lack a canon/ directory so non-fiction projects are unaffected.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any

AUDIT_CADENCE = 10
HIGH_LOAD_THRESHOLD = 7
STATE_LINE_RE = re.compile(
    r"Physical load:\s*(\d+)\s*/\s*10\s*\|\s*Mental load:\s*(\d+)\s*/\s*10\s*\|\s*Active degradations:\s*(.+)",
    re.I,
)


def _emit(payload: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(payload))
    sys.stdout.flush()


def _load_json(path: Path, default: Any) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def _save_json(path: Path, data: Any) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    except Exception:
        pass


def _find_canon_dir(cwd: str, workspace_paths: list[str]) -> Path | None:
    candidates: list[Path] = []
    if cwd:
        candidates.append(Path(cwd) / "canon")
    for wp in workspace_paths:
        if wp:
            candidates.append(Path(wp) / "canon")
    for candidate in candidates:
        if candidate.is_dir():
            return candidate
    return None


def _scan_npc_loads(canon_dir: Path) -> list[str]:
    npcs_dir = canon_dir / "npcs"
    if not npcs_dir.is_dir():
        return []
    alerts: list[str] = []
    for path in sorted(npcs_dir.glob("*.md")):
        if path.name.startswith("_"):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except Exception:
            continue
        match = STATE_LINE_RE.search(text)
        if not match:
            continue
        phys = int(match.group(1))
        ment = int(match.group(2))
        degs = match.group(3).strip().strip("`")
        has_deg = bool(degs) and degs.lower() not in {"none", "none.", "n/a", "[none / list]"}
        if phys >= HIGH_LOAD_THRESHOLD or ment >= HIGH_LOAD_THRESHOLD or has_deg:
            label = path.stem.replace("_", " ").replace("-", " ").title()
            parts: list[str] = []
            if phys >= HIGH_LOAD_THRESHOLD:
                parts.append(f"Phys {phys}/10")
            if ment >= HIGH_LOAD_THRESHOLD:
                parts.append(f"Ment {ment}/10")
            if has_deg:
                parts.append(f"Active: {degs}")
            alerts.append(f"{label} ({', '.join(parts)})")
    return alerts


def main() -> None:
    raw = sys.stdin.read().strip()
    if not raw:
        _emit({})
        return

    try:
        event = json.loads(raw)
    except Exception:
        _emit({})
        return

    # Gate on first model call of each user turn to prevent duplicate injections
    # across multi-tool turns.
    if event.get("invocationNum", 0) != 0:
        _emit({})
        return

    cwd = str(event.get("cwd") or "")
    workspace_paths = event.get("workspacePaths") or []
    if not isinstance(workspace_paths, list):
        workspace_paths = []

    canon_dir = _find_canon_dir(cwd, [str(p) for p in workspace_paths])
    if canon_dir is None:
        # Not an initialized story workspace — fail quiet with zero side effects.
        _emit({})
        return

    conv_id = str(event.get("conversationId") or "default")
    artifact_dir = str(event.get("artifactDirectoryPath") or "")
    plugin_data = os.environ.get("PLUGIN_DATA", "")

    if artifact_dir:
        state_path = Path(artifact_dir) / "scratch" / ".fiction_turn_state.json"
    elif plugin_data:
        state_path = Path(plugin_data) / "turn_state.json"
    else:
        state_path = canon_dir / ".turn_state.json"

    state = _load_json(state_path, {})
    if not isinstance(state, dict):
        state = {}

    conv_state = state.get(conv_id, {})
    if not isinstance(conv_state, dict):
        conv_state = {}

    turn_count = int(conv_state.get("turnCount", 0)) + 1
    conv_state["turnCount"] = turn_count
    state[conv_id] = conv_state
    _save_json(state_path, state)

    notices: list[str] = []

    # 1. Check active clocks in <story>/canon/clocks.json
    clocks_path = canon_dir / "clocks.json"
    if clocks_path.is_file():
        clocks_data = _load_json(clocks_path, {})
        clocks = clocks_data.get("clocks", []) if isinstance(clocks_data, dict) else []
        zero_clocks: list[str] = []
        imminent_clocks: list[str] = []
        for clock in clocks:
            if not isinstance(clock, dict) or not clock.get("active", True):
                continue
            try:
                val = int(clock.get("current", 99))
            except (TypeError, ValueError):
                continue
            name = str(clock.get("name") or clock.get("id") or "unnamed")
            if val <= 0:
                at_zero = str(clock.get("at_zero") or "trigger scheduled event")
                zero_clocks.append(f"{name} (0 — {at_zero})")
            elif val == 1:
                imminent_clocks.append(f"{name} (1 remaining)")

        if zero_clocks:
            notices.append(
                "CLOCKS AT ZERO (resolve or queue consequence now, keep veiled from OOC): "
                + "; ".join(zero_clocks)
            )
        if imminent_clocks:
            notices.append("IMMINENT CLOCKS: " + "; ".join(imminent_clocks))

    # 2. Check high NPC stress loads or active degradations in <story>/canon/npcs/*.md
    npc_alerts = _scan_npc_loads(canon_dir)
    if npc_alerts:
        notices.append(
            "NPC DEGRADED / HIGH LOAD (apply behavioral effects backstage, never print numbers): "
            + "; ".join(npc_alerts)
        )

    # 3. Periodic 10-turn canon audit trigger
    if turn_count > 0 and turn_count % AUDIT_CADENCE == 0:
        notices.append(
            f"TURN {turn_count} AUDIT DUE: Activate the `world-audit` skill and reconcile "
            "canon/ files (state.md, clocks.json, knowledge.md, npcs/, ledger.md, gm_secrets.md)."
        )

    if not notices:
        _emit({})
        return

    _emit(
        {
            "injectSteps": [
                {
                    "systemMessage": {
                        "systemMessage": "[Fiction Engine Hook] " + " | ".join(notices)
                    }
                }
            ],
            "terminationBehavior": "",
        }
    )


if __name__ == "__main__":
    main()
