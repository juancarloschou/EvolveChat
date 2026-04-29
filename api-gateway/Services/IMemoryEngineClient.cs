using System.Text.Json;

namespace EvolveChat.ApiGateway.Services;

public interface IMemoryEngineClient
{
    Task<AdminStatsDto> GetStatsAsync(CancellationToken cancellationToken = default);
    Task<List<SessionListItemDto>> GetSessionsAsync(int limit = 50, CancellationToken cancellationToken = default);
    Task<MemoryHistoryDto> GetHistoryAsync(string sessionId, CancellationToken cancellationToken = default);
    Task<List<FeedbackErrorDto>> GetErrorsAsync(int limit = 100, CancellationToken cancellationToken = default);
    Task<JsonDocument> GetWorkEventsAsync(string userId, int limit, CancellationToken cancellationToken = default);
    Task<JsonDocument> GetTwinSettingsAsync(string userId, CancellationToken cancellationToken = default);
    Task<JsonDocument> PutTwinSettingsAsync(string userId, bool captureEnabled, CancellationToken cancellationToken = default);
}

public record AdminStatsDto(
    int TotalConversations,
    int TotalMessages,
    int FeedbackPositive,
    int FeedbackNegative
);

public record SessionListItemDto(string SessionId, string? UpdatedAt, string? UserId, int MessageCount);

public record MemoryHistoryDto(string SessionId, List<HistoryMessageDto> Messages);

public record HistoryMessageDto(string Role, string Content, string? Id, string? Feedback);

/// <summary>Negative feedback item for admin errors list (US5.2 / G2.3).</summary>
public record FeedbackErrorDto(string SessionId, string MessageId, bool Positive, string? Ts);
