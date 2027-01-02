<div align="center">

<br />

<img src="assets/agentstack-icon.png" alt="AgentStack Icon" width="92" />

<h1>AgentStack</h1>

<h3>14 open-source tools for Claude Code &amp; Codex. Zero overlap.</h3>

<p>
  Stop installing duplicate tools or running random install scripts.<br />
  4 clean layers of official GitHub repos — plus a <strong>1-paste mobile setup prompt</strong> and a read-only local <code>doctor</code>.
</p>

<p>
  <a href="#copy-paste-setup-prompt">
    <img src="https://img.shields.io/badge/Copy_Setup_Prompt-Works_on_Mobile-0a84ff?style=for-the-badge" alt="Copy Setup Prompt" />
  </a>
  &nbsp;
  <a href="#curated-catalog">
    <img src="https://img.shields.io/badge/Explore_Catalog-14_Tools-10b981?style=for-the-badge" alt="Explore 14 Tools" />
  </a>
  &nbsp;
  <a href="GUIA-PT-BR.md">
    <img src="https://img.shields.io/badge/Português-Guia_BR-1f2937?style=for-the-badge" alt="Guia em Português" />
  </a>
</p>

<p>
  <sub>14 Official Upstream Repos &nbsp;·&nbsp; Zero Mirrored Code &nbsp;·&nbsp; Read-Only Local CLI &nbsp;·&nbsp; MIT License</sub>
</p>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.png">
  <img src="assets/hero-light.png" alt="AgentStack 14 zero-overlap open-source tools across 4 layers in Light and Dark themes" width="100%" />
</picture>

</div>

<br />

---

<div align="center">

<h2 id="see-it-in-action">Pick a preset. Check locally. Install one tool at a time.</h2>

<p>
  Every tool owns <strong>one unique job</strong> (enforced automatically by <code>agentstack validate</code>),<br />
  and every prompt tells your AI to read the official upstream README/LICENSE and ask before changing anything.
</p>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/agentstack-live-dark.gif">
  <source media="(prefers-color-scheme: light)" srcset="assets/agentstack-live-light.gif">
  <img src="assets/agentstack-live-light.gif" alt="Walkthrough of AgentStack presets, read-only doctor checkup, plain-text setup prompt, and 14-tool validation" width="900" />
</picture>

<p>
  <sub>Illustrative walkthrough of AgentStack presets, <code>agentstack doctor</code>, <code>agentstack prompt --skip-detected</code>, and <code>agentstack validate</code>.</sub>
</p>

</div>

<br />

---

<div align="center">

<h2 id="copy-paste-setup-prompt">1-Paste Setup Prompt (Works on Mobile)</h2>

<p>Copy this plain-text <code>solo-founder</code> prompt into Claude Code or Codex right now — zero sketchy scripts:</p>

</div>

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

> [!NOTE]
> **Author disclosure:** `SmartBot`, `ClipProof`, and `LidAwake` are maintained by the author of this catalog (`marcusvinicius-io`). Every other entry links directly to its independent upstream authors and official GitHub repository — zero mirrored code.

<br />

---

<div align="center">

<h2>How AgentStack Works</h2>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/modes-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/modes-light.png">
  <img src="assets/modes-light.png" alt="AgentStack 1-paste prompt, read-only local doctor, and validated 14-tool catalog in Light and Dark themes" width="100%" />
</picture>

</div>

<br />

---

<h2 id="curated-catalog">Curated Catalog (14 Zero-Overlap Tools)</h2>

### Layer 1 · Workspace, Agent Engine &amp; macOS Runtime

| Project | Unique Job | Author | License | What It Does |
|---|---|---|---|---|
| **[Orca](https://github.com/stablyai/orca)** | Multi-Agent Workspace | Stably AI | MIT | Open-source AI Development Environment (ADE) for parallel bots &amp; 25+ CLI agents in isolated Git worktrees. |
| **[OpenAI Codex CLI](https://github.com/openai/codex)** | Terminal Coding Agent | OpenAI | Apache-2.0 | Official open-source terminal coding agent from OpenAI with local execution, sandboxing, and Agent Skills. |
| **[LidAwake](https://github.com/marcusvinicius-io/LidAwake)** | Lid-Closed macOS Runtime | Marcus Vinicius | MIT | Native macOS menu bar app (Liquid Glass on macOS 26+, Touch ID or Password, open-lid Desk Mode &amp; live host app icons) + CLI &amp; Orca plugin. |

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

<br />

---

<details>
<summary><strong>For Developers — Optional Local Doctor, CLI, Blueprint &amp; Tests</strong></summary>

<br />

On your computer (Python 3.9+, zero dependencies), `agentstack doctor` inspects your local environment against any preset (`solo-founder`, `full-stack-pro`, `video-ops`, `codebase-audit`, or `all`):
- **Honest states:** reports `detected`, `not_confirmed`, or OS-aware `not_applicable`.
- **Equal transparent weights** per applicable tool, real `SKILL.md` directory verification, and explicit author disclosure.
- **`agentstack prompt --skip-detected`** prints pure plain text omitting already-detected tools.

```bash
git clone https://github.com/marcusvinicius-io/AgentStack.git
cd AgentStack
pip install -e .

agentstack doctor --preset solo-founder
agentstack prompt --preset solo-founder --skip-detected
agentstack list --layer guardrails
agentstack show playwright-mcp
agentstack validate
```

<p align="center">
  <img src="assets/stack-blueprint.png" alt="Full 4-layer AgentStack blueprint diagram with 14 zero-overlap tools" width="100%" />
</p>

<p align="center">
  <img src="assets/agentstack-demo.gif" alt="Live terminal output of agentstack doctor and agentstack prompt" width="860" />
</p>

### Running Tests Locally

```bash
python3 -B -m unittest discover -s tests -v
```

See [CONTRIBUTING.md](CONTRIBUTING.md).

</details>

<br />

---

<div align="center">
  <p><strong>MIT License</strong> — see <a href="LICENSE">LICENSE</a></p>
  <p><sub>More free open-source tools by <a href="https://github.com/marcusvinicius-io">marcusvinicius-io</a>: <a href="https://github.com/marcusvinicius-io/LidAwake">LidAwake</a> &nbsp;·&nbsp; <a href="https://github.com/marcusvinicius-io/SmartBot">SmartBot</a> &nbsp;·&nbsp; <a href="https://github.com/marcusvinicius-io/ClipProof">ClipProof</a></sub></p>
</div>
