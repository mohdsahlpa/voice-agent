FROM python:3.9-slim

WORKDIR /app

COPY tts_service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY tts_service /app/tts_service
COPY shared /app/shared

ENV PYTHONPATH=/app

CMD ["uvicorn", "tts_service.main:app", "--host", "0.0.0.0", "--port", "8003"]
