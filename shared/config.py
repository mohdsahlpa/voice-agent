import os

class Settings:
    REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
    
    STT_SERVICE_URL = os.getenv("STT_SERVICE_URL", "http://localhost:8001")
    LLM_SERVICE_URL = os.getenv("LLM_SERVICE_URL", "http://localhost:8002")
    TTS_SERVICE_URL = os.getenv("TTS_SERVICE_URL", "http://localhost:8003")
    
    # Ollama settings
    OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma2:9b")

settings = Settings()