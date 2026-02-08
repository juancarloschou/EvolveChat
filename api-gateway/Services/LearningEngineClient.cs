using System.Net.Http.Json;
using System.Text.Json;

namespace EvolveChat.ApiGateway.Services;

public class LearningEngineClient : ILearningEngineClient
{
    private readonly HttpClient _http;
    private static readonly JsonSerializerOptions JsonOptions = new() { PropertyNameCaseInsensitive = true };

    public LearningEngineClient(HttpClient http)
    {
        _http = http;
    }

    public async Task<EvolutionDto?> GetEvolutionAsync(CancellationToken cancellationToken = default)
    {
        var raw = await _http.GetFromJsonAsync<JsonElement>("evolution", cancellationToken);
        var rules = new List<string>();
        if (raw.TryGetProperty("rules", out var arr))
            foreach (var r in arr.EnumerateArray())
                rules.Add(r.GetString() ?? "");
        var count = raw.TryGetProperty("rules_count", out var c) ? c.GetInt32() : rules.Count;
        return new EvolutionDto(rules, count);
    }

    public async Task<List<LearningErrorDto>> GetLearningErrorsAsync(int limit = 100, CancellationToken cancellationToken = default)
    {
        var raw = await _http.GetFromJsonAsync<JsonElement>($"learning/errors?limit={limit}", cancellationToken);
        var list = raw.TryGetProperty("errors", out var arr) ? arr : default;
        if (list.ValueKind != JsonValueKind.Array) return new List<LearningErrorDto>();
        var result = new List<LearningErrorDto>();
        foreach (var e in list.EnumerateArray())
        {
            result.Add(new LearningErrorDto(
                e.TryGetProperty("problem_signature", out var ps) ? ps.GetString() ?? "" : "",
                e.TryGetProperty("mistake", out var m) ? m.GetString() ?? "" : "",
                e.TryGetProperty("correction", out var c) ? c.GetString() ?? "" : "",
                e.TryGetProperty("learned", out var l) && l.GetBoolean(),
                e.TryGetProperty("ts", out var t) ? t.GetString() : null
            ));
        }
        return result;
    }
}
