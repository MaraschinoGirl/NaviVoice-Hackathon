# NaviVoice: Voice-Guided Multimodal Assistant for the Visually Impaired

NaviVoice is a privacy-first, offline-capable AI assistant that helps visually impaired users navigate their surroundings using voice, image, and text understanding — powered by **Google Gemma 3n**. It runs locally for real-time interaction without internet dependence, making it ideal for use in remote or low-connectivity environments.

---

## 🔍 Features

- 🎤 **Wake Word + Voice Commands**: Listens for “Navigator” to activate, then accepts natural voice instructions.
- 🧠 **Gemma 3n Integration**: Uses Google’s multimodal model for reasoning over OCR'd image text and voice prompts.
- 📄 **Menu Reading**: Extracts text from menus and recommends items based on a predefined dietary profile (vegan, caffeine-free, low cholesterol).
- 📦 **Ingredient Checker**: Parses ingredient labels to warn users about non-vegan or allergenic contents.
- 🛒 **Shelf Scanner**: Describes what’s on a store shelf, identifying affordable vegan pantry items.
- 🚦 **Traffic Light Detection**: Uses OpenCV and HSV masks to detect red or green pedestrian crossing lights from video.
- 📍 **Location Awareness** *(optional)*: Queries local surroundings using phone-integrated GPS.
- 🗣️ **Text-to-Speech Feedback**: All interactions are spoken back to the user using a natural voice.

---

## 🚀 Getting Started

### 1. Clone the Repo
```bash
git clone https://github.com/MaraschinoGirl/NaviVoice-Hackathon.git
cd NaviVoice-Hackathon
