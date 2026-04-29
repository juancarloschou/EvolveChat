# EvolveChat Shadow — VS Code extension

Sends **minimal** work events to the EvolveChat API Gateway (`POST /v1/twin/events`) for the **personal cognitive twin** path (Epic 7).

## What is sent

- **code_save:** relative file path, language id, timestamp. **No file contents.**

You can extend the extension later (e.g. Git branch via `vscode.git` API) following the same payload rules.

## Setup

1. Run EvolveChat stack (API Gateway on port 5000 by default).
2. `npm install` in this folder, then `npm run compile`.
3. In VS Code: **Run and Debug** → “Extension Development Host”, or `code --install-extension` from the packaged VSIX (if you build one).
4. Settings (**EvolveChat Shadow**):
   - `evolvechatShadow.apiBase` — default `http://localhost:5000` (local `dotnet run` on gateway). Use `http://localhost:8080` if you use `deployment/docker-compose.yml` (gateway published on 8080).
   - `evolvechatShadow.userId` — default `default` (use same value in chat `user_id` for procedural hints)
   - `evolvechatShadow.apiKey` — set if `TWIN_INGEST_API_KEY` is configured on the orchestrator

## Privacy

Disable capture in the **Admin** dashboard (**Twin capture**) or set `evolvechatShadow.enabled` to false. The server rejects ingest when `capture_enabled` is false.
