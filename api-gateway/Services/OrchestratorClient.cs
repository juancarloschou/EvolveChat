using System.Net.Http.Json;
using System.Text;
using System.Text.Json;

namespace EvolveChat.ApiGateway.Services;

public class OrchestratorClient : IOrchestratorClient
{
    private readonly HttpClient _http;

    public OrchestratorClient(HttpClient http)
    {
        _http = http;
    }

    public async Task<ChatResponseDto> ChatAsync(ChatRequestDto request, CancellationToken cancellationToken = default)
    {
        var response = await _http.PostAsJsonAsync("chat", request, cancellationToken: cancellationToken);
        response.EnsureSuccessStatusCode();
        var body = await response.Content.ReadFromJsonAsync<ChatResponseDto>(cancellationToken: cancellationToken);
        return body ?? throw new InvalidOperationException("Orchestrator returned empty response.");
    }

    public async Task FeedbackAsync(FeedbackRequestDto request, CancellationToken cancellationToken = default)
    {
        var response = await _http.PostAsJsonAsync("feedback", request, cancellationToken: cancellationToken);
        response.EnsureSuccessStatusCode();
    }

    public async Task<HttpResponseMessage> PostTwinEventsJsonAsync(
        string jsonBody,
        string? twinApiKey,
        string? idempotencyKey,
        CancellationToken cancellationToken = default)
    {
        using var msg = new HttpRequestMessage(HttpMethod.Post, "twin/events")
        {
            Content = new StringContent(jsonBody, Encoding.UTF8, "application/json"),
        };
        if (!string.IsNullOrWhiteSpace(twinApiKey))
            msg.Headers.TryAddWithoutValidation("X-Twin-Api-Key", twinApiKey);
        if (!string.IsNullOrWhiteSpace(idempotencyKey))
            msg.Headers.TryAddWithoutValidation("Idempotency-Key", idempotencyKey);
        return await _http.SendAsync(msg, cancellationToken);
    }
}
