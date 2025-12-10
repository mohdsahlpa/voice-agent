# Voice Agent Microservices System

A complete microservice-based voice-agent system using FastAPI. The system accepts audio files, transcribes them, generates an LLM response via Ollama, and returns synthesized speech.

## Architecture

- **Gateway Service** (`:8000`): Orchestrates the workflow, handles uploads, and manages state via Redis.
- **STT Service** (`:8001`): Handles Speech-to-Text (Mock/Wrapper capable of running Whisper).
- **LLM Service** (`:8002`): Interface to local Ollama instance (`:11434`).
- **TTS Service** (`:8003`): Text-to-Speech (Mock/Wrapper capable of running Coqui/Piper).
- **Redis**: Stores job state and intermediate results.

## Prerequisites

1. **Docker Desktop** installed.
2. **Ollama** installed and running locally (`ollama serve`).
   - Pull a model: `ollama pull llama3` (or update `OLLAMA_MODEL` in `docker-compose.yml` if using `mistral` etc).

## Running the System

1. Navigate to the project directory:
   ```powershell
   cd project
   ```

2. Start the services:
   ```powershell
   docker-compose up --build
   ```

3. The API will be available at `http://localhost:8000`.

## API Usage

### Process Audio

Upload an audio file to get a spoken response.

**Command:**
```bash
curl -X POST "http://localhost:8000/process-audio" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@/path/to/your/input.wav" \
  --output response.wav
```

### Check Status (Optional)

If you modify the gateway to return `job_id` instead of waiting, you can check status:

```bash
curl "http://localhost:8000/status/<job_id>"
```

## Development

- **Shared Code**: `shared/` contains config and Pydantic models used by all services.
- **Microservices**: Each service has its own folder with `main.py`, `Dockerfile`, and `requirements.txt`.

### Adding Real Models

- **STT**: Edit `stt_service/stt_engine.py` to initialize `whisper` and run inference.
- **TTS**: Edit `tts_service/tts_engine.py` to initialize `coqui-tts` or `pyttsx3`.
