<div align="center">

<br />

<img src="assets/agentstack-icon.png" alt="Ícone AgentStack" width="84" />

<h1>AgentStack — Guia em Português</h1>

<h3>14 ferramentas open source para Claude Code &amp; Codex. Zero sobreposição.</h3>

<p>
  Curadoria de <strong>14 repositórios oficiais</strong> em 4 camadas limpas — com <strong>prompt pronto para copiar no celular</strong><br />
  e diagnóstico local opcional somente leitura (<code>agentstack doctor</code>).
</p>

<p>
  <a href="README.md">
    <img src="https://img.shields.io/badge/English-README-1f2937?style=for-the-badge" alt="English README" />
  </a>
</p>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.png">
  <img src="assets/hero-light.png" alt="AgentStack com 14 ferramentas em 4 camadas nos temas Claro e Escuro" width="100%" />
</picture>

</div>

<br />

---

<div align="center">

<h2>Como funciona em 4 passos</h2>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/agentstack-live-dark.gif">
  <source media="(prefers-color-scheme: light)" srcset="assets/agentstack-live-light.gif">
  <img src="assets/agentstack-live-light.gif" alt="Fluxo do AgentStack: escolher preset, rodar diagnóstico local, copiar prompt em texto puro e validar catálogo" width="880" />
</picture>

</div>

<br />

---

<div align="center">

<h2>Escolha um preset. Verifique localmente. Instale com controle.</h2>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/modes-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/modes-light.png">
  <img src="assets/modes-light.png" alt="Prompt pronto, diagnóstico local e catálogo validado do AgentStack" width="100%" />
</picture>

</div>

<br />

## Prompt pronto para copiar agora (`solo-founder`)

Cole no seu Claude Code ou Codex — o prompt instrui a IA a analisar uma ferramenta por vez, ler a documentação oficial e **pedir sua aprovação explícita antes de instalar ou alterar qualquer configuração**:

```text
Help me review and optionally set up the 'solo-founder' AgentStack (complementary open-source tools).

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
> **Transparência:** `SmartBot`, `ClipProof` e `LidAwake` são mantidos pelo mesmo autor deste catálogo (`marcusvinicius-io`); todos os demais projetos pertencem aos seus respectivos autores oficiais.

## Diagnóstico local opcional (no computador)

```bash
git clone https://github.com/marcusvinicius-io/AgentStack.git
cd AgentStack
pip install -e .

agentstack doctor --preset solo-founder
agentstack prompt --preset solo-founder --skip-detected
```

## Licença

MIT — código aberto, 100% local e sem telemetria.
