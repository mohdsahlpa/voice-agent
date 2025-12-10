from fastapi import FastAPI, HTTPException, Body
from fastapi.responses import StreamingResponse
import os
import sys
import io
import math
import struct
import time

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from shared.models.api_schemas import SynthesizeRequest
from tts_engine import TTSEngine

app = FastAPI(title="TTS Service")

engine = TTSEngine()

@app.on_event("startup")
async def startup_event():
    engine.load_model()

@app.post("/synthesize")
async def synthesize(request: SynthesizeRequest):
    # For a real streaming TTS (like Coqui XTTS streaming), we would yield bytes chunk by chunk.
    # Our Mock Engine generates a full file. To simulate streaming, we will yield the WAV file in chunks.
    # In a real impl, this would be: `for audio_chunk in tts.stream(text): yield audio_chunk`
    
    audio_full = engine.synthesize(request.text)
    
    async def audio_streamer():
        chunk_size = 1024
        # Simulate processing time per sentence
        time.sleep(0.1) 
        for i in range(0, len(audio_full), chunk_size):
            yield audio_full[i:i+chunk_size]
            # Optional: tiny sleep to simulate real-time generation if it were too fast
            # await asyncio.sleep(0.01)

    return StreamingResponse(audio_streamer(), media_type="audio/wav")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
