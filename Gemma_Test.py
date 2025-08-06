# gemma_test.py
from utils.gemma import ask_gemma

prompt = "Explain the safest way to cross a road at a crosswalk."
response = ask_gemma(prompt)
print("Gemma:", response)
