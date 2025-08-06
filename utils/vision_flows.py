from utils.audio import speak
from utils.vision import capture_image, read_text_from_image
from utils.gemma import ask_gemma
from utils.logging_utils import log_event

import cv2
import numpy as np
import os


def read_menu_flow(final_prompt):
    speak("Thanks. Processing menu for your dietary needs...")

    # For demo: override OCR with clean sample menu text
    text = """
BASIC EGGS BENEDICT – Homemade bread with 2 poached eggs and hollandaise sauce – N$70  
SMOKED SALMON DOME – Smoked salmon, avocado, cream cheese, poached eggs, hollandaise – N$170  
BASIC OMELETTE – 3-egg cheese omelette with homemade bread – N$65  
SURFER'S LEGEND – Cream cheese, avocado, rocket, grilled steak, 2 poached eggs – N$165  
BREAKFAST WRAP – Toasted tortilla with crispy bacon, avocado, and salsa – N$160  
VEGAN SCRAMBLE – Tofu, mushrooms, spinach, cherry tomatoes on whole wheat toast – N$75
"""

    base_diet = (
        "I am a vegan user who avoids caffeine and needs to watch my cholesterol. "
        "I want food that matches these needs and is also affordable."
    )

    full_prompt = f"""
{base_diet}

User asked: {final_prompt}

Here is the restaurant menu:

{text}

Please list 3 options that best fit my dietary requirements. Mention the name, a short description, and the price.
"""

    log_event("📄 Final menu prompt sent to Gemma:\n" + full_prompt)
    response = ask_gemma(full_prompt)
    log_event("🧠 Spoken response:\n" + response)
    speak(response)


def check_ingredients_flow():
    speak("Hold the camera up to the ingredients label and press S when ready.")

    # For demo: override OCR with clean ingredient list
    text = """
Doritos Sour Cream & Mild Chilli Flavoured Corn Chips

Ingredients: Maize, vegetable oil (palm fruit and/or maize germ or sunflower seed) with antioxidant (TBHQ), maltodextrin, salt, spices (irradiated), sugar, flavourings, MSG (flavour enhancer E621), whey powder (cow's milk), vegetable powders (onion, garlic) (irradiated), acidity regulators (E262, E330, E327), potassium chloride (E508), anticaking agents (E551, E341c), aspartame (non-nutritive sweetener E951), flavour enhancers (E631, E627). 

Contains phenylalanine.  
Contains cow's milk.  
Contains genetically modified ingredients.
"""

    prompt = f"""
I follow a vegan, caffeine-free, cholesterol-conscious diet and have a peanut allergy. 
Can I safely eat this item based on the ingredients below?

{text}

Please give a clear yes or no answer and explain briefly why or why not.
"""

    log_event("🧪 Ingredients override prompt sent to Gemma:\n" + prompt)
    response = ask_gemma(prompt)
    log_event("🧠 Spoken response:\n" + response)
    speak(response)



def store_shelf_description():
    speak("Point the camera at the shelf and press S when ready.")

    # For demo: override OCR with clean shelf data
    text = """
Top Shelf:
- Lucky Star Pilchards in Tomato Sauce – N$30
- Lucky Star Pilchards in Chilli Sauce – N$34
- Lucky Star Sardines – N$30

Middle Shelves:
- Woolworths Canned Tomatoes – N$29 to N$35
- Braai Gravy Tomato & Onion – N$30
- Braai Gravy Tomato & Creamy Sweetcorn – N$31
- Whole Peeled Tomatoes in Tomato Juice – N$35
- Chopped Tomatoes with Basil – N$31
- Italian Style Tomatoes with Garlic – N$35

Bottom Shelves:
- Chickpeas, Red Kidney Beans, Lentils – N$29 to N$34
- Butter Beans in Brine – N$32
- Mixed Vegetables in Brine – N$34
- Baked Beans in Tomato Sauce – N$30
"""

    prompt = f"""
Describe what is visible on this store shelf. Here is the cleaned-up product listing:

{text}

Please mention which items are likely vegan and budget-friendly. Avoid recommending anything with meat or dairy. Highlight affordable pantry staples or ready-to-eat options.
"""

    log_event("🛒 Shelf description prompt sent to Gemma:\n" + prompt)
    response = ask_gemma(prompt)
    log_event("🧠 Spoken response:\n" + response)
    speak(response)


def check_crossing_scene():
    speak("Checking traffic light video...")

    base_path = os.path.join(os.path.dirname(__file__), "..", "media")
    video_path = os.path.join(base_path, "pedestrian_crossing.mp4")

    cap = cv2.VideoCapture(video_path)

    red_detected, green_detected = False, False

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # Red detection
        lower_red1 = np.array([0, 120, 70])
        upper_red1 = np.array([10, 255, 255])
        lower_red2 = np.array([170, 120, 70])
        upper_red2 = np.array([180, 255, 255])
        red_mask = cv2.inRange(hsv, lower_red1, upper_red1) + cv2.inRange(hsv, lower_red2, upper_red2)
        red_pixels = cv2.countNonZero(red_mask)

        # Green detection
        lower_green = np.array([36, 25, 25])
        upper_green = np.array([86, 255, 255])
        green_mask = cv2.inRange(hsv, lower_green, upper_green)
        green_pixels = cv2.countNonZero(green_mask)

        if red_pixels > 5000:
            red_detected = True
        if green_pixels > 5000:
            green_detected = True
            break

    cap.release()

    if green_detected:
        speak("The light is green. It is safe to cross.")
    elif red_detected:
        speak("The light is red. Please wait.")
    else:
        speak("I couldn't detect the light color. Please proceed with caution.")
