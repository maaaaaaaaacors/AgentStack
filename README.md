<div align="center">

<h1>
  <img src="assets/agentstack-icon.png" alt="AgentStack" width="60" valign="middle" /> AgentStack
</h1>

<p>
  <a href="https://github.com/maaaaaaaaacors/AgentStack/stargazers"><img src="https://img.shields.io/github/stars/maaaaaaaaacors/AgentStack?style=flat-square&color=22d3ee&label=stars" alt="GitHub stars"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-10b981?style=flat-square" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/curated_tools-10_verified-3b82f6?style=flat-square" alt="10 verified tools">
  <img src="https://img.shields.io/badge/third_party_mirrors-0-22d3ee?style=flat-square" alt="Zero mirrors">
  <img src="https://img.shields.io/badge/python-3.9%2B-8b5cf6?style=flat-square" alt="Python 3.9+">
</p>

<h2>One clean map of the open-source AI coding agent stack.</h2>

<p>
  <strong>Curated directory + offline blueprint CLI. Zero mirrored third-party code.</strong><br/>
  Stop hunting across 40 tabs to wire Claude Code, OpenAI Codex, and Cursor together. AgentStack maps the 4 layers of a production-grade open-source agent setup—linking directly to each official upstream repository with clear author &amp; license attribution.
</p>

<table>
<tr>
<td align="center" width="25%"><h3>4 Layers</h3>from worktrees to QA<br><sub>Workspaces · Efficiency · Guardrails · Docs</sub></td>
<td align="center" width="25%"><h3>10 Tools</h3>100% official upstream links<br><sub>Orca · T3 Code · Caveman · SmartBot · ClipProof &amp; more</sub></td>
<td align="center" width="25%"><h3>3 Presets</h3>ready-to-review blueprints<br><sub><code>solo-founder</code> · <code>video-ops</code> · <code>remote-minimal</code></sub></td>
<td align="center" width="25%"><h3>0 Auto-Exec</h3>safe by design<br><sub>Prints official links &amp; hints; never runs blind scripts</sub></td>
</tr>
</table>

<p>
  <strong><a href="#the-4-layer-stack">4-Layer Map</a> · <a href="#curated-catalog">Catalog</a> · <a href="#stack-presets--cli">CLI &amp; Presets</a> · <a href="#attribution--ethics">Attribution</a> · <a href="CONTRIBUTING.md">Contribute</a></strong>
</p>

<br/>

<img src="assets/agentstack-hero.png" alt="AgentStack 3D modular 4-layer dark-glass tower representing workspaces, token savings, verification shield, and video QA" width="900" />

</div>

---

## The 4-Layer Stack

Most people install an AI coding agent and stop at Layer 1. A reliable daily setup combines four distinct layers:

<p align="center">
  <img src="assets/stack-blueprint.png" alt="The 4-Layer Open-Source AI Agent Stack blueprint" width="100%" />
</p>

---

## Curated Catalog

Every project below links straight to its **official upstream GitHub repository** with full credit to its original authors.

### Layer 1 · Workspaces &amp; Multi-Agent Orchestration
Run multiple Claude Code / Codex sessions side by side in isolated Git worktrees without stepping on each other's files.

