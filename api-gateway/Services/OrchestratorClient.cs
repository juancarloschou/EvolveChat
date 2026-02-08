using System.Net.Http.Json;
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
}
