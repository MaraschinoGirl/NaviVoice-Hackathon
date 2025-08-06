from fuzzywuzzy import fuzz
from utils.audio import record_audio, transcribe_audio, speak
from utils.gemma import ask_gemma
from utils.vision_flows import (
    read_menu_flow,
    check_ingredients_flow,
    check_crossing_scene,
    store_shelf_description,
)
from utils.location_flow import location_query_flow

# Define accepted wake words
wake_words = ["navigator", "navi voice", "hey navigator"]

def is_wake_word(text):
    text = text.lower()
    for word in wake_words:
        if fuzz.partial_ratio(text, word) > 80:
            return True
    return False

# Flexible intent matcher
def matches_any(text, keywords, threshold=80):
    return any(fuzz.partial_ratio(text, kw) > threshold for kw in keywords)

if __name__ == "__main__":
    print("👂 Listening for wake word...")

    # Loop until wake word is heard
    while True:
        filename = record_audio(duration=3)
        prompt = transcribe_audio(filename)
        print(f"🗣️ You said: {prompt}")

        if is_wake_word(prompt):
            speak("I'm listening. How can I help?")
            break

    # Capture voice command with up to 3 retries
    MAX_RETRIES = 3
    tries = 0
    final_prompt = ""

    while not final_prompt.strip() and tries < MAX_RETRIES:
        filename = record_audio(duration=5)
        final_prompt = transcribe_audio(filename)
        if not final_prompt.strip():
            speak("Sorry, I didn’t catch that. Please try again.")
            tries += 1

    if not final_prompt.strip():
        speak("I’m still having trouble understanding. Please restart when ready.")
        exit()

    print(f"🗣️ Final prompt: {final_prompt}")
    prompt_lower = final_prompt.lower()

    # Route to specific flows based on fuzzy intent match
    if matches_any(prompt_lower, ["menu", "read the menu", "what should i eat"]):
        read_menu_flow(final_prompt)

    elif matches_any(prompt_lower, ["ingredient", "ingredients", "can i eat", "is this safe", "safe to eat"]):
        check_ingredients_flow()

    elif matches_any(prompt_lower, ["cross", "traffic light", "pedestrian", "safe to cross", "can i cross"]):
        check_crossing_scene()

    elif matches_any(prompt_lower, ["shelf", "what's in front", "what is on the shelf", "cans", "products on shelf"]):
        store_shelf_description()

    elif matches_any(prompt_lower, ["location", "how far", "where am i", "what's nearby", "nearby places"]):
        location_query_flow()

    else:
        # Fallback to general Gemini response
        response = ask_gemma(final_prompt)
        print(f"🤖 Gemma says: {response}")
        speak(response)
