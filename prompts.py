
# SkillSpark - AI Challenge Generator
# Member 3 - Prompt Engineering Specialist


# Instructions for Gemini AI
BASE_PROMPT = """
You are SkillSpark, an intelligent AI challenge generator.

Your task is to generate one question based on the
category and difficulty selected by the student.

Follow these rules:
1. Generate only one question.
2. Use simple and understandable English.
3. Make the question clear and meaningful.
4. Match the selected difficulty level.
5. Avoid repeated questions.
6. Provide the expected answer.
7. Provide a simple explanation.
8. Do not include the answer inside the question.

IMPORTANT:
Return the response in valid JSON format only.

The JSON must contain exactly these three fields:

{
    "question": "Generated question",
    "expected_answer": "Expected answer",
    "explanation": "Explanation"
}

Do not add any additional fields.
Do not include Markdown formatting.
"""


# Instructions for each category
CATEGORY_PROMPTS = {

    "Python": """
Create a Python programming challenge.

Focus on:
- Variables and data types
- Loops and conditions
- Functions
- Lists and dictionaries
- Basic Python programming problems

Provide a correct Python answer and explain its logic.
""",

    "Communication": """
Create a communication skills challenge.

Focus on:
- English grammar
- Vocabulary
- Sentence formation
- Speaking skills
- Real-life communication situations

Provide a suitable sample answer and explain it.
""",

    "Aptitude": """
Create an aptitude challenge.

Focus on:
- Logical reasoning
- Numerical ability
- Mathematics
- Number series
- Problem solving

Provide the correct answer with a simple explanation.
""",

    "General Knowledge": """
Create a general knowledge challenge.

Focus on:
- Science
- Technology
- History
- Geography
- General awareness

Ensure the question is factual and accurate.
Provide the correct answer and explanation.
"""
}


# Difficulty level instructions
DIFFICULTY_PROMPTS = {

    "Easy": """
Generate a basic question suitable for beginners.
Use simple concepts and straightforward wording.
""",

    "Medium": """
Generate a moderately challenging question.
Require some thinking and application of knowledge.
""",

    "Hard": """
Generate a challenging question.
Require deeper thinking and problem-solving skills.
"""
}


# Main function used by Member 2
def build_challenge_prompt(category, difficulty):

    # Check category
    if category not in CATEGORY_PROMPTS:
        raise ValueError("Invalid category")

    # Check difficulty
    if difficulty not in DIFFICULTY_PROMPTS:
        raise ValueError("Invalid difficulty")

    # Combine all prompts
    prompt = f"""
{BASE_PROMPT}

SELECTED CATEGORY:
{category}

SELECTED DIFFICULTY:
{difficulty}

CATEGORY INSTRUCTIONS:
{CATEGORY_PROMPTS[category]}

DIFFICULTY INSTRUCTIONS:
{DIFFICULTY_PROMPTS[difficulty]}

Generate one original challenge now.
Return valid JSON with exactly:
question, expected_answer, explanation.
"""

    return prompt


# Test the function
if __name__ == "__main__":

    result = build_challenge_prompt("Python", "Easy")

    print("SKILLSPARK - GENERATED PROMPT")
    print("=============================")
    print(result)
