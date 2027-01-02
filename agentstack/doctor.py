"""Offline profile-aware Stack Doctor & plain-text Setup Prompt generator for AgentStack.

Strictly read-only and local:
- Only checks well-known executable names via `which` and real skill directories containing `SKILL.md`.
- Never reads secrets, tokens, or network.
- Distinguishes `detected`, `not_confirmed`, and `not_applicable` (e.g. macOS-only tools on Linux/Windows).
- Transparently discloses point weights and tools maintained by the catalog author (`marcusvinicius-io`).
"""

from __future__ import annotations

from pathlib import Path
import platform
import shutil
from typing import Any, Callable

from .catalog import CatalogError, build_plan

AUTHOR_OWNER_PREFIX = "marcusvinicius-io/"
MACOS_ONLY_TOOLS = {"lidawake"}


def _has_real_skill_dir(home: Path, keyword: str) -> bool:
    """Return True only when an actual directory containing SKILL.md matches keyword."""
    kw = keyword.lower()
    for base in (home / ".claude" / "skills", home / ".codex" / "skills", home / ".agents" / "skills"):
        try:
            if not base.is_dir():
                continue
            for child in base.iterdir():
                if child.is_dir() and not child.is_symlink() and kw in child.name.lower():
                    if (child / "SKILL.md").is_file():
                        return True
        except OSError:
            continue
    return False


def _detect_tool_status(
    tool_id: str,
    *,
    which_fn: Callable[[str], str | None],
    home: Path,
    os_name: str,
    check_mac_apps: bool,
) -> tuple[str, str]:
    """Return (status, evidence) where status is 'detected', 'not_confirmed', or 'not_applicable'."""
    if tool_id in MACOS_ONLY_TOOLS and os_name != "Darwin":
        return "not_applicable", f"macOS-only tool (current OS: {os_name})"

    if tool_id == "orca":
        if which_fn("orca"):
            return "detected", "found `orca` executable on PATH"
        if (home / ".orca").is_dir():
            return "detected", "found ~/.orca directory"
        if check_mac_apps and os_name == "Darwin" and Path("/Applications/Orca.app").exists():
            return "detected", "found /Applications/Orca.app"
        return "not_confirmed", "no `orca` binary or ~/.orca folder detected"

    if tool_id == "codex-cli":
        if which_fn("codex"):
            return "detected", "found `codex` executable on PATH"
        return "not_confirmed", "no `codex` binary found on PATH"

    if tool_id == "lidawake":
        if which_fn("lid-awake"):
            return "detected", "found `lid-awake` CLI on PATH"
        if (home / ".orca" / "plugins" / "lid-awake" / "orca-plugin.json").is_file():
            return "detected", "found Orca lid-awake plugin manifest"
        return "not_confirmed", "no `lid-awake` CLI or Orca plugin detected"

    if tool_id == "caveman":
        if _has_real_skill_dir(home, "caveman"):
            return "detected", "found caveman SKILL.md folder"
        return "not_confirmed", "no caveman SKILL.md folder found in standard skill paths"

    if tool_id == "ccusage":
        if which_fn("ccusage"):
            return "detected", "found `ccusage` executable on PATH"
        return "not_confirmed", "no global `ccusage` binary (may still be run ad-hoc via npx)"

    if tool_id == "superpowers":
        if _has_real_skill_dir(home, "superpowers"):
            return "detected", "found superpowers SKILL.md folder"
        return "not_confirmed", "no superpowers SKILL.md folder detected"

    if tool_id == "spec-kit":
        if which_fn("specify"):
            return "detected", "found `specify` CLI on PATH"
        return "not_confirmed", "no `specify` CLI found on PATH"

    if tool_id == "smartbot":
        if which_fn("smartbot"):
            return "detected", "found `smartbot` CLI on PATH"
        if _has_real_skill_dir(home, "smartbot"):
            return "detected", "found smartbot SKILL.md folder"
        return "not_confirmed", "no `smartbot` CLI or SKILL.md folder detected"

    if tool_id == "clipproof":
        if which_fn("clipproof"):
            return "detected", "found `clipproof` CLI on PATH"
        if _has_real_skill_dir(home, "clipproof"):
            return "detected", "found clipproof SKILL.md folder"
        return "not_confirmed", "no `clipproof` CLI or SKILL.md folder detected"

    if tool_id == "ast-grep":
        if which_fn("ast-grep"):
            return "detected", "found `ast-grep` executable on PATH"
        return "not_confirmed", "no `ast-grep` executable found on PATH"

    if tool_id == "repomix":
        if which_fn("repomix"):
            return "detected", "found `repomix` executable on PATH"
        return "not_confirmed", "no global `repomix` binary (may still be run ad-hoc via npx)"

    if tool_id == "anthropic-skills":
        if _has_real_skill_dir(home, "anthropic"):
            return "detected", "found anthropic SKILL.md folder"
        return "not_confirmed", "not detected in standard local skill folders"

    if tool_id in {"context7", "playwright-mcp"}:
        if _has_real_skill_dir(home, tool_id):
            return "detected", f"found {tool_id} SKILL.md folder"
        return "not_confirmed", "MCP servers live in IDE/client config files (not parsed automatically)"

    return "not_confirmed", "local probe not configured for this tool"


