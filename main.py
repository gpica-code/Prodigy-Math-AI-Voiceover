import random
import time
import pyttsx3
import keyboard
import pytesseract
import cv2
import numpy as np
from PIL import ImageGrab
import openai  # or another LLM API

# ---------- CONFIG ----------
openai.api_key = "YOUR_API_KEY"  # if using OpenAI or another LLM
use_ai_generation = True
ocr_region = (100, 200, 800, 600)  # x1, y1, x2, y2 screen region to capture
# ----------------------------

# Initialize TTS engine
engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 0.9)

# Sample fallback commentary
commentary = [
    "Nice move! That was quick thinking.",
    "Math wizard in action!",
    "You’re crushing these problems!",
    "Keep it up, your skills are leveling up!",
    "That was a tough one, but you nailed it!"
]

def speak(text):
    engine.say(text)
    engine.runAndWait()

def generate_ai_commentary(context_text):
    """Ask an LLM to generate a short, fun commentary line."""
    try:
        response = openai.Completion.create(
            model="text-davinci-003",
            prompt=f"Give me a short, fun, encouraging commentary line for a math game. Context: {context_text}",
            max_tokens=30,
            temperature=0.8
        )
        return response.choices[0].text.strip()
    except Exception as e:
        print("AI generation failed:", e)
        return random.choice(commentary)

def capture_screen_text():
    """Grab a region of the screen and OCR it."""
    img = ImageGrab.grab(bbox=ocr_region)
    img_np = np.array(img)
    gray = cv2.cvtColor(img_np, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)
    return text.strip()

print("Press SPACE for manual commentary, or let OCR trigger automatically. ESC to quit.")

last_text = ""
while True:
    if keyboard.is_pressed("space"):
        # Manual trigger
        context = capture_screen_text()
        line = generate_ai_commentary(context) if use_ai_generation else random.choice(commentary)
        print(f"Bot says: {line}")
        speak(line)
        keyboard.wait("space")

    # Event-based trigger: if new text appears on screen
    current_text = capture_screen_text()
    if current_text and current_text != last_text:
        print("New problem detected:", current_text)
        line = generate_ai_commentary(current_text) if use_ai_generation else random.choice(commentary)
        print(f"Bot says: {line}")
        speak(line)
        last_text = current_text

    if keyboard.is_pressed("esc"):
        print("Exiting...")
        break

    time.sleep(1)
