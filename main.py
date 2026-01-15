# main.py
import sys
import pyttsx3
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QThread
from main_ui import Ui_MainWindow


class TTSWorker(QThread):
    def __init__(self, text, voice_id, rate, volume):
        super().__init__()
        self.text = text
        self.voice_id = voice_id
        self.rate = rate
        self.volume = volume
        self.engine = None

    def run(self):
        self.engine = pyttsx3.init('sapi5')
        self.engine.setProperty('voice', self.voice_id)
        self.engine.setProperty('rate', self.rate)
        self.engine.setProperty('volume', self.volume)
        self.engine.say(self.text)
        self.engine.runAndWait()

    def stop(self):
        if self.engine:
            self.engine.stop()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.tts_thread = None

        # Populate voices
        engine = pyttsx3.init('sapi5')
        for voice in engine.getProperty('voices'):
            self.ui.voiceComboBox.addItem(voice.name, voice.id)
        engine.stop()

        # Sliders
        self.ui.volumeSlider.setValue(100)
        self.ui.rateSlider.setValue(160)

        # Buttons
        self.ui.convertbtn.clicked.connect(self.convert_text)
        self.ui.playbtn_2.clicked.connect(self.play_audio)
        self.ui.stopbtn.clicked.connect(self.stop_audio)

        self.ui.stopbtn.setEnabled(False)

        # Theme buttons
        self.ui.darkModeBtn.clicked.connect(self.set_dark_mode)
        self.ui.lightModeBtn.clicked.connect(self.set_light_mode)

        self.set_dark_mode()

    # ======================
    # TTS FUNCTIONS
    # ======================
    def convert_text(self):
        text = self.ui.textArea.toPlainText().strip()
        if text:
            print("Text ready")

    def play_audio(self):
        text = self.ui.textArea.toPlainText().strip()
        if not text:
            return

        self.stop_audio()

        voice_id = self.ui.voiceComboBox.currentData()
        rate = self.ui.rateSlider.value()
        volume = self.ui.volumeSlider.value() / 100

        self.tts_thread = TTSWorker(text, voice_id, rate, volume)
        self.tts_thread.finished.connect(self.on_finished)
        self.tts_thread.start()

        self.ui.playbtn_2.setEnabled(False)
        self.ui.stopbtn.setEnabled(True)

    def stop_audio(self):
        if self.tts_thread and self.tts_thread.isRunning():
            self.tts_thread.stop()
            self.tts_thread.terminate()
            self.tts_thread = None

        self.ui.playbtn_2.setEnabled(True)
        self.ui.stopbtn.setEnabled(False)

    def on_finished(self):
        self.ui.playbtn_2.setEnabled(True)
        self.ui.stopbtn.setEnabled(False)

    # ======================
    # THEMES
    # ======================
    def set_dark_mode(self):
        self.setStyleSheet("""
            QMainWindow { background-color: #2e2e2e; }
            QPlainTextEdit {
                background-color: #1e1e1e;
                color: white;
                border: 1px solid #555;
            }
            QPushButton {
                color: white;
                background: transparent;
                border: 1px solid #555;
                border-radius: 5px;
            }
            QComboBox {
                color: white;
                border: 1px solid #555;
                background: transparent;
            }
        """)

    def set_light_mode(self):
        self.setStyleSheet("""
            QMainWindow { background-color: #f0f0f0; }
            QPlainTextEdit {
                background-color: white;
                color: black;
                border: 1px solid #ccc;
            }
            QPushButton {
                color: black;
                background: transparent;
                border: 1px solid #ccc;
                border-radius: 5px;
            }
            QComboBox {
                color: black;
                border: 1px solid #ccc;
                background: transparent;
            }
        """)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
