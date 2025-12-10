from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
import httpx
import os
import sys
import json

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from shared.models.api_schemas import GenerateRequest
from shared.config import settings

app = FastAPI(title="LLM Service")

@app.post("/generate")
async def generate(request: GenerateRequest):
    # This endpoint now returns a StreamingResponse
    async def stream_generator():
        async with httpx.AsyncClient() as client:
            try:
                system_prompt = "You are a polite institutional receptionist."
                full_prompt = f"{system_prompt}\n\nUser: {request.prompt}\nReceptionist:"
                
                payload = {
                    "model": settings.OLLAMA_MODEL,
                    "prompt": full_prompt,
                    "stream": True # Enable Streaming
                }
                
                async with client.stream("POST", f"{settings.OLLAMA_URL}/api/generate", json=payload, timeout=60.0) as response:
                    async for chunk in response.aiter_lines():
                        if chunk:
                            try:
                                data = json.loads(chunk)
                                token = data.get("response", "")
                                if token:
                                    yield token
                                if data.get("done", False):
                                    break
                            except json.JSONDecodeError:
                                continue
            except Exception as e:
                yield f"Error: {str(e)}"

    return StreamingResponse(stream_generator(), media_type="text/plain")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
