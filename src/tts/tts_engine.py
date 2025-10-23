import pyttsx3

# Initialize pyttsx3 globally
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
