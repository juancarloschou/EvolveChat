namespace EvolveChat.ApiGateway.Services;

public interface ILearningEngineClient
{
    Task<EvolutionDto?> GetEvolutionAsync(CancellationToken cancellationToken = default);
    Task<List<LearningErrorDto>> GetLearningErrorsAsync(int limit = 100, CancellationToken cancellationToken = default);
}

public record EvolutionDto(List<string> Rules, int RulesCount);

public record LearningErrorDto(string ProblemSignature, string Mistake, string Correction, bool Learned, string? Ts);
