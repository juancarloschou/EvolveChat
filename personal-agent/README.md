# Personal agent (Epic 7)

Optional components that send **operator-local work signals** into EvolveChat for the **personal cognitive twin** path.

| Component | Path | Description |
|-----------|------|-------------|
| VS Code extension | [vscode-extension/](vscode-extension/) | Posts `code_save` events to `POST /v1/twin/events`. |

See [docs/ARCHITECTURE.md](../docs/ARCHITECTURE.md) §9 and [docs/API_CONTRACTS.md](../docs/API_CONTRACTS.md).
