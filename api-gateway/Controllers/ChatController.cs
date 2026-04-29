using EvolveChat.ApiGateway.Services;
using Microsoft.AspNetCore.Mvc;

namespace EvolveChat.ApiGateway.Controllers;

[ApiController]
[Route("v1")]
public class ChatController : ControllerBase
{
    private readonly IOrchestratorClient _orchestrator;

    public ChatController(IOrchestratorClient orchestrator)
    {
        _orchestrator = orchestrator;
    }

    /// <summary>
    /// Send user message; return assistant response. Session id is echoed for client persistence.
    /// </summary>
    [HttpPost("chat")]
    public async Task<ActionResult<ChatResponseDto>> Post([FromBody] ChatRequestDto request, CancellationToken cancellationToken)
    {
        if (string.IsNullOrWhiteSpace(request.Message))
            return BadRequest(new { detail = "message is required" });

        var sessionId = string.IsNullOrWhiteSpace(request.SessionId) ? "default" : request.SessionId;

        try
        {
            var response = await _orchestrator.ChatAsync(
                new ChatRequestDto(request.Message, sessionId, request.UserId),
                cancellationToken);
            return Ok(response);
        }
        catch (HttpRequestException ex)
        {
            return StatusCode(502, new { detail = "Orchestrator unavailable: " + ex.Message });
        }
    }
}
