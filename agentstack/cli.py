"""Unified CLI entrypoint for AgentStack."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Sequence

from . import __version__
from .catalog import CatalogError, build_plan, get_tool, list_tools, load_catalog
from .doctor import build_agent_prompt, run_doctor


def _print_json(data: object) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=False))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="agentstack",
        description="AgentStack — Curated open-source AI coding agent stack catalog & setup blueprint CLI.",
    )
    parser.add_argument("--version", action="version", version=f"agentstack {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List curated open-source tools by layer or search query")
    p_list.add_argument("--layer", help="Filter by layer id (workspaces, efficiency, guardrails, skills-docs)")
    p_list.add_argument("--search", help="Filter by keyword")

    p_show = sub.add_parser("show", help="Show full upstream details, license, and install guide for one tool")
    p_show.add_argument("tool_id")

    p_plan = sub.add_parser("plan", help="Generate a safe setup blueprint for a curated zero-overlap preset")
    p_plan.add_argument("--preset", default="solo-founder", help="Preset name (solo-founder, full-stack-pro, video-ops, codebase-audit)")

    p_prompt = sub.add_parser("prompt", help="Print a copy-paste setup prompt for Claude Code or Codex (plain text by default)")
    p_prompt.add_argument("--preset", default="solo-founder", help="Preset name (solo-founder, full-stack-pro, video-ops, codebase-audit)")
    p_prompt.add_argument("--skip-detected", action="store_true", help="Exclude tools already detected by `agentstack doctor`")
    p_prompt.add_argument("--json", action="store_true", dest="as_json", help="Output structured JSON instead of plain text")

    p_doc = sub.add_parser("doctor", help="Score your local AI agent setup against a preset across applicable layers (offline)")
    p_doc.add_argument("--preset", default="solo-founder", help="Preset to check (solo-founder, full-stack-pro, video-ops, codebase-audit, all)")
    sub.add_parser("presets", help="List available stack presets")
    sub.add_parser("validate", help="Validate catalog schema, unique jobs, licenses, and official GitHub URLs")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        data = load_catalog()
        if args.command == "list":
            items = list_tools(data, layer=args.layer, query=args.search)
            _print_json({"count": len(items), "tools": items})
            return 0
        if args.command == "show":
            _print_json(get_tool(data, args.tool_id))
            return 0
        if args.command == "plan":
            _print_json(build_plan(data, args.preset))
            return 0
        if args.command == "prompt":
            res = build_agent_prompt(data, args.preset, skip_detected=args.skip_detected)
            if args.as_json:
                _print_json(res)
            else:
                print(res["prompt"])
            return 0
        if args.command == "doctor":
            _print_json(run_doctor(data, preset=args.preset))
            return 0
        if args.command == "presets":
            _print_json({"presets": data["presets"]})
            return 0
        if args.command == "validate":
            _print_json({
                "valid": True,
                "layers": len(data["layers"]),
                "tools": len(data["tools"]),
                "presets": len(data["presets"]),
            })
            return 0
    except (CatalogError, json.JSONDecodeError, ValueError) as exc:
        _print_json({"error": str(exc)})
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
