using System.Net.Http;
using System.Text.Json;
using System.Text.Json.Serialization;

namespace EvolveChat.ApiGateway.Services;

public interface IOrchestratorClient
{
    Task<ChatResponseDto> ChatAsync(ChatRequestDto request, CancellationToken cancellationToken = default);
    Task FeedbackAsync(FeedbackRequestDto request, CancellationToken cancellationToken = default);
    Task<HttpResponseMessage> PostTwinEventsJsonAsync(string jsonBody, string? twinApiKey, string? idempotencyKey, CancellationToken cancellationToken = default);
}

public record ChatRequestDto(
    [property: JsonPropertyName("message")] string Message,
    [property: JsonPropertyName("session_id")] string SessionId,
    [property: JsonPropertyName("user_id")] string? UserId = null);

public record ChatResponseDto(
    string Response,
    [property: JsonPropertyName("session_id")] string SessionId,
    [property: JsonPropertyName("message_id")] string? MessageId);

public record FeedbackRequestDto(
    [property: JsonPropertyName("session_id")] string SessionId,
    [property: JsonPropertyName("message_id")] string MessageId,
    bool Positive);