def run_doctor(
    data: dict[str, Any],
    *,
    preset: str = "solo-founder",
    which_fn: Callable[[str], str | None] = shutil.which,
    home: Path | None = None,
    os_name: str | None = None,
    check_mac_apps: bool = True,
) -> dict[str, Any]:
    """Audit the local machine against a chosen preset (or 'all') across applicable catalog tools."""
    home_dir = home if home is not None else Path.home()
    cur_os = os_name if os_name is not None else platform.system()
    by_id = {t["id"]: t for t in data["tools"]}

    if preset == "all":
        target_ids = [t["id"] for t in data["tools"]]
    elif preset in data["presets"]:
        target_ids = list(data["presets"][preset]["tools"])
    else:
        raise CatalogError(f"unknown preset '{preset}'; valid: {sorted(data['presets']) + ['all']}")

    checks: list[dict[str, Any]] = []
    applicable_layers: set[str] = set()
    active_layers: set[str] = set()
    author_tools: list[str] = []

    for tid in target_ids:
        t = by_id[tid]
        status, evidence = _detect_tool_status(
            tid,
            which_fn=which_fn,
            home=home_dir,
            os_name=cur_os,
            check_mac_apps=check_mac_apps,
        )
        is_author_tool = t["repo"].startswith(AUTHOR_OWNER_PREFIX)
        if is_author_tool:
            author_tools.append(tid)
        if status != "not_applicable":
            applicable_layers.add(t["layer"])
        if status == "detected":
            active_layers.add(t["layer"])
        checks.append({
            "id": tid,
            "name": t["name"],
            "job": t["job"],
            "layer": t["layer"],
            "status": status,
            "evidence": evidence,
            "maintained_by_catalog_author": is_author_tool,
        })

    applicable = [c for c in checks if c["status"] != "not_applicable"]
    detected = [c for c in applicable if c["status"] == "detected"]
    not_confirmed = [c for c in applicable if c["status"] == "not_confirmed"]
    not_applicable = [c for c in checks if c["status"] == "not_applicable"]

    # Equal transparent weight per applicable tool in the selected profile
    score = int(round(100 * len(detected) / len(applicable))) if applicable else 0
    all_layers_active = bool(applicable_layers) and active_layers == applicable_layers

    if score == 0:
        tier = "Baseline — no tools from this preset were detected locally."
    elif all_layers_active and score >= 85:
        tier = f"Complete ({len(active_layers)}/{len(applicable_layers)} layers active)."
    elif len(active_layers) >= 2:
        tier = f"Partial ({len(active_layers)}/{len(applicable_layers)} applicable layers active)."
    else:
        tier = f"Early ({len(active_layers)}/{len(applicable_layers)} applicable layers active)."

    prompt_preset = "solo-founder" if preset == "all" else preset
    return {
        "preset": preset,
        "os": cur_os,
        "score": score,
        "max_score": 100,
        "scoring_method": "equal weight per applicable tool in preset; MCP/npx tools may show not_confirmed",
        "tier": tier,
        "applicable_layers": sorted(applicable_layers),
        "active_layers": sorted(active_layers),
        "detected_count": len(detected),
        "applicable_count": len(applicable),
        "author_disclosure": {
            "maintained_by_marcusvinicius_io": author_tools,
            "note": "Catalog author maintains these tools; every other entry links to independent upstream authors.",
        },
        "detected": detected,
        "not_confirmed": not_confirmed,
        "not_applicable": not_applicable,
        "next_step": f"Run `agentstack prompt --preset {prompt_preset} --skip-detected` to print a copy-paste setup prompt.",
    }


def build_agent_prompt(
    data: dict[str, Any],
    preset_name: str = "solo-founder",
    *,
    skip_detected: bool = False,
    which_fn: Callable[[str], str | None] = shutil.which,
    home: Path | None = None,
    os_name: str | None = None,
    check_mac_apps: bool = True,
) -> dict[str, Any]:
    """Generate a clean, copy-paste setup prompt referencing ONLY official GitHub repos (no raw third-party shell commands)."""
    cur_os = os_name if os_name is not None else platform.system()
    plan = build_plan(data, preset_name)
    detected_ids: set[str] = set()
    if skip_detected:
        doc = run_doctor(
            data,
            preset=preset_name,
            which_fn=which_fn,
            home=home,
            os_name=cur_os,
            check_mac_apps=check_mac_apps,
        )
        detected_ids = {c["id"] for c in doc["detected"]}

    selected_steps = [
        s
        for s in plan["steps"]
        if s["id"] not in detected_ids and not (s["id"] in MACOS_ONLY_TOOLS and cur_os != "Darwin")
    ]

    if not selected_steps:
        prompt_text = (
            f"All applicable tools in the '{plan['preset']}' preset are already detected on this {cur_os} machine. "
            "No additional setup steps are needed."
        )
    else:
        lines = [
            f"Help me review and optionally set up the '{plan['preset']}' AgentStack on {cur_os} ({len(selected_steps)} complementary open-source tools, zero overlap).",
            "",
            "Rules for you (required):",
            "1. Work through ONE tool at a time.",
            "2. Check if I already have it installed or configured (including MCP configs).",
            "3. Explain in 1 plain sentence what problem it solves and read its official upstream README/LICENSE first.",
            "4. Ask for my explicit approval before running ANY install command or editing any system/config file.",
            "5. Only use the official GitHub repositories listed below:",
            "",
        ]
        for idx, step in enumerate(selected_steps, start=1):
            lines.append(
                f"{idx}. {step['name']} — {step['job']} | {step['official_url']} (License: {step['license']})"
            )
        lines.append("")
        lines.append("Start with #1: check if it is already present on my machine and ask whether I want to install it.")
        prompt_text = "\n".join(lines)

    return {
        "preset": plan["preset"],
        "os": cur_os,
        "skipped_detected": sorted(detected_ids),
        "tool_count": len(selected_steps),
        "prompt": prompt_text,
    }
