# tts_engine.py
import pyttsx3

class TextToSpeech:
    def __init__(self):
        self.engine = pyttsx3.init('sapi5')
        self.engine.setProperty("rate", 160)
        self.engine.setProperty("volume", 1.0)

        # Select first available voice
        voices = self.engine.getProperty('voices')
        if voices:
            self.engine.setProperty('voice', voices[0].id)
            print("Using voice:", voices[0].name)
        else:
            print("⚠️ No TTS voices found! Install at least one SAPI5 voice.")

    def speak(self, text):
        if text.strip():
            self.engine.say(text)
            self.engine.runAndWait()  # blocking call

    def stop(self):
        self.engine.stop()
