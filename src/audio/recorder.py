import sounddevice as sd
import numpy as np


def record_audio(duration=5, sample_rate=16000):
    audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype=np.int16)
    sd.wait()

    # Convert audio to floating point and normalize
    audio_data = np.squeeze(audio)
    return audio_data.astype(np.float32) / 32768.0  # Normalize to [-1, 1]
