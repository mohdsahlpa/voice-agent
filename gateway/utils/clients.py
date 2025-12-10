import httpx
from shared.config import settings
from shared.models.api_schemas import GenerateRequest, SynthesizeRequest

import os

class ServiceClient:
    async def transcribe_audio(self, file_path: str, filename: str) -> str:
        async with httpx.AsyncClient() as client:
            with open(file_path, "rb") as f:
                files = {"file": (filename, f, "audio/wav")}
                response = await client.post(f"{settings.STT_SERVICE_URL}/transcribe", files=files, timeout=60.0)
                response.raise_for_status()
                return response.json()["transcript"]

    async def generate_response(self, prompt: str) -> str:
        async with httpx.AsyncClient() as client:
            request = GenerateRequest(prompt=prompt)
            # Use jsonable_encoder or just dict() if using Pydantic v2 properly, but here .dict() or model_dump()
            # Depending on pydantic version. Assuming v1/v2 compat or v1.
            # Using .dict() for safety with older fastapi/pydantic envs often found in default templates
            json_body = request.dict() 
            response = await client.post(f"{settings.LLM_SERVICE_URL}/generate", json=json_body, timeout=60.0)
            response.raise_for_status()
            return response.json()["response"]

    async def synthesize_speech(self, text: str) -> bytes:
        async with httpx.AsyncClient() as client:
            request = SynthesizeRequest(text=text)
            json_body = request.dict()
            response = await client.post(f"{settings.TTS_SERVICE_URL}/synthesize", json=json_body, timeout=60.0)
            response.raise_for_status()
            return response.content
