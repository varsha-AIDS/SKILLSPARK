
import os
import json
import time
import logging

from dotenv import load_dotenv
from google import genai
from google.genai import types


# ----------------------------------
# 1. Configuration
# ----------------------------------

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

API_KEY = (
    os.getenv("GEMINI_API_KEY", "").strip()
    or os.getenv("GOOGLE_API_KEY", "").strip()
)

MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
).strip()

client = genai.Client(api_key=API_KEY) if API_KEY else None


# ----------------------------------
# 2. Default result
# ----------------------------------

def error_result(expected_answer, message):

    return {
        "score": 0,
        "feedback": message,
        "correct_points": [],
        "missing_points": [
            "The answer could not be evaluated."
        ],
        "correct_answer": expected_answer,
        "explanation": "Evaluation was not completed.",
        "improvement_suggestions": [
            "Please try again later."
        ]
    }


# ----------------------------------
# 3. Empty answer handling
# ----------------------------------

def empty_answer_result(expected_answer):

    return {
        "score": 0,
        "feedback": "You have not submitted an answer yet.",
        "correct_points": [],
        "missing_points": [
            "No answer was provided."
        ],
        "correct_answer": expected_answer,
        "explanation": "Please read the question and try answering it.",
        "improvement_suggestions": [
            "Try writing an answer in your own words."
        ]
    }


# ----------------------------------
# 4. Extract JSON response
# ----------------------------------

def extract_json(text):

    text = text.strip()

    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "")

    return json.loads(text.strip())


# ----------------------------------
# 5. Normalize evaluation result
# ----------------------------------

def normalize_result(data, expected_answer):

    score = data.get("score", 0)

    try:
        score = float(score)
        score = max(0, min(10, score))
    except (ValueError, TypeError):
        score = 0

    return {
        "score": score,
        "feedback": str(data.get("feedback", "")),
        "correct_points": data.get("correct_points", []),
        "missing_points": data.get("missing_points", []),
        "correct_answer": str(
            data.get("correct_answer") or expected_answer
        ),
        "explanation": str(data.get("explanation", "")),
        "improvement_suggestions": data.get(
            "improvement_suggestions", []
        )
    }


# ----------------------------------
# 6. Main evaluation function
# ----------------------------------

def evaluate_answer(
    question,
    expected_answer,
    student_answer,
    category
):

    question = str(question or "").strip()
    expected_answer = str(expected_answer or "").strip()
    student_answer = str(student_answer or "").strip()
    category = str(category or "").strip()

    if not question or not expected_answer:
        return error_result(
            expected_answer,
            "Question and expected answer are required."
        )

    if not student_answer:
        return empty_answer_result(expected_answer)

    if not client:
        return error_result(
            expected_answer,
            "Gemini API key is missing. Check your .env file."
        )

    # ----------------------------------
    # 7. Evaluation prompt
    # ----------------------------------

    prompt = f"""
You are an expert educational answer evaluator.

Evaluate the student's answer fairly.

CATEGORY: {category}

QUESTION:
{question}

EXPECTED ANSWER:
{expected_answer}

STUDENT ANSWER:
{student_answer}

Evaluation rules:

1. Give a score from 0 to 10.
2. Evaluate accuracy and relevance.
3. Evaluate understanding and completeness.
4. Accept different wording if the meaning is correct.
5. For Python, consider logical correctness.
6. For Aptitude, consider reasoning and calculations.
7. For Communication, consider clarity, grammar and relevance.
8. For General Knowledge, consider factual correctness.
9. Give constructive and encouraging feedback.
10. Never give full marks to an incorrect answer.

Return ONLY valid JSON in this format:

{{
    "score": 8,
    "feedback": "Good attempt!",
    "correct_points": [
        "Correct point 1"
    ],
    "missing_points": [
        "Missing point 1"
    ],
    "correct_answer": "The correct answer",
    "explanation": "Simple explanation",
    "improvement_suggestions": [
        "Suggestion 1"
    ]
}}
"""

    # ----------------------------------
    # 8. Gemini API with retry
    # ----------------------------------

    response = None

    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.2
                )
            )

            break

        except Exception as e:

            error_message = str(e).upper()

            retryable = any(
                code in error_message
                for code in [
                    "429",
                    "500",
                    "502",
                    "503",
                    "504",
                    "UNAVAILABLE",
                    "RESOURCE_EXHAUSTED"
                ]
            )

            if not retryable or attempt == 2:

                logger.exception("Gemini evaluation failed")

                return error_result(
                    expected_answer,
                    "AI evaluation failed. Please try again later."
                )

            wait_time = 3 * (attempt + 1)

            logger.warning(
                "Gemini temporarily unavailable. "
                "Retrying in %s seconds.",
                wait_time
            )

            time.sleep(wait_time)

    # ----------------------------------
    # 9. Process Gemini response
    # ----------------------------------

    try:

        if response is None or not response.text:
            return error_result(
                expected_answer,
                "Gemini returned an empty response."
            )

        data = extract_json(response.text)

        return normalize_result(
            data,
            expected_answer
        )

    except Exception:

        logger.exception("Response processing failed")

        return error_result(
            expected_answer,
            "Unable to process the AI evaluation response."
        )


# ----------------------------------
# 10. Independent testing
# ----------------------------------

if __name__ == "__main__":

    print("\n===== SkillSpark Answer Evaluation =====\n")

    result = evaluate_answer(

        question="What is the difference between a list and a tuple in Python?",

        expected_answer=(
            "A list is mutable, so its items can be changed "
            "after creation. A tuple is immutable, so its "
            "items cannot be changed."
        ),

        student_answer=(
            "A list can be changed after it is created, "
            "but a tuple cannot. Lists use square brackets "
            "and tuples use parentheses."
        ),

        category="Python"
    )

    print(json.dumps(
        result,
        indent=4,
        ensure_ascii=False
    ))

    print("\n===== Evaluation Completed =====\n")
