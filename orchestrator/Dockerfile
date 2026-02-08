# GodAI Orchestrator
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .
COPY services/ services/

ENV LLM_BASE_URL=http://llm-runtime:8080
ENV MEMORY_ENGINE_URL=http://memory-engine:5001
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
