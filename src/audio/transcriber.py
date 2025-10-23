import whisper
import torch

# Initialize Whisper model globally
model = whisper.load_model("medium")

def transcribe_audio(audio_data):
    # Convert numpy array to torch tensor
    audio_tensor = torch.tensor(audio_data)

    # Transcribe using Whisper
    result = model.transcribe(audio_tensor, fp16=False)
    detected_language = result.get("language")
    return result["text"].lower().strip(), detected_language  # Normalize text
