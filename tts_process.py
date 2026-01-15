# tts_process.py
import sys
import pyttsx3

text = sys.argv[1]
voice_id = sys.argv[2]
rate = int(sys.argv[3])
volume = float(sys.argv[4])

engine = pyttsx3.init('sapi5')
engine.setProperty('voice', voice_id)
engine.setProperty('rate', rate)
engine.setProperty('volume', volume)

engine.say(text)
engine.runAndWait()
engine.stop()
