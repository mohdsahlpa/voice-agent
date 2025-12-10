from pydantic import BaseModel
from typing import Optional

# STT Models
class TranscribeResponse(BaseModel):
    transcript: str

# LLM Models
class GenerateRequest(BaseModel):
    prompt: str

class GenerateResponse(BaseModel):
    response: str

# TTS Models
class SynthesizeRequest(BaseModel):
    text: str

# Gateway Models
class JobStatusResponse(BaseModel):
    job_id: str
    status: str
    transcript: Optional[str] = None
    response_text: Optional[str] = None
    message: Optional[str] = None
