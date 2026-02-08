using EvolveChat.ApiGateway.Services;
using Microsoft.AspNetCore.Mvc;

namespace EvolveChat.ApiGateway.Controllers;

[ApiController]
[Route("v1")]
public class FeedbackController : ControllerBase
{
    private readonly IOrchestratorClient _orchestrator;

    public FeedbackController(IOrchestratorClient orchestrator)
    {
        _orchestrator = orchestrator;
    }

    /// <summary>Submit feedback (👍/👎) for a message (US3.1).</summary>
    [HttpPost("feedback")]
    public async Task<ActionResult> Post([FromBody] FeedbackRequestDto request, CancellationToken cancellationToken)
    {
        if (string.IsNullOrWhiteSpace(request.SessionId) || string.IsNullOrWhiteSpace(request.MessageId))
            return BadRequest(new { detail = "session_id and message_id are required" });

        try
        {
            await _orchestrator.FeedbackAsync(request, cancellationToken);
            return Accepted(new { received = true });
        }
        catch (HttpRequestException ex)
        {
            return StatusCode(502, new { detail = "Orchestrator unavailable: " + ex.Message });
        }
    }
}
