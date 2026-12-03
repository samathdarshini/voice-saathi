
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Get Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing")

# Connect to Gemini
client = genai.Client(api_key=GEMINI_API_KEY)

# Ask Gemini
def ask_gemini(message: str):

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=message
        )

        return response.text

    except Exception as e:
        print("Gemini Error:", e)
        return "Sorry, I could not process your request. Please try again."
