# utils/location_flow.py
from utils.audio import speak
from utils.gemma import ask_gemma
from utils.gps import get_location

def location_query_flow():
    speak("Let me check your location...")

    try:
        coords = get_location()
        lat = coords.get("lat")
        lon = coords.get("lon")

        if lat is None or lon is None:
            speak("Sorry, I couldn't determine your location.")
            return

        prompt = (
            f"I'm at latitude {lat} and longitude {lon} in Namibia. "
            "Please tell me what town or major landmark is closest to these coordinates, "
            "and roughly how far I might be from it."
        )

        response = ask_gemma(prompt)
        speak(response)
        print("🧠 Gemma response:", response)


    except Exception as e:
        print(f"❌ Location query error: {e}")
        speak("Sorry, something went wrong while checking your location.")
