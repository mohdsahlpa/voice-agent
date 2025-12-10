from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import sys
import os
import asyncio
import httpx
import uuid
import shutil

# Add project root needed for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from gateway.utils.clients import ServiceClient
from shared.config import settings

app = FastAPI(title="Voice Agent Streaming Gateway")
service_client = ServiceClient()

@app.websocket("/ws/call")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("Client connected")
    
    # 1. State: Accumulate audio until client says stop/silence (Simplified: assume client sends raw bytes, then a text "END")
    # In a real VAD setup, we would analyze the stream.
    # For this prototype: Client sends binary audio chunks. Client sends text "END_OF_SPEECH" to trigger reply.
    
    job_id = str(uuid.uuid4())
    temp_audio_file = f"temp_stream_{job_id}.wav"
    
    try:
        # Step 1: Buffering Phase
        with open(temp_audio_file, "wb") as buffer:
            while True:
                message = await websocket.receive()
                if "bytes" in message:
                    buffer.write(message["bytes"])
                elif "text" in message:
                    if message["text"] == "END_OF_SPEECH":
                        break
        
        await websocket.send_text("STATUS: Transcribing...")
        
        # Step 2: Transcribe (Batched STT)
        # We reuse the existing REST call because STT is still batched
        transcript = await service_client.transcribe_audio(temp_audio_file, "user_input.wav")
        await websocket.send_text(f"TRANSCRIPT: {transcript}")
        
        # Step 3: LLM Streaming + TTS Streaming Pipeline
        await websocket.send_text("STATUS: Thinking & Speaking...")
        
        # We need a smarter way to "stream" sentence-by-sentence.
        # Approach: Stream text from LLM. buffer until we hit a punctuation (., !, ?). Send that sentence to TTS. Stream audio back.
        
        async with httpx.AsyncClient() as client:
            llm_payload = {
                "prompt": transcript
            }
            # Start LLM Stream
            async with client.stream("POST", f"{settings.LLM_SERVICE_URL}/generate", json=llm_payload) as llm_response:
                buffer_sentence = ""
                async for chunk in llm_response.aiter_text():
                    buffer_sentence += chunk
                    
                    # Cheesy sentence detection
                    if any(p in chunk for p in [".", "!", "?", "\n"]):
                        if len(buffer_sentence.strip()) > 5:
                            print(f"Synthesizing: {buffer_sentence}")
                            await websocket.send_text(f"TEXT_CHUNK: {buffer_sentence}")
                            
                            # Call TTS (returns a stream/bytes)
                            # We need to act as a client to the streaming TTS
                            tts_payload = {"text": buffer_sentence}
                            async with client.stream("POST", f"{settings.TTS_SERVICE_URL}/synthesize", json=tts_payload) as tts_response:
                                async for audio_chunk in tts_response.aiter_bytes():
                                    await websocket.send_bytes(audio_chunk)
                            
                            buffer_sentence = ""
                
                # Process remaining
                if buffer_sentence.strip():
                     await websocket.send_text(f"TEXT_CHUNK: {buffer_sentence}")
                     tts_payload = {"text": buffer_sentence}
                     async with client.stream("POST", f"{settings.TTS_SERVICE_URL}/synthesize", json=tts_payload) as tts_response:
                        async for audio_chunk in tts_response.aiter_bytes():
                            await websocket.send_bytes(audio_chunk)

        await websocket.send_text("STATUS: COMPLETED")
        await websocket.close()
        
    except WebSocketDisconnect:
        print("Client disconnected")
    except Exception as e:
        print(f"Error: {e}")
        # await websocket.send_text(f"ERROR: {str(e)}") # Might be closed
    finally:
        if os.path.exists(temp_audio_file):
            os.remove(temp_audio_file)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
