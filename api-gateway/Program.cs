using EvolveChat.ApiGateway.Controllers;
using EvolveChat.ApiGateway.Services;
using Polly;
using Polly.Extensions.Http;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen(c =>
{
    c.SwaggerDoc("v1", new() { Title = "EvolveChat API Gateway", Version = "v1" });
});

var orchestratorUrl = builder.Configuration["Orchestrator:BaseUrl"] ?? "http://localhost:8000";
builder.Services.AddHttpClient<IOrchestratorClient, OrchestratorClient>(client =>
{
    client.BaseAddress = new Uri(orchestratorUrl.TrimEnd('/') + "/");
    client.Timeout = TimeSpan.FromSeconds(120);
})
.AddPolicyHandler(GetRetryPolicy());

var memoryEngineUrl = builder.Configuration["MemoryEngine:BaseUrl"] ?? "http://localhost:5001";
builder.Services.AddHttpClient<IMemoryEngineClient, MemoryEngineClient>(client =>
{
    client.BaseAddress = new Uri(memoryEngineUrl.TrimEnd('/') + "/");
    client.Timeout = TimeSpan.FromSeconds(10);
});

var learningEngineUrl = builder.Configuration["LearningEngine:BaseUrl"] ?? "http://localhost:5002";
builder.Services.AddHttpClient<ILearningEngineClient, LearningEngineClient>(client =>
{
    client.BaseAddress = new Uri(learningEngineUrl.TrimEnd('/') + "/");
    client.Timeout = TimeSpan.FromSeconds(10);
});

static IAsyncPolicy<HttpResponseMessage> GetRetryPolicy()
{
    return HttpPolicyExtensions
        .HandleTransientHttpError()
        .WaitAndRetryAsync(2, retryAttempt => TimeSpan.FromSeconds(Math.Pow(2, retryAttempt)));
}

var app = builder.Build();

app.UseSwagger();
app.UseSwaggerUI(c => c.SwaggerEndpoint("/swagger/v1/swagger.json", "EvolveChat API v1"));
app.MapControllers();
app.MapGet("/health", () => Results.Json(new { status = "healthy" }));

app.Run();

// Expose for WebApplicationFactory in tests (G1.3).
public partial class Program { }
