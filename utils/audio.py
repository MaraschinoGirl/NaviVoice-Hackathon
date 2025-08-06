import sounddevice as sd
import wave
import numpy as np
import whisper
import pyttsx3
import os
from utils.logging_utils import log_event  # For logging spoken output
# Set ffmpeg path
os.environ["PATH"] += os.pathsep + r"C:\Users\lesle\Downloads\ffmpeg-2025-07-31-git-119d127d05-essentials_build\ffmpeg-2025-07-31-git-119d127d05-essentials_build\bin"

# Load Whisper model once
print("🧠 Loading Whisper model...")
model = whisper.load_model("base")
print("✅ Whisper model loaded.")

def record_audio(duration=5, filename="output.wav"):
    fs = 44100
    print("🎙️ Speak now...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()

    with wave.open(filename, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(fs)
        wf.writeframes(recording.tobytes())

    print(f"✅ Saved recording to {filename}")
    return filename

def transcribe_audio(filename="output.wav"):
    print("🧠 Transcribing...")
    result = model.transcribe(filename)
    text = result["text"].strip()
    print(f"📝 Transcribed text: {text}")
    return text

import pyttsx3
from utils.logging_utils import log_event
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

