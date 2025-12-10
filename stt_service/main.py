from fastapi import FastAPI, UploadFile, File, HTTPException
import shutil
import os
import uuid
import sys

# Add project root to sys.path to import shared
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from shared.models.api_schemas import TranscribeResponse
from stt_engine import STTEngine

app = FastAPI(title="STT Service")

engine = STTEngine()

@app.on_event("startup")
async def startup_event():
    print("Loading STT model...")
    engine.load_model()
    print("STT model loaded.")

@app.post("/transcribe", response_model=TranscribeResponse)
async def transcribe(file: UploadFile = File(...)):
    filename = f"temp_{uuid.uuid4()}.wav"
    try:
        with open(filename, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        transcript = engine.transcribe(filename)
        return TranscribeResponse(transcript=transcript)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(filename):
            os.remove(filename)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
