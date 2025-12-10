import asyncio
import websockets
import sys

async def test_call():
    uri = "ws://localhost:8000/ws/call"
    input_file = "input.wav" # Ensure this exists
    
    if len(sys.argv) > 1:
        input_file = sys.argv[1]

    async with websockets.connect(uri) as websocket:
        print("Connected to Voice Agent...")
        
        # 1. Stream Audio
        print(f"Sending audio: {input_file}")
        with open(input_file, "rb") as f:
            while True:
                chunk = f.read(1024 * 4) # 4KB chunks
                if not chunk:
                    break
                await websocket.send(chunk)
                await asyncio.sleep(0.01) # Simulate real-time
        
        # 2. End Signal
        await websocket.send("END_OF_SPEECH")
        print("Sent END_OF_SPEECH. Waiting for response...")
        
        # 3. Receive Stream
        output_audio = open("streamed_response.wav", "wb")
        
        try:
            while True:
                message = await websocket.recv()
                if isinstance(message, str):
                    print(f"[Server]: {message}")
                    if "STATUS: COMPLETED" in message:
                        break
                elif isinstance(message, bytes):
                    # print(f"Received audio chunk: {len(message)} bytes")
                    output_audio.write(message)
        except websockets.exceptions.ConnectionClosed:
            print("Connection closed.")
        finally:
            output_audio.close()
            print("Response saved to streamed_response.wav")

if __name__ == "__main__":
    # You need 'websockets' pip install websockets
    try:
        asyncio.run(test_call())
    except KeyboardInterrupt:
        pass
