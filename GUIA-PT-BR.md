# AgentStack — Guia Rápido em Português (Celular & Computador)

> **No celular?** Você já pode copiar o prompt pronto abaixo sem instalar nada e colar no seu Claude Code ou Codex quando abrir o computador.

## O que é o AgentStack

Uma curadoria de **14 projetos open source oficiais** organizados por função principal + diagnóstico local opcional (`agentstack doctor`) e gerador de prompt em texto puro (`agentstack prompt`):

<p align="center">
  <img src="assets/agentstack-layers.gif" alt="Fluxo em 3 passos do AgentStack: checar preset, ver as 14 ferramentas organizadas por função principal e copiar o prompt (trecho resumido)" width="100%" />
</p>

## Prompts prontos para copiar agora (escolha seu objetivo)

Cole no seu Claude Code ou Codex — o prompt instrui a IA a analisar uma ferramenta por vez, ler a documentação oficial e **pedir sua aprovação explícita antes de instalar ou alterar qualquer configuração**:

### 1. Uso diário (`solo-founder`)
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

<details>
<summary>2. Projeto Web Completo (<code>full-stack-pro</code>) e 3. Operação de Vídeo (<code>video-ops</code>)</summary>

No computador (sem precisar de `pip`), gere o prompt exato para qualquer perfil:

```bash
python3 -B -m agentstack.cli prompt --preset full-stack-pro
python3 -B -m agentstack.cli prompt --preset video-ops
python3 -B -m agentstack.cli prompt --preset codebase-audit
```

</details>

*(Transparência: `SmartBot`, `ClipProof` e `LidAwake` são mantidos pelo mesmo autor deste catálogo; todos os demais projetos pertencem aos seus respectivos autores oficiais.)*

## Diagnóstico local opcional (no computador)

```bash
git clone https://github.com/marcusvinicius-io/AgentStack.git
cd AgentStack
pip install -e .

agentstack doctor --preset solo-founder
agentstack prompt --preset solo-founder --skip-detected
```
