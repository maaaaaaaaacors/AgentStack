<div align="center">

<h1>
  <img src="assets/agentstack-icon.png" alt="AgentStack" width="52" valign="middle" /> AgentStack
</h1>

<h3>14 zero-overlap open-source tools for Claude Code &amp; Codex — plus a local checkup and 1-paste setup prompt.</h3>

<p>
  <a href="GUIA-PT-BR.md"><strong>🇧🇷 Ler e copiar prompt em Português (Celular &amp; PC)</strong></a> ·
  <a href="#copy-paste-setup-prompt-works-on-mobile">Copy-Paste Prompt</a> ·
  <a href="#curated-catalog-14-zero-overlap-tools">Catalog (14)</a> ·
  <a href="#optional-local-doctor--cli">Local CLI</a> ·
  <a href="LICENSE">MIT License</a>
</p>

<img src="assets/agentstack-layers.gif" alt="Three-step visual overview of AgentStack: check your preset, view 14 zero-overlap tools across 4 layers, and copy a plain-text setup prompt" width="880" />

</div>

---

## Copy-Paste Setup Prompt (Works on Mobile)

Want to upgrade Claude Code or Codex **without running random scripts or installing duplicate tools**? Copy this plain-text prompt (`solo-founder` preset) right now — your AI explains one tool at a time, checks what you already have, reads the official upstream README/LICENSE, and asks approval before running anything:

```text
Help me review and optionally set up the 'solo-founder' AgentStack (complementary open-source tools, zero overlap).

Rules for you (required):
1. Work through ONE tool at a time.
2. Check if I already have it installed or configured (including MCP configs).
3. Explain in 1 plain sentence what problem it solves and read its official upstream README/LICENSE first.
4. Ask for my explicit approval before running ANY install command or editing any system/config file.
5. Only use the official GitHub repositories listed below:

1. Orca — Multi-Agent Workspace | https://github.com/stablyai/orca (License: MIT)
2. LidAwake (macOS only) — Lid-Closed macOS Runtime | https://github.com/marcusvinicius-io/LidAwake (License: MIT)
3. Caveman — Output Token Compression | https://github.com/JuliusBrussee/caveman (License: Apache-2.0)
4. ccusage — Token & Cost Analytics | https://github.com/ccusage/ccusage (License: MIT)
5. SmartBot — Delivery Gate & SHA-256 Rollback | https://github.com/marcusvinicius-io/SmartBot (License: MIT)
6. Context7 — Live Library Docs MCP | https://github.com/upstash/context7 (License: MIT)

Start with #1: check if it is already present on my machine and ask whether I want to install it.
```

> **Author disclosure:** `SmartBot`, `ClipProof`, and `LidAwake` are maintained by the author of this catalog (`marcusvinicius-io`). Every other entry links directly to its independent upstream authors and official GitHub repository — zero mirrored code.

---

## Curated Catalog (14 Zero-Overlap Tools)

Every tool owns **one unique job** (enforced automatically by `agentstack validate` alongside URL/repo match and non-empty licenses).

### Layer 1 · Workspace, Agent Engine &amp; macOS Runtime

