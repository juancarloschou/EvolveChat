// US7.1, T7V2.2 — Twin ingest proxy preserves status payload and status code.
// Traceability: QA_AND_TEST_PLAN §12.3, BACKLOG_DEMO_2_WEEKS §3.9

using System.Net;
using System.Text;
using EvolveChat.ApiGateway.Controllers;
using EvolveChat.ApiGateway.Services;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using Moq;
using Xunit;

namespace EvolveChat.ApiGateway.Tests.Controllers;

public class TwinControllerTests
{
    private static TwinController CreateController(IOrchestratorClient orchestrator)
    {
        return new TwinController(orchestrator)
        {
            ControllerContext = new ControllerContext
            {
                HttpContext = new DefaultHttpContext(),
            },
        };
    }

    [Fact]
    public async Task PostEvents_AcceptedStatusPayload_ReturnsContentResultWithSameStatus()
    {
        var responseBody = """
        {"status_code":"accepted","status_message":"Twin events received and stored. Procedural hints will refresh.","received":true}
        """;
        var mockOrchestrator = new Mock<IOrchestratorClient>();
        mockOrchestrator
            .Setup(x => x.PostTwinEventsJsonAsync(
                It.IsAny<string>(),
                It.IsAny<string?>(),
                It.IsAny<string?>(),
                It.IsAny<CancellationToken>()))
            .ReturnsAsync(new HttpResponseMessage(HttpStatusCode.OK)
            {
                Content = new StringContent(responseBody, Encoding.UTF8, "application/json"),
            });

        var controller = CreateController(mockOrchestrator.Object);

        var result = await controller.PostEvents(
            System.Text.Json.JsonDocument.Parse("""{"user_id":"default","events":[{"type":"code_save","source":"vscode","payload":{}}]}""").RootElement,
            CancellationToken.None);

        var content = Assert.IsType<ContentResult>(result);
        Assert.Equal(StatusCodes.Status200OK, content.StatusCode);
        Assert.Equal("application/json", content.ContentType);
        Assert.Contains("\"status_code\":\"accepted\"", content.Content);
    }

    [Fact]
    public async Task PostEvents_ForwardHeaders_PassesTwinKeyAndIdempotencyKey()
    {
        var mockOrchestrator = new Mock<IOrchestratorClient>();
        mockOrchestrator
            .Setup(x => x.PostTwinEventsJsonAsync(
                It.IsAny<string>(),
                It.IsAny<string?>(),
                It.IsAny<string?>(),
                It.IsAny<CancellationToken>()))
            .ReturnsAsync(new HttpResponseMessage(HttpStatusCode.OK)
            {
                Content = new StringContent("""{"status_code":"accepted"}""", Encoding.UTF8, "application/json"),
            });

        var controller = CreateController(mockOrchestrator.Object);
        controller.Request.Headers["X-Twin-Api-Key"] = "k-test";
        controller.Request.Headers["Idempotency-Key"] = "idem-1";

        await controller.PostEvents(
            System.Text.Json.JsonDocument.Parse("""{"user_id":"default","events":[]}""").RootElement,
            CancellationToken.None);

        mockOrchestrator.Verify(
            x => x.PostTwinEventsJsonAsync(
                It.IsAny<string>(),
                "k-test",
                "idem-1",
                It.IsAny<CancellationToken>()),
            Times.Once);
    }

    [Fact]
    public async Task PostEvents_UnauthorizedStatusPayload_Preserves401()
    {
        var responseBody = """
        {"detail":{"status_code":"unauthorized","status_message":"Twin ingest rejected: invalid API key.","reason":"invalid_api_key"}}
        """;
        var mockOrchestrator = new Mock<IOrchestratorClient>();
        mockOrchestrator
            .Setup(x => x.PostTwinEventsJsonAsync(
                It.IsAny<string>(),
                It.IsAny<string?>(),
                It.IsAny<string?>(),
                It.IsAny<CancellationToken>()))
            .ReturnsAsync(new HttpResponseMessage(HttpStatusCode.Unauthorized)
            {
                Content = new StringContent(responseBody, Encoding.UTF8, "application/json"),
            });

        var controller = CreateController(mockOrchestrator.Object);

        var result = await controller.PostEvents(
            System.Text.Json.JsonDocument.Parse("""{"user_id":"default","events":[{"type":"code_save","source":"vscode","payload":{}}]}""").RootElement,
            CancellationToken.None);

        var content = Assert.IsType<ContentResult>(result);
        Assert.Equal(StatusCodes.Status401Unauthorized, content.StatusCode);
        Assert.Contains("\"status_code\":\"unauthorized\"", content.Content);
    }

    [Fact]
    public async Task PostEvents_StripsNonAllowlistedPayloadFields_BeforeForwarding()
    {
        string? forwardedBody = null;
        var mockOrchestrator = new Mock<IOrchestratorClient>();
        mockOrchestrator
            .Setup(x => x.PostTwinEventsJsonAsync(
                It.IsAny<string>(),
                It.IsAny<string?>(),
                It.IsAny<string?>(),
                It.IsAny<CancellationToken>()))
            .Callback<string, string?, string?, CancellationToken>((body, _, _, _) => forwardedBody = body)
            .ReturnsAsync(new HttpResponseMessage(HttpStatusCode.OK)
            {
                Content = new StringContent("""{"status_code":"accepted"}""", Encoding.UTF8, "application/json"),
            });

        var controller = CreateController(mockOrchestrator.Object);
        await controller.PostEvents(
            System.Text.Json.JsonDocument.Parse("""{"user_id":"default","events":[{"type":"code_save","source":"vscode","payload":{"file":"src/App.tsx","secret_dump":"x"}}]}""").RootElement,
            CancellationToken.None);

        Assert.NotNull(forwardedBody);
        Assert.Contains("\"file\":\"src/App.tsx\"", forwardedBody);
        Assert.DoesNotContain("secret_dump", forwardedBody);
    }
}
