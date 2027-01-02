"""Catalog loader, validator, search, and setup blueprint generator for AgentStack.

Strictly read-only and offline: never downloads or executes third-party code
automatically. Credits every upstream author and prints official upstream links
and commands for explicit user review.
"""

from __future__ import annotations

import json
from pathlib import Path
import re
from typing import Any

CATALOG_PATH = Path(__file__).resolve().parent / "catalog.json"
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,40}$")
HTTPS_RE = re.compile(r"^https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


class CatalogError(ValueError):
    """Raised when the catalog schema or query input is invalid."""


def load_catalog(path: Path = CATALOG_PATH) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    validate_catalog(data)
    return data


def validate_catalog(data: Any) -> dict[str, Any]:
    if type(data) is not dict:
        raise CatalogError("catalog root must be a JSON object")
    for req_key in ("schema_version", "layers", "presets", "tools"):
        if req_key not in data:
            raise CatalogError(f"missing top-level key: {req_key}")

    layer_ids: set[str] = set()
    for layer in data["layers"]:
        if type(layer) is not dict or not {"id", "name", "summary"} <= set(layer):
            raise CatalogError("invalid layer entry")
        lid = layer["id"]
        if not isinstance(lid, str) or not ID_RE.fullmatch(lid) or lid in layer_ids:
            raise CatalogError(f"invalid or duplicate layer id: {lid}")
        layer_ids.add(lid)

    tool_ids: set[str] = set()
    tool_jobs: set[str] = set()
    required_tool_keys = {"id", "name", "job", "layer", "author", "repo", "url", "license", "supports", "summary", "install_hint"}
    for tool in data["tools"]:
        if type(tool) is not dict or not required_tool_keys <= set(tool):
            raise CatalogError(f"tool missing required fields: {tool.get('id') if isinstance(tool, dict) else tool}")
        tid = tool["id"]
        if not isinstance(tid, str) or not ID_RE.fullmatch(tid) or tid in tool_ids:
            raise CatalogError(f"invalid or duplicate tool id: {tid}")
        job = tool["job"]
        if not isinstance(job, str) or not job.strip() or job.strip().lower() in tool_jobs:
            raise CatalogError(f"tool '{tid}' must define a unique non-overlapping job")
        if tool["layer"] not in layer_ids:
            raise CatalogError(f"tool '{tid}' references unknown layer '{tool['layer']}'")
        if not isinstance(tool["url"], str) or not HTTPS_RE.fullmatch(tool["url"]):
            raise CatalogError(f"tool '{tid}' must point to an official https://github.com/owner/repo URL")
        if not isinstance(tool["repo"], str) or tool["url"] != f"https://github.com/{tool['repo']}":
            raise CatalogError(f"tool '{tid}' repo '{tool.get('repo')}' must match url '{tool['url']}'")
        if not isinstance(tool["license"], str) or not tool["license"].strip():
            raise CatalogError(f"tool '{tid}' must specify a non-empty license")
        if not isinstance(tool["supports"], list) or not tool["supports"]:
            raise CatalogError(f"tool '{tid}' supports must be a non-empty list")
        tool_ids.add(tid)
        tool_jobs.add(job.strip().lower())

    for pname, preset in data["presets"].items():
        if not isinstance(pname, str) or not ID_RE.fullmatch(pname):
            raise CatalogError(f"invalid preset name: {pname}")
        if type(preset) is not dict or not {"description", "tools"} <= set(preset):
            raise CatalogError(f"preset '{pname}' missing description/tools")
        if type(preset["tools"]) is not list or not preset["tools"]:
            raise CatalogError(f"preset '{pname}' tools must be a non-empty list")
        if len(preset["tools"]) != len(set(preset["tools"])):
            raise CatalogError(f"preset '{pname}' contains duplicate tools")
        for tid in preset["tools"]:
            if tid not in tool_ids:
                raise CatalogError(f"preset '{pname}' references unknown tool '{tid}'")

    return data


def list_tools(data: dict[str, Any], layer: str | None = None, query: str | None = None) -> list[dict[str, Any]]:
    tools = list(data["tools"])
    if layer:
        valid_layers = {l["id"] for l in data["layers"]}
        if layer not in valid_layers:
            raise CatalogError(f"unknown layer '{layer}'; valid: {sorted(valid_layers)}")
        tools = [t for t in tools if t["layer"] == layer]
    if query:
        q = query.strip().lower()
        tools = [
            t for t in tools
            if q in f"{t['id']} {t['name']} {t['author']} {t['summary']} {' '.join(t['supports'])}".lower()
        ]
    return tools


def get_tool(data: dict[str, Any], tool_id: str) -> dict[str, Any]:
    for t in data["tools"]:
        if t["id"] == tool_id:
            return t
    raise CatalogError(f"unknown tool '{tool_id}'")


def build_plan(data: dict[str, Any], preset_name: str) -> dict[str, Any]:
    presets = data["presets"]
    if preset_name not in presets:
        raise CatalogError(f"unknown preset '{preset_name}'; valid: {sorted(presets)}")
    preset = presets[preset_name]
    by_id = {t["id"]: t for t in data["tools"]}
    steps = []
    for idx, tid in enumerate(preset["tools"], start=1):
        t = by_id[tid]
        steps.append({
            "step": idx,
            "id": t["id"],
            "name": t["name"],
            "job": t["job"],
            "author": t["author"],
            "license": t["license"],
            "official_url": t["url"],
            "install_hint": t["install_hint"],
        })
    return {
        "preset": preset_name,
        "description": preset["description"],
        "note": "Review every upstream repository and license before installing. AgentStack never runs remote installers automatically.",
        "steps": steps,
    }
