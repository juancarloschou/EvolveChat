using System.Text.Json.Serialization;

namespace EvolveChat.ApiGateway.Services;

public interface IOrchestratorClient
{
    Task<ChatResponseDto> ChatAsync(ChatRequestDto request, CancellationToken cancellationToken = default);
    Task FeedbackAsync(FeedbackRequestDto request, CancellationToken cancellationToken = default);
}

public record ChatRequestDto(
    string Message,
    [property: JsonPropertyName("session_id")] string SessionId);

public record ChatResponseDto(
    string Response,
    [property: JsonPropertyName("session_id")] string SessionId,
    [property: JsonPropertyName("message_id")] string? MessageId);

public record FeedbackRequestDto(
    [property: JsonPropertyName("session_id")] string SessionId,
    [property: JsonPropertyName("message_id")] string MessageId,
    bool Positive);
