// G1.2 — Feedback controller: POST /v1/feedback forwards to Orchestrator.
// Traceability: QA_AND_TEST_PLAN §2, BACKLOG_DEMO_2_WEEKS §4.2

using EvolveChat.ApiGateway.Controllers;
using EvolveChat.ApiGateway.Services;
using Microsoft.AspNetCore.Mvc;
using Moq;
using Xunit;

namespace EvolveChat.ApiGateway.Tests.Controllers;

public class FeedbackControllerTests
{
    [Fact]
    public async Task Post_ValidRequest_ReturnsAccepted()
    {
        var mockOrchestrator = new Mock<IOrchestratorClient>();
        mockOrchestrator
            .Setup(x => x.FeedbackAsync(It.IsAny<FeedbackRequestDto>(), It.IsAny<CancellationToken>()))
            .Returns(Task.CompletedTask);

        var controller = new FeedbackController(mockOrchestrator.Object);
        var result = await controller.Post(
            new FeedbackRequestDto("sess-1", "msg-1", true),
            CancellationToken.None);

        Assert.IsType<AcceptedResult>(result);
    }

    [Fact]
    public async Task Post_MissingSessionId_ReturnsBadRequest()
    {
        var mockOrchestrator = new Mock<IOrchestratorClient>();
        var controller = new FeedbackController(mockOrchestrator.Object);

        var result = await controller.Post(
            new FeedbackRequestDto("", "msg-1", true),
            CancellationToken.None);

        Assert.IsType<BadRequestObjectResult>(result);
    }
}
