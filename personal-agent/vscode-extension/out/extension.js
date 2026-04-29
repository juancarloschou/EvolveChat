"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.activate = activate;
exports.deactivate = deactivate;
const vscode = require("vscode");
/**
 * Minimal twin event sender (Epic 7). Payloads are metadata only — no file contents.
 */
function activate(context) {
    const sendBatch = async (events) => {
        const cfg = vscode.workspace.getConfiguration("evolvechatShadow");
        if (!cfg.get("enabled", true)) {
            return;
        }
        const apiBase = (cfg.get("apiBase") || "http://localhost:5000").replace(/\/+$/, "");
        const userId = cfg.get("userId") || "default";
        const apiKey = cfg.get("apiKey") || "";
        const headers = {
            "Content-Type": "application/json",
        };
        if (apiKey.trim()) {
            headers["X-Twin-Api-Key"] = apiKey.trim();
        }
        const body = {
            user_id: userId,
            events,
        };
        try {
            const res = await fetch(`${apiBase}/v1/twin/events`, {
                method: "POST",
                headers,
                body: JSON.stringify(body),
            });
            if (!res.ok && res.status !== 401) {
                void vscode.window.showWarningMessage(`EvolveChat twin ingest failed: HTTP ${res.status}`);
            }
        }
        catch (e) {
            void vscode.window.showWarningMessage(`EvolveChat twin ingest error: ${e instanceof Error ? e.message : String(e)}`);
        }
    };
    const onSave = vscode.workspace.onDidSaveTextDocument(async (doc) => {
        if (doc.uri.scheme !== "file") {
            return;
        }
        const ws = vscode.workspace.workspaceFolders?.[0]?.uri.fsPath;
        let rel = doc.fileName;
        if (ws && doc.fileName.startsWith(ws)) {
            rel = doc.fileName.slice(ws.length + 1);
        }
        await sendBatch([
            {
                type: "code_save",
                source: "vscode",
                payload: {
                    file: rel,
                    language: doc.languageId,
                },
                ts: new Date().toISOString(),
                client_event_id: `save:${doc.fileName}:${doc.version}`,
            },
        ]);
    });
    context.subscriptions.push(onSave);
}
function deactivate() { }
//# sourceMappingURL=extension.js.map