from utils.audio import speak
from utils.vision import capture_image, read_text_from_image
from utils.gemma import ask_gemma
from utils.logging_utils import log_event
from utils.conversation import final_prompt  # This holds user question

def read_menu_flow():
    speak("Hold the camera up to the menu and press S when ready.")
    filename = capture_image("menu")
    text = read_text_from_image(filename)

    if not text:
        speak("Sorry, I couldn't read anything from that image.")
        return

    speak("Thanks. Processing menu for your dietary needs...")

    # Combine dietary rules with user prompt
    base_diet = (
        "I am a vegan user who avoids caffeine and needs to watch my cholesterol. "
        "I want food that matches these needs and is also affordable."
    )

    # Use final_prompt from voice input
    full_prompt = f"""
{base_diet}

User asked: {final_prompt}

Here is the restaurant menu:

{text}

Please list 3 options that best fit my dietary requirements. Mention the name, a short description, and the price.
"""

    log_event("📄 Final menu prompt sent to Gemini:\n" + full_prompt)
    response = ask_gemma(full_prompt)
    speak(response)
