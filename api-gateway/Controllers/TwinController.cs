using System.Net.Http;
using System.Text.Json;
using System.Text.Json.Nodes;
using EvolveChat.ApiGateway.Services;
using Microsoft.AspNetCore.Mvc;

namespace EvolveChat.ApiGateway.Controllers;

/// <summary>Personal cognitive twin — work event ingest (Epic 7 / US7.1).</summary>
[ApiController]
[Route("v1/twin")]
public class TwinController : ControllerBase
{
    private readonly IOrchestratorClient _orchestrator;
    private static readonly HashSet<string> AllowedPayloadFields = new(StringComparer.OrdinalIgnoreCase)
    {
        "file", "language", "framework", "branch", "commit", "command_category",
        "outcome", "duration_ms", "retry_count", "project", "action", "feature"
    };

    public TwinController(IOrchestratorClient orchestrator)
    {
        _orchestrator = orchestrator;
    }

    /// <summary>Forward batched work events to orchestrator. Body JSON must match orchestrator contract.</summary>
    [HttpPost("events")]
    public async Task<IActionResult> PostEvents(
        [FromBody] JsonElement body,
        CancellationToken cancellationToken = default)
    {
        var twinKey = Request.Headers.TryGetValue("X-Twin-Api-Key", out var k) ? k.ToString() : null;
        var idem = Request.Headers.TryGetValue("Idempotency-Key", out var i) ? i.ToString() : null;
        try
        {
            var safeBody = SanitizeTwinBody(body);
            var response = await _orchestrator.PostTwinEventsJsonAsync(
                safeBody,
                twinKey,
                idem,
                cancellationToken);
            var text = await response.Content.ReadAsStringAsync(cancellationToken);
            return new ContentResult
            {
                Content = string.IsNullOrWhiteSpace(text) ? "{}" : text,
                ContentType = "application/json",
                StatusCode = (int)response.StatusCode,
            };
        }
        catch (HttpRequestException ex)
        {
            return StatusCode(502, new { detail = "Orchestrator unavailable: " + ex.Message });
        }
    }

    private static string SanitizeTwinBody(JsonElement body)
    {
        var root = new JsonObject
        {
            ["user_id"] = body.TryGetProperty("user_id", out var uid) ? uid.GetString() ?? "default" : "default",
            ["idempotency_key"] = body.TryGetProperty("idempotency_key", out var idem) ? idem.GetString() : null
        };
        var safeEvents = new JsonArray();
        if (body.TryGetProperty("events", out var events) && events.ValueKind == JsonValueKind.Array)
        {
            foreach (var item in events.EnumerateArray())
            {
                var evt = new JsonObject
                {
                    ["type"] = item.TryGetProperty("type", out var type) ? type.GetString() ?? "unknown" : "unknown",
                    ["source"] = item.TryGetProperty("source", out var source) ? source.GetString() ?? "unknown" : "unknown",
                    ["ts"] = item.TryGetProperty("ts", out var ts) ? ts.GetString() : null,
                    ["client_event_id"] = item.TryGetProperty("client_event_id", out var ceid) ? ceid.GetString() : null
                };
                var payload = new JsonObject();
                if (item.TryGetProperty("payload", out var payloadRaw) && payloadRaw.ValueKind == JsonValueKind.Object)
                {
                    foreach (var prop in payloadRaw.EnumerateObject())
                    {
                        if (!AllowedPayloadFields.Contains(prop.Name))
                        {
                            continue;
                        }
                        payload[prop.Name] = JsonNode.Parse(prop.Value.GetRawText());
                    }
                }
                evt["payload"] = payload;
                safeEvents.Add(evt);
            }
        }
        root["events"] = safeEvents;
        return root.ToJsonString();
    }
}
