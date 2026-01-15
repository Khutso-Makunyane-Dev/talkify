# tts_worker.py
from PySide6.QtCore import QThread, Signal
import pyttsx3

class TTSWorker(QThread):
    finished = Signal()

    def __init__(self, text, voice_id=None, rate=160, volume=1.0):
        super().__init__()
        self.text = text
        self.voice_id = voice_id
        self.rate = rate
        self.volume = volume
        self._stop_flag = False

    def run(self):
        try:
            engine = pyttsx3.init('sapi5')
            if self.voice_id:
                engine.setProperty('voice', self.voice_id)
            engine.setProperty('rate', self.rate)
            engine.setProperty('volume', self.volume)

            # Split text into chunks
            chunks = [c.strip() for c in self.text.replace('\n', ' ').split('.') if c.strip()]

            for chunk in chunks:
                if self._stop_flag:
                    engine.stop()
                    break
                engine.say(chunk)
                engine.runAndWait()
                if self._stop_flag:
                    engine.stop()
                    break

            engine.stop()
        except Exception as e:
            print("TTS Error:", e)

        self.finished.emit()

    def stop(self):
        self._stop_flag = True
