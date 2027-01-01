# Contributing to AgentStack

Want to suggest an open-source AI agent tool, skill pack, or workflow preset?

## Inclusion Rules
1. **Official upstream links only.** Every entry in `agentstack/catalog.json` must point directly to the author's official GitHub repository with clear author attribution and license.
2. **Never mirror third-party code.** AgentStack curates and credits upstream projects; it never copies third-party skills into this repo.
3. **Pass schema validation.** Run:

```bash
python3 -B -m unittest discover -s tests -v
python3 -B -m agentstack.cli validate
```
