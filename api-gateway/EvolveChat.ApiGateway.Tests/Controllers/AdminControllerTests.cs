// G2.1, G2.2, G2.3 — Admin: stats, sessions, errors (mock Memory).
// Traceability: QA_AND_TEST_PLAN §2, BACKLOG_DEMO_2_WEEKS §4.2

using EvolveChat.ApiGateway.Controllers;
using EvolveChat.ApiGateway.Services;
using Microsoft.AspNetCore.Mvc;
using Moq;
using Xunit;

namespace EvolveChat.ApiGateway.Tests.Controllers;

public class AdminControllerTests
{
    private static AdminController CreateController(IMemoryEngineClient memory, ILearningEngineClient? learning = null)
    {
        var mockLearning = learning ?? CreateMockLearning();
        return new AdminController(memory, mockLearning);
    }

    private static ILearningEngineClient CreateMockLearning()
    {
        var mock = new Mock<ILearningEngineClient>();
        mock.Setup(x => x.GetEvolutionAsync(It.IsAny<CancellationToken>())).ReturnsAsync((EvolutionDto?)null);
        mock.Setup(x => x.GetLearningErrorsAsync(It.IsAny<int>(), It.IsAny<CancellationToken>())).ReturnsAsync(new List<LearningErrorDto>());
        return mock.Object;
    }

    [Fact]
    public async Task GetStats_ReturnsOkWithStats()
    {
        var mockMemory = new Mock<IMemoryEngineClient>();
        mockMemory
            .Setup(x => x.GetStatsAsync(It.IsAny<CancellationToken>()))
            .ReturnsAsync(new AdminStatsDto(10, 50, 40, 5));

        var controller = CreateController(mockMemory.Object, CreateMockLearning());
        var result = await controller.GetStats(CancellationToken.None);

        var ok = Assert.IsType<OkObjectResult>(result.Result);
        var stats = Assert.IsType<AdminStatsDto>(ok.Value);
        Assert.Equal(10, stats.TotalConversations);
        Assert.Equal(50, stats.TotalMessages);
        Assert.Equal(40, stats.FeedbackPositive);
        Assert.Equal(5, stats.FeedbackNegative);
    }

    [Fact]
    public async Task GetErrors_ReturnsOkWithList()
    {
        var mockMemory = new Mock<IMemoryEngineClient>();
        mockMemory
            .Setup(x => x.GetErrorsAsync(100, It.IsAny<CancellationToken>()))
            .ReturnsAsync(new List<FeedbackErrorDto>
            {
                new("s1", "m1", false, "2026-02-06T12:00:00Z"),
            });

        var controller = CreateController(mockMemory.Object, CreateMockLearning());
        var result = await controller.GetErrors(100, CancellationToken.None);

        var ok = Assert.IsType<OkObjectResult>(result.Result);
        var list = Assert.IsType<List<FeedbackErrorDto>>(ok.Value);
        Assert.Single(list);
        Assert.Equal("s1", list[0].SessionId);
        Assert.Equal("m1", list[0].MessageId);
    }

    [Fact]
    public async Task GetErrors_InvalidLimit_ReturnsBadRequest()
    {
        var mockMemory = new Mock<IMemoryEngineClient>();
        var controller = CreateController(mockMemory.Object, CreateMockLearning());

        var result = await controller.GetErrors(0, CancellationToken.None);

        Assert.IsType<BadRequestObjectResult>(result.Result);
    }
}
