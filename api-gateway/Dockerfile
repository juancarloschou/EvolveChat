# EvolveChat API Gateway
FROM mcr.microsoft.com/dotnet/aspnet:8.0 AS base
WORKDIR /app
EXPOSE 8080

FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src
COPY EvolveChat.ApiGateway.csproj .
RUN dotnet restore EvolveChat.ApiGateway.csproj
COPY . .
# Build only the API project (not the solution) so Docker image does not depend on test project
RUN dotnet build EvolveChat.ApiGateway.csproj -c Release -o /app/build

FROM build AS publish
RUN dotnet publish EvolveChat.ApiGateway.csproj -c Release -o /app/publish /p:UseAppHost=false

FROM base AS final
WORKDIR /app
COPY --from=publish /app/publish .
ENV ASPNETCORE_URLS=http://+:8080
ENTRYPOINT ["dotnet", "EvolveChat.ApiGateway.dll"]
