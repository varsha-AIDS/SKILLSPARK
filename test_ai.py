
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not API_KEY:
    print("API key not found!")
else:
    try:
        client = genai.Client(api_key=API_KEY)

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents="Reply with: Gemini connection successful!"
        )

        print("SUCCESS! Gemini API is connected.")
        print("Gemini response:", response.text)

    except Exception as e:
        print("API Connection Failed!")
        print("Error:", e)
