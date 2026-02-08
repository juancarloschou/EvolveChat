using EvolveChat.ApiGateway.Services;
using Microsoft.AspNetCore.Mvc;

namespace EvolveChat.ApiGateway.Controllers;

[ApiController]
[Route("v1/admin")]
public class AdminController : ControllerBase
{
    private readonly IMemoryEngineClient _memory;
    private readonly ILearningEngineClient _learning;

    public AdminController(IMemoryEngineClient memory, ILearningEngineClient learning)
    {
        _memory = memory;
        _learning = learning;
    }

    /// <summary>Usage and feedback statistics (US1.3).</summary>
    [HttpGet("stats")]
    public async Task<ActionResult<AdminStatsDto>> GetStats(CancellationToken cancellationToken)
    {
        try
        {
            var stats = await _memory.GetStatsAsync(cancellationToken);
            return Ok(stats);
        }
        catch (HttpRequestException)
        {
            return StatusCode(502, new { detail = "Memory Engine unavailable" });
        }
    }

    /// <summary>List recent conversations/sessions (US5.1).</summary>
    [HttpGet("sessions")]
    public async Task<ActionResult<List<SessionListItemDto>>> GetSessions(
        [FromQuery] int limit = 50,
        CancellationToken cancellationToken = default)
    {
        if (limit < 1 || limit > 200)
            return BadRequest(new { detail = "limit must be between 1 and 200" });
        try
        {
            var list = await _memory.GetSessionsAsync(limit, cancellationToken);
            return Ok(list);
        }
        catch (HttpRequestException)
        {
            return StatusCode(502, new { detail = "Memory Engine unavailable" });
        }
    }

    /// <summary>List negative feedback / errors for admin (US5.2 / G2.3).</summary>
    [HttpGet("errors")]
    public async Task<ActionResult<List<FeedbackErrorDto>>> GetErrors(
        [FromQuery] int limit = 100,
        CancellationToken cancellationToken = default)
    {
        if (limit < 1 || limit > 500)
            return BadRequest(new { detail = "limit must be between 1 and 500" });
        try
        {
            var list = await _memory.GetErrorsAsync(limit, cancellationToken);
            return Ok(list);
        }
        catch (HttpRequestException)
        {
            return StatusCode(502, new { detail = "Memory Engine unavailable" });
        }
    }

    /// <summary>Evolution / learning applied: rules from Learning Engine (DX.2).</summary>
    [HttpGet("evolution")]
    public async Task<ActionResult<EvolutionDto>> GetEvolution(CancellationToken cancellationToken = default)
    {
        try
        {
            var evo = await _learning.GetEvolutionAsync(cancellationToken);
            return evo != null ? Ok(evo) : StatusCode(502, new { detail = "Learning Engine unavailable" });
        }
        catch (HttpRequestException)
        {
            return StatusCode(502, new { detail = "Learning Engine unavailable" });
        }
    }

    /// <summary>Learning errors (error memory) from Learning Engine (DX.3).</summary>
    [HttpGet("learning-errors")]
    public async Task<ActionResult<List<LearningErrorDto>>> GetLearningErrors(
        [FromQuery] int limit = 100,
        CancellationToken cancellationToken = default)
    {
        if (limit < 1 || limit > 500)
            return BadRequest(new { detail = "limit must be between 1 and 500" });
        try
        {
            var list = await _learning.GetLearningErrorsAsync(limit, cancellationToken);
            return Ok(list);
        }
        catch (HttpRequestException)
        {
            return StatusCode(502, new { detail = "Learning Engine unavailable" });
        }
    }
}
