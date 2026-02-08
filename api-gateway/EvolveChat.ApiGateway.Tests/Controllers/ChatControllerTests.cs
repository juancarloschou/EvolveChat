// G1.1 — Chat controller: POST /v1/chat forwards to Orchestrator and returns response.
// Traceability: QA_AND_TEST_PLAN §2, BACKLOG_DEMO_2_WEEKS §4.2

using EvolveChat.ApiGateway.Controllers;
using EvolveChat.ApiGateway.Services;
using Microsoft.AspNetCore.Mvc;
using Moq;
using Xunit;

namespace EvolveChat.ApiGateway.Tests.Controllers;

public class ChatControllerTests
{
    [Fact]
    public async Task Post_ValidRequest_ReturnsOkWithResponse()
    {
        var mockOrchestrator = new Mock<IOrchestratorClient>();
        mockOrchestrator
            .Setup(x => x.ChatAsync(It.IsAny<ChatRequestDto>(), It.IsAny<CancellationToken>()))
            .ReturnsAsync(new ChatResponseDto("Hello back", "sess-1", "msg-1"));

        var controller = new ChatController(mockOrchestrator.Object);
        var result = await controller.Post(
            new ChatRequestDto("Hello", "sess-1"),
            CancellationToken.None);

        var ok = Assert.IsType<OkObjectResult>(result.Result);
        var dto = Assert.IsType<ChatResponseDto>(ok.Value);
        Assert.Equal("Hello back", dto.Response);
        Assert.Equal("sess-1", dto.SessionId);
        Assert.Equal("msg-1", dto.MessageId);
    }

    [Fact]
    public async Task Post_EmptyMessage_ReturnsBadRequest()
    {
        var mockOrchestrator = new Mock<IOrchestratorClient>();
        var controller = new ChatController(mockOrchestrator.Object);

        var result = await controller.Post(
            new ChatRequestDto("", "sess-1"),
            CancellationToken.None);

        Assert.IsType<BadRequestObjectResult>(result.Result);
        mockOrchestrator.Verify(x => x.ChatAsync(It.IsAny<ChatRequestDto>(), It.IsAny<CancellationToken>()), Times.Never);
    }
}
