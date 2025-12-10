FROM python:3.9-slim

WORKDIR /app

COPY stt_service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY stt_service /app/stt_service
COPY shared /app/shared

# Set PYTHONPATH to include /app so imports work
ENV PYTHONPATH=/app

CMD ["uvicorn", "stt_service.main:app", "--host", "0.0.0.0", "--port", "8001"]
