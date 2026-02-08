// G1.3 — Health endpoint: GET /health returns 200 and healthy.
// Traceability: QA_AND_TEST_PLAN §2, BACKLOG_DEMO_2_WEEKS §4.2

using System.Net;
using System.Net.Http.Json;
using EvolveChat.ApiGateway;
using Microsoft.AspNetCore.Mvc.Testing;
using Xunit;

namespace EvolveChat.ApiGateway.Tests;

public class HealthEndpointTests : IClassFixture<WebApplicationFactory<Program>>
{
    private readonly HttpClient _client;

    public HealthEndpointTests(WebApplicationFactory<Program> factory)
    {
        _client = factory.CreateClient();
    }

    [Fact]
    public async Task GetHealth_Returns200AndHealthy()
    {
        var response = await _client.GetAsync("/health");
        response.EnsureSuccessStatusCode();
        Assert.Equal(HttpStatusCode.OK, response.StatusCode);

        var body = await response.Content.ReadFromJsonAsync<HealthResponse>();
        Assert.NotNull(body);
        Assert.Equal("healthy", body.Status);
    }

    private record HealthResponse(string Status);
}