| Project | Unique Job | Author | License | What It Does |
|---|---|---|---|---|
| **[Orca](https://github.com/stablyai/orca)** | Multi-Agent Workspace | Stably AI | MIT | Open-source AI Development Environment (ADE) for parallel bots &amp; 25+ CLI agents in isolated Git worktrees. |
| **[OpenAI Codex CLI](https://github.com/openai/codex)** | Terminal Coding Agent | OpenAI | Apache-2.0 | Official open-source terminal coding agent from OpenAI with local execution, sandboxing, and Agent Skills. |
| **[LidAwake](https://github.com/marcusvinicius-io/LidAwake)** | Lid-Closed macOS Runtime | Marcus Vinicius | MIT | macOS Orca plugin + CLI to toggle `pmset disablesleep` cleanly (Password &amp; optional Touch ID, zero `sudoers` hacks). |

### Layer 2 · Token Savings, Cost Visibility &amp; Engineering Discipline

| Project | Unique Job | Author | License | What It Does |
|---|---|---|---|---|
| **[Caveman](https://github.com/JuliusBrussee/caveman)** | Output Token Compression | Julius Brussee | Apache-2.0 | Ultra-terse agent skill and local proxy cutting verbose output while keeping code, commands, and paths exact. |
| **[ccusage](https://github.com/ccusage/ccusage)** | Token &amp; Cost Analytics | ccusage Maintainers | MIT | Fast local CLI reading Claude Code &amp; Codex JSONL logs to track daily token burn and cost. |
| **[Superpowers](https://github.com/obra/superpowers)** | TDD &amp; Workflow Skills | Jesse Vincent (`obra`) | MIT | Structured agentic skills framework covering brainstorming, planning, TDD, and verification. |
| **[GitHub Spec Kit](https://github.com/github/spec-kit)** | Spec-Driven Development | GitHub | MIT | Official GitHub toolkit turning written specifications into structured implementation plans and tasks. |

### Layer 3 · Verification, AST Search, Context Packing &amp; Video QA

| Project | Unique Job | Author | License | What It Does |
|---|---|---|---|---|
| **[SmartBot](https://github.com/marcusvinicius-io/SmartBot)** | Delivery Gate &amp; SHA-256 Rollback | Marcus Vinicius | MIT | Offline Python CLI + 4 Agent Skills for contract verification, versioned JSONL lessons, impact scanning, and non-destructive SHA-256 rollbacks. |
| **[ClipProof](https://github.com/marcusvinicius-io/ClipProof)** | Offline Video QA &amp; Mastering | Marcus Vinicius | MIT | Offline FFmpeg video QA gate, dense timestamped contact sheets, and 2-pass `-14 LUFS` mastering + 4 Agent Skills. |
| **[ast-grep](https://github.com/ast-grep/ast-grep)** | AST Structural Search &amp; Refactor | ast-grep Contributors | MIT | Fast Rust CLI for syntax-aware AST search, linting, and structural rewrites across 20+ languages. |
| **[Repomix](https://github.com/yamadashy/repomix)** | Codebase Context Packer | Kazuki Yamada (`yamadashy`) | MIT | Packs a repository into an AI-ready single file with token counts, `.gitignore` awareness, and secret filtering. |

### Layer 4 · Official Skills, Live Docs &amp; Browser MCP

| Project | Unique Job | Author | License | What It Does |
|---|---|---|---|---|
| **[Anthropic Official Skills](https://github.com/anthropics/skills)** | Official Skill Reference Pack | Anthropic | Apache-2.0 (see per-skill LICENSE in upstream repo) | Official public repository of Agent Skills reference implementations and templates maintained by Anthropic. |
| **[Context7](https://github.com/upstash/context7)** | Live Library Docs MCP | Upstash | MIT | Up-to-date, version-specific library documentation fetched directly via MCP. |
| **[Playwright MCP](https://github.com/microsoft/playwright-mcp)** | Browser Automation &amp; Testing MCP | Microsoft | Apache-2.0 | Official Microsoft MCP server for deterministic browser control and UI checks via accessibility snapshots. |

### Prefer Lightweight Alternatives? (Pick One, Never Both)

| Instead of... | Swap for... | Why |
|---|---|---|
| **Orca** (`stablyai/orca`) | **[T3 Code](https://github.com/pingdotgg/t3code)** (MIT) | Lightweight web/desktop remote control plane over a full ADE. |
| **Superpowers / Spec Kit** | **[Andrej Karpathy Coding Guidelines](https://github.com/multica-ai/andrej-karpathy-skills)** | Single zero-setup `CLAUDE.md` file enforcing think-first, surgical diffs &amp; simplicity. |

---

## Optional Local Doctor &amp; CLI

On your computer (Python 3.9+, zero dependencies), run `agentstack doctor` to inspect your local environment against any preset (`solo-founder`, `full-stack-pro`, `video-ops`, `codebase-audit`, or `all`):
- **Honest states:** reports `detected`, `not_confirmed` (e.g., MCP servers configured inside an IDE or ad-hoc `npx` tools), or `not_applicable` (e.g., macOS-only `LidAwake` is excluded from your score on Linux/Windows).
- **Equal transparent weights** per applicable tool, real `SKILL.md` directory verification (ignores empty files), and explicit author disclosure.
- **`agentstack prompt --skip-detected`** prints pure plain text omitting tools already detected locally — zero escaped JSON, zero raw third-party install commands embedded in the prompt.

```bash
git clone https://github.com/marcusvinicius-io/AgentStack.git
cd AgentStack
pip install -e .

# 1. Local preset checkup (offline, read-only)
agentstack doctor --preset solo-founder

# 2. Print a clean plain-text setup prompt skipping already-detected tools
agentstack prompt --preset solo-founder --skip-detected

# 3. Explore tools or validate catalog integrity
agentstack list --layer guardrails
agentstack show playwright-mcp
agentstack validate
```

<details>
<summary>For developers: full 4-layer diagram, prompt preview &amp; live CLI demo</summary>

<p align="center">
  <img src="assets/stack-blueprint.png" alt="Full 4-layer AgentStack blueprint diagram with 14 zero-overlap tools" width="100%" />
</p>

<p align="center">
  <img src="assets/feat-cli.png" alt="Plain-text output preview of agentstack prompt --preset solo-founder" width="100%" />
</p>

<p align="center">
  <img src="assets/agentstack-demo.gif" alt="Live terminal output of agentstack doctor and agentstack prompt" width="860" />
</p>

</details>

---

## Tests &amp; Contributing

```bash
python3 -B -m unittest discover -s tests -v
```

Tested on Python 3.9–3.14 (catalog schema integrity, unique jobs, strict skill-directory detection, OS awareness, and plain-text prompt output). See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT (catalog metadata &amp; CLI code) — see [LICENSE](LICENSE).
