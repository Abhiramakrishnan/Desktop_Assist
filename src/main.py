import asyncio
from src.audio.recorder import record_audio
from src.audio.transcriber import transcribe_audio
from src.Operations.commandHandler import handle_command
from src.tts.tts_engine import speak

async def record_and_process_audio():
    print("Listening...")

    # Record audio
    audio_data = record_audio()
    # Transcribe audio using Whisper
    user_text, detected_language = transcribe_audio(audio_data)
    print(f"Detected language: {detected_language}")
    print(f"Transcribed Text: {user_text}")


    # Handle the command or send it to Rasa
    response = await handle_command(user_text)

    # Speak the response using pyttsx3
    speak(response)

if __name__ == "__main__":
    asyncio.run(record_and_process_audio())