| Project | Author | License | What It Does |
|---|---|---|---|
| **[Orca](https://github.com/stablyai/orca)** | Stably AI | MIT | Open-source AI Development Environment (ADE) to orchestrate parallel bots and 25+ CLI agents in isolated Git worktrees, with mobile companion &amp; remote servers. |
| **[T3 Code](https://github.com/pingdotgg/t3code)** | Ping Labs (`pingdotgg`) | MIT | Open-source desktop, web, and remote control plane for Claude Code, Codex, Cursor, and more using your own subscriptions. |
| **[OpenAI Codex CLI](https://github.com/openai/codex)** | OpenAI | Apache-2.0 | Official open-source terminal coding agent from OpenAI with local execution, sandboxing, and Agent Skills support. |

### Layer 2 · Token Efficiency &amp; Coding Discipline
Cut conversational fluff, save subscription limits, and keep agent diffs clean and surgical.

| Project | Author | License | What It Does |
|---|---|---|---|
| **[Caveman](https://github.com/JuliusBrussee/caveman)** | Julius Brussee | Apache-2.0 | Ultra-terse agent skill and proxy (`"why many token when few do trick"`) that cuts output token waste while keeping code, commands, and paths exact. |
| **[Superpowers](https://github.com/obra/superpowers)** | Jesse Vincent (`obra`) | MIT | Structured agentic skills framework and software development workflow covering brainstorming, planning, TDD, and verification. |
| **[Andrej Karpathy Coding Guidelines](https://github.com/multica-ai/andrej-karpathy-skills)** | Multica AI / Community | Upstream | Focused `CLAUDE.md` / skill distillation tackling common LLM coding mistakes: think first, simplicity, surgical diffs, and goal-driven checks. |

### Layer 3 · Verification, Memory &amp; Media QA Guardrails
Deterministic offline gates so your agent proves work instead of guessing—and keeps safe rollbacks.

| Project | Author | License | What It Does |
|---|---|---|---|
| **[SmartBot](https://github.com/maaaaaaaaacors/SmartBot)** | Marcus Vinicius | MIT | Zero-dependency Python CLI + 4 Agent Skills for testable JSONL memory, anti-false-green delivery verification, secret-safe impact tracing, and two-pass SHA-256 rollbacks. |
| **[ClipProof](https://github.com/maaaaaaaaacors/ClipProof)** | Marcus Vinicius | MIT | Offline FFmpeg video QA gate (`reels-9x16`, `tiktok-9x16`, `youtube-16x9`), dense timestamped contact sheets for multimodal LLMs, and 2-pass `-14 LUFS` mastering + 4 Agent Skills. |

### Layer 4 · Official Skill Packs &amp; Live Docs
First-party skill references and version-accurate documentation inside your agent's context.

| Project | Author | License | What It Does |
|---|---|---|---|
| **[Anthropic Official Skills](https://github.com/anthropics/skills)** | Anthropic | Upstream | Official public repository of Agent Skills reference implementations and templates maintained by Anthropic. |
| **[Context7](https://github.com/upstash/context7)** | Upstash | MIT | Up-to-date, version-specific library documentation fetched directly into your coding agent via MCP to prevent hallucinated APIs. |

---

## Stack Presets &amp; CLI

<table>
<tr>
<td width="46%" valign="middle">

### Explore &amp; Build Your Blueprint Safely

`agentstack` is a tiny, zero-dependency Python 3.9+ CLI that lets you filter tools by layer, inspect official upstream install hints, and generate a clean setup blueprint for 3 ready-made presets (`solo-founder`, `video-ops`, `remote-minimal`)—**without ever executing third-party install scripts behind your back**.

[Catalog JSON](agentstack/catalog.json) · [CLI source](agentstack/cli.py)

</td>
<td width="54%">
  <img src="assets/feat-cli.png" alt="agentstack plan outputting a safe 4-step solo-founder stack blueprint" width="100%" />
</td>
</tr>
</table>

### Quick Start

```bash
git clone https://github.com/maaaaaaaaacors/AgentStack.git
cd AgentStack
pip install -e .

# Browse all curated tools or filter by layer
agentstack list
agentstack list --layer guardrails

# Inspect one tool's upstream repo, license, and install hint
agentstack show orca
agentstack show caveman

# Generate a safe setup blueprint (solo-founder | video-ops | remote-minimal)
agentstack plan --preset solo-founder
agentstack plan --preset video-ops
agentstack plan --preset solo-founder --format md

# Validate catalog integrity (schema, licenses, official GitHub URLs)
agentstack validate
```

---

## Attribution &amp; Ethics

- **Zero mirrored code:** AgentStack never copies or re-hosts third-party skills or source code. Every entry points directly to the upstream author's official GitHub repository.
- **Original trademarks &amp; licenses belong to their respective owners.** Please review each project's upstream license before adopting it in commercial or personal workflows.

---

## Tests &amp; Contributing

```bash
python3 -B -m unittest discover -s tests -v
```

Know a great open-source AI agent tool that fits one of the 4 layers? See [CONTRIBUTING.md](CONTRIBUTING.md) and open a PR updating `agentstack/catalog.json`.

## License

MIT (catalog metadata &amp; CLI code) — see [LICENSE](LICENSE).
