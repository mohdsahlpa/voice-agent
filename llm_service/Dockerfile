FROM python:3.9-slim

WORKDIR /app

COPY llm_service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY llm_service /app/llm_service
COPY shared /app/shared

ENV PYTHONPATH=/app

CMD ["uvicorn", "llm_service.main:app", "--host", "0.0.0.0", "--port", "8002"]
