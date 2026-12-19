
# ==========================================
# SkillSpark - AI Challenge Generator
# Member 2
# File: ai_engine.py
# ==========================================

import os
import json

from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Get Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

# Choose Gemini model
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


# ------------------------------------------
# 1. Validate API Key and Connect Gemini
# ------------------------------------------

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. "
        "Please add it to your .env file."
    )

client = genai.Client(api_key=API_KEY)


# ------------------------------------------
# 2. Supported Categories and Difficulties
# ------------------------------------------

SUPPORTED_CATEGORIES = [
    "Python",
    "Communication",
    "Aptitude",
    "General Knowledge"
]

SUPPORTED_DIFFICULTIES = [
    "Easy",
    "Medium",
    "Hard"
]


# ------------------------------------------
# 3. Main Challenge Generation Function
# ------------------------------------------

def generate_challenge(category, difficulty):

    # Validate category
    if not isinstance(category, str):
        raise ValueError("Category must be a string.")

    if not isinstance(difficulty, str):
        raise ValueError("Difficulty must be a string.")

    category = category.strip()
    difficulty = difficulty.strip()

    # Case-insensitive validation
    category_match = {
        item.lower(): item
        for item in SUPPORTED_CATEGORIES
    }

    difficulty_match = {
        item.lower(): item
        for item in SUPPORTED_DIFFICULTIES
    }

    if category.lower() not in category_match:
        raise ValueError(
            f"Invalid category: {category}. "
            f"Choose from {SUPPORTED_CATEGORIES}"
        )

    if difficulty.lower() not in difficulty_match:
        raise ValueError(
            f"Invalid difficulty: {difficulty}. "
            f"Choose from {SUPPORTED_DIFFICULTIES}"
        )

    # Standardize the input
    category = category_match[category.lower()]
    difficulty = difficulty_match[difficulty.lower()]

    # --------------------------------------
    # 4. Import prompt from Member 3
    # --------------------------------------

    try:
        from prompts import build_challenge_prompt

    except ImportError as error:
        raise ImportError(
            "prompts.py or build_challenge_prompt() "
            "is missing. Please add Member 3's file."
        ) from error

    # --------------------------------------
    # 5. Build AI Prompt
    # --------------------------------------

    try:
        prompt = build_challenge_prompt(
            category,
            difficulty
        )

        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError(
                "Prompt function must return a non-empty string."
            )

    except Exception as error:
        raise RuntimeError(
            f"Prompt creation failed: {error}"
        ) from error

    # --------------------------------------
    # 6. Send Prompt to Gemini API
    # --------------------------------------

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "temperature": 0.8
            }
        )

    except Exception as error:
        raise RuntimeError(
            f"Gemini API request failed: {error}"
        ) from error

    # --------------------------------------
    # 7. Parse Gemini JSON Response
    # --------------------------------------

    try:
        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        result = json.loads(response.text)

    except json.JSONDecodeError as error:
        raise ValueError(
            "Gemini returned invalid JSON."
        ) from error

    except Exception as error:
        raise RuntimeError(
            f"Could not read Gemini response: {error}"
        ) from error

    # --------------------------------------
    # 8. Validate Generated Result
    # --------------------------------------

    if not isinstance(result, dict):
        raise ValueError(
            "Gemini response must be a JSON object."
        )

    required_fields = [
        "question",
        "expected_answer",
        "explanation"
    ]

    for field in required_fields:

        if field not in result:
            raise ValueError(
                f"Gemini response is missing: {field}"
            )

        if not isinstance(result[field], str) or not result[field].strip():
            raise ValueError(
                f"Invalid or empty value for: {field}"
            )

    # Add category and difficulty
    result["category"] = category
    result["difficulty"] = difficulty

    # Return structured dictionary
    return result
