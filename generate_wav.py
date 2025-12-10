import wave
import math
import struct

def create_sample_wav(filename="input.wav", duration=5.0):
    sample_rate = 44100
    frequency = 440.0 # A4 note
    num_samples = int(sample_rate * duration)
    
    with wave.open(filename, 'wb') as wav_file:
        wav_file.setnchannels(1) 
        wav_file.setsampwidth(2) 
        wav_file.setframerate(sample_rate)
        
        data = []
        for i in range(num_samples):
            t = float(i) / sample_rate
            value = int(32767.0 * math.sin(2.0 * math.pi * frequency * t))
            data.append(struct.pack('<h', value))
        
        wav_file.writeframes(b''.join(data))
    print(f"Generated {filename}")

if __name__ == "__main__":
    create_sample_wav()
