// G2.1 — Memory controller: GET /v1/memory/history (mock Memory).
// Traceability: QA_AND_TEST_PLAN §2, BACKLOG_DEMO_2_WEEKS §4.2

using EvolveChat.ApiGateway.Controllers;
using EvolveChat.ApiGateway.Services;
using Microsoft.AspNetCore.Mvc;
using Moq;
using Xunit;

namespace EvolveChat.ApiGateway.Tests.Controllers;

public class MemoryControllerTests
{
    [Fact]
    public async Task GetHistory_ValidSessionId_ReturnsOkWithMessages()
    {
        var mockMemory = new Mock<IMemoryEngineClient>();
        mockMemory
            .Setup(x => x.GetHistoryAsync("sess-1", It.IsAny<CancellationToken>()))
            .ReturnsAsync(new MemoryHistoryDto("sess-1", new List<HistoryMessageDto>
            {
                new("user", "Hi", "u1", null),
                new("assistant", "Hello", "a1", null),
            }));

        var controller = new MemoryController(mockMemory.Object);
        var result = await controller.GetHistory("sess-1", CancellationToken.None);

        var ok = Assert.IsType<OkObjectResult>(result.Result);
        var history = Assert.IsType<MemoryHistoryDto>(ok.Value);
        Assert.Equal("sess-1", history.SessionId);
        Assert.Equal(2, history.Messages.Count);
    }

    [Fact]
    public async Task GetHistory_EmptySessionId_ReturnsBadRequest()
    {
        var mockMemory = new Mock<IMemoryEngineClient>();
        var controller = new MemoryController(mockMemory.Object);

        var result = await controller.GetHistory("", CancellationToken.None);

        Assert.IsType<BadRequestObjectResult>(result.Result);
    }
}
