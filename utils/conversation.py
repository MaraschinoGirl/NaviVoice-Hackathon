# utils/conversation.py
from utils.audio import transcribe_audio, speak
from utils.gemma import ask_gemma

def confirm_continue():
    speak("Would you like to ask something else?")
    response = transcribe_audio()
    if response.lower() in ["no", "nah", "nope", "exit", "stop"]:
        speak("Okay, ending the session.")
        return False
    elif response.lower() in ["yes", "yeah", "sure", "ok", "continue"]:
        return True
    else:
        speak("I didn’t quite catch that. Let’s try again.")
        return confirm_continue()
