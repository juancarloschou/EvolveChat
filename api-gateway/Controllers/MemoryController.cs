using EvolveChat.ApiGateway.Services;
using Microsoft.AspNetCore.Mvc;

namespace EvolveChat.ApiGateway.Controllers;

[ApiController]
[Route("v1/memory")]
public class MemoryController : ControllerBase
{
    private readonly IMemoryEngineClient _memory;

    public MemoryController(IMemoryEngineClient memory)
    {
        _memory = memory;
    }

    /// <summary>Get conversation history for a session (US5.1).</summary>
    [HttpGet("history")]
    public async Task<ActionResult<MemoryHistoryDto>> GetHistory(
        [FromQuery] string session_id,
        CancellationToken cancellationToken = default)
    {
        if (string.IsNullOrWhiteSpace(session_id))
            return BadRequest(new { detail = "session_id is required" });
        try
        {
            var history = await _memory.GetHistoryAsync(session_id.Trim(), cancellationToken);
            return Ok(history);
        }
        catch (HttpRequestException)
        {
            return StatusCode(502, new { detail = "Memory Engine unavailable" });
        }
    }
}
