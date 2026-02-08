using System.Net.Http.Json;
using System.Text.Json;

namespace EvolveChat.ApiGateway.Services;

public class MemoryEngineClient : IMemoryEngineClient
{
    private readonly HttpClient _http;
    private static readonly JsonSerializerOptions JsonOptions = new() { PropertyNameCaseInsensitive = true };

    public MemoryEngineClient(HttpClient http)
    {
        _http = http;
    }

    public async Task<AdminStatsDto> GetStatsAsync(CancellationToken cancellationToken = default)
    {
        var raw = await _http.GetFromJsonAsync<JsonElement>("admin/stats", cancellationToken);
        return new AdminStatsDto(
            raw.GetProperty("total_conversations").GetInt32(),
            raw.GetProperty("total_messages").GetInt32(),
            raw.GetProperty("feedback_positive").GetInt32(),
            raw.GetProperty("feedback_negative").GetInt32()
        );
    }

    public async Task<List<SessionListItemDto>> GetSessionsAsync(int limit = 50, CancellationToken cancellationToken = default)
    {
        var list = await _http.GetFromJsonAsync<List<JsonElement>>($"admin/sessions?limit={limit}", cancellationToken)
            ?? new List<JsonElement>();
        return list.Select(e => new SessionListItemDto(
            e.GetProperty("session_id").GetString() ?? "",
            e.TryGetProperty("updated_at", out var u) ? u.GetString() : null,
            e.TryGetProperty("user_id", out var uid) ? uid.GetString() : null,
            e.TryGetProperty("message_count", out var mc) ? mc.GetInt32() : 0
        )).ToList();
    }

    public async Task<MemoryHistoryDto> GetHistoryAsync(string sessionId, CancellationToken cancellationToken = default)
    {
        var list = await _http.GetFromJsonAsync<List<JsonElement>>($"sessions/{sessionId}/turns", cancellationToken)
            ?? new List<JsonElement>();
        var messages = list.Select(t => new HistoryMessageDto(
            t.TryGetProperty("role", out var r) ? r.GetString() ?? "user" : "user",
            t.TryGetProperty("content", out var c) ? c.GetString() ?? "" : "",
            t.TryGetProperty("id", out var id) ? id.GetString() : null,
            null
        )).ToList();
        return new MemoryHistoryDto(sessionId, messages);
    }

    public async Task<List<FeedbackErrorDto>> GetErrorsAsync(int limit = 100, CancellationToken cancellationToken = default)
    {
        var list = await _http.GetFromJsonAsync<List<JsonElement>>($"admin/errors?limit={limit}", cancellationToken)
            ?? new List<JsonElement>();
        return list.Select(e => new FeedbackErrorDto(
            e.TryGetProperty("session_id", out var sid) ? sid.GetString() ?? "" : "",
            e.TryGetProperty("message_id", out var mid) ? mid.GetString() ?? "" : "",
            e.TryGetProperty("positive", out var pos) && pos.GetBoolean(),
            e.TryGetProperty("ts", out var ts) ? ts.GetString() : null
        )).ToList();
    }
}
