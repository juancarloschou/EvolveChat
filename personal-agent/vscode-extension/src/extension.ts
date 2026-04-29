import * as vscode from "vscode";

/**
 * Minimal twin event sender (Epic 7). Payloads are metadata only — no file contents.
 */
export function activate(context: vscode.ExtensionContext): void {
  const buildAllowlistedPayload = (input: Record<string, unknown>) => {
    const allowedKeys = new Set(["file", "language", "framework", "branch", "commit", "command_category", "outcome", "duration_ms", "retry_count", "project", "action", "feature"]);
    const out: Record<string, unknown> = {};
    for (const [k, v] of Object.entries(input)) {
      if (!allowedKeys.has(k)) continue;
      if (typeof v === "string" && v.length > 512) {
        out[k] = v.slice(0, 512);
      } else {
        out[k] = v;
      }
    }
    return out;
  };

  const sendBatch = async (events: object[]) => {
    const cfg = vscode.workspace.getConfiguration("evolvechatShadow");
    if (!cfg.get<boolean>("enabled", true)) {
      return;
    }
    const apiBase = (cfg.get<string>("apiBase") || "http://localhost:5000").replace(/\/+$/, "");
    const userId = cfg.get<string>("userId") || "default";
    const apiKey = cfg.get<string>("apiKey") || "";

    const headers: Record<string, string> = {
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
      let payload: any = null;
      try {
        payload = await res.json();
      } catch {
        payload = null;
      }

      if (res.status === 401) {
        const detail = payload?.detail;
        const message =
          typeof detail?.status_message === "string"
            ? detail.status_message
            : "Twin ingest rejected: invalid API key.";
        void vscode.window.showWarningMessage(`EvolveChat: ${message}`);
        return;
      }

      if (!res.ok) {
        void vscode.window.showWarningMessage(
          `EvolveChat twin ingest failed: HTTP ${res.status}`,
        );
        return;
      }

      const statusCode = String(payload?.status_code || "").toLowerCase();
      if (
        statusCode === "ignored_capture_disabled" ||
        statusCode === "capture_disabled"
      ) {
        const message =
          typeof payload?.status_message === "string"
            ? payload.status_message
            : "Twin capture is disabled. Events were ignored.";
        void vscode.window.showInformationMessage(`EvolveChat: ${message}`);
      }
    } catch (e) {
      void vscode.window.showWarningMessage(
        `EvolveChat twin ingest error: ${e instanceof Error ? e.message : String(e)}`,
      );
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
        payload: buildAllowlistedPayload({
          file: rel,
          language: doc.languageId,
        }),
        ts: new Date().toISOString(),
        client_event_id: `save:${doc.fileName}:${doc.version}`,
      },
    ]);
  });

  context.subscriptions.push(onSave);
}

export function deactivate(): void {}
