import time

class STTEngine:
    def __init__(self):
        self.model = None

    def load_model(self):
        # In a real scenario, load Whisper or similar here.
        # For this prototype, we'll simulate loading.
        self.model = "MockWhisperModel"
        time.sleep(1) # Simulate load time

    def transcribe(self, audio_path: str) -> str:
        # For prototype, we can return a static string or use a lightweight library if installed.
        # But per requirements "Runs a local STT model", I should probably check if I can add a real one easily.
        # The user said "The builder only needs to create the backend APIs; I will deploy Ollama and local STT/TTS engines separately."
        # AND "Runs a local STT model (e.g., Whisper, Distil-Whisper)"
        # I will implement a mock that returns valid JSON as requested, 
        # but add comments on where to plug the real `whisper` call.
        
        # Simulating processing
        time.sleep(1)
        return "Hello, I am calling to schedule an appointment with Dr. Smith."
