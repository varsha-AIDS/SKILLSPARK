
import streamlit as st
import random
import pandas as pd
from datetime import datetime

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="SkillSpark | AI Learning Platform",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. TEAM MODULE INTEGRATION
# =====================================================

try:
    from ai_engine import generate_challenge
    AI_AVAILABLE = True
except ImportError:
    generate_challenge = None
    AI_AVAILABLE = False

try:
    from evaluator import evaluate_answer
    EVALUATOR_AVAILABLE = True
except ImportError:
    evaluate_answer = None
    EVALUATOR_AVAILABLE = False


# =====================================================
# 3. PROFESSIONAL UI THEME
# =====================================================

st.markdown("""
<style>

/* GLOBAL */

.stApp {
    background: #080F20;
    color: #F8FAFC;
}

.block-container {
    max-width: 1500px;
    padding: 2.5rem 3rem 3rem 3rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #111B32 !important;
    min-width: 320px !important;
    max-width: 320px !important;
}

[data-testid="stSidebar"] > div:first-child {
    padding: 2rem 1.4rem;
}

[data-testid="stSidebar"] h1 {
    color: #FFFFFF !important;
    font-size: 34px !important;
    font-weight: 800 !important;
}

[data-testid="stSidebar"] p {
    color: #D5E2F5 !important;
    font-size: 15px !important;
}

[data-testid="stSidebar"] hr {
    border-color: #354766 !important;
    margin: 25px 0 !important;
}

/* SIDEBAR NAVIGATION */

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 12px !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: #1D2B48 !important;
    border: 1px solid #354766 !important;
    border-radius: 12px !important;
    padding: 15px 16px !important;
    margin-bottom: 9px !important;
    min-height: 48px !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label p {
    color: #FFFFFF !important;
    font-size: 16px !important;
    font-weight: 650 !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: #49358B !important;
    border: 1px solid #A78BFA !important;
}

/* SIDEBAR STATUS CARD */

.sidebar-status {
    background: #1A2946;
    border: 1px solid #354766;
    padding: 20px;
    border-radius: 15px;
}

.sidebar-status-label {
    color: #C6D4EA;
    font-size: 14px;
}

.sidebar-xp {
    color: #FFFFFF;
    font-size: 30px;
    font-weight: 800;
    margin-top: 8px;
}

/* MAIN HEADINGS */

.main-title {
    color: #FFFFFF;
    font-size: 39px;
    font-weight: 800;
    line-height: 1.3;
}

.subtitle {
    color: #B9C9E4 !important;
    font-size: 18px !important;
    font-weight: 500;
    line-height: 1.8;
    margin-top: 10px;
    margin-bottom: 32px;
}

.section-title {
    color: #FFFFFF;
    font-size: 25px;
    font-weight: 750;
    margin-top: 28px;
    margin-bottom: 18px;
}

/* LEARNING CARDS */

.custom-card {
    background: linear-gradient(145deg, #1B2B49, #142039);
    border: 1px solid #354766;
    border-radius: 17px;
    padding: 24px;
    min-height: 160px;
    margin-bottom: 12px;
}

.card-icon {
    font-size: 30px;
}

.card-heading {
    color: #FFFFFF;
    font-size: 21px;
    font-weight: 750;
    margin-top: 12px;
}

.card-description {
    color: #C6D4EA;
    font-size: 14px;
    margin-top: 8px;
    line-height: 1.6;
}

/* METRICS */

[data-testid="stMetric"] {
    background: #172440 !important;
    border: 1px solid #354766 !important;
    padding: 20px !important;
    border-radius: 15px !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #D5E2F5 !important;
    font-size: 15px !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 30px !important;
    font-weight: 800 !important;
}

[data-testid="stMetricDelta"] {
    color: #86EFAC !important;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(90deg, #7655E8, #9B65F5) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 11px !important;
    min-height: 46px !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #A78BFA !important;
    color: #FFFFFF !important;
    border: none !important;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea {
    background: #172440 !important;
    color: #FFFFFF !important;
    border: 1px solid #405477 !important;
    border-radius: 10px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #9AABC5 !important;
}

.stSelectbox label,
.stTextArea label,
.stTextInput label {
    color: #E2E8F0 !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}

/* DROPDOWN */

.stSelectbox div[data-baseweb="select"] {
    background: #172440 !important;
    color: #FFFFFF !important;
}

/* CHALLENGE BOX */

.challenge-box {
    background: linear-gradient(135deg, #1C2C4B, #172440);
    border: 1px solid #8B5CF6;
    border-radius: 17px;
    padding: 28px;
    margin: 20px 0;
}

.challenge-tag {
    color: #C4B5FD;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 1px;
}

.challenge-question {
    color: #FFFFFF;
    font-size: 23px;
    font-weight: 700;
    line-height: 1.6;
    margin-top: 16px;
}

/* ACHIEVEMENTS */

.achievement-card {
    background: #172440;
    border: 1px solid #354766;
    border-radius: 15px;
    padding: 22px;
    min-height: 145px;
}

.achievement-icon {
    font-size: 30px;
}

.achievement-name {
    color: #FFFFFF;
    font-size: 18px;
    font-weight: 750;
    margin-top: 10px;
}

.achievement-status {
    color: #B9C9E4;
    font-size: 14px;
    margin-top: 6px;
}

/* ACTIVITY */

.activity-card {
    background: #172440;
    border: 1px solid #354766;
    border-radius: 12px;
    padding: 16px;
    margin-bottom: 12px;
    color: #FFFFFF;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #AFC0DA;
    font-size: 14px;
    padding: 30px 0;
    margin-top: 30px;
}

/* RESPONSIVE */

@media(max-width: 900px) {
    .block-container {
        padding: 1.5rem 1rem;
    }

    .main-title {
        font-size: 29px;
    }

    .subtitle {
        font-size: 16px !important;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 4. SESSION STATE
# =====================================================

defaults = {
    "navigation": "Dashboard",
    "xp": 0,
    "completed": 0,
    "scores": [],
    "activity": [],
    "challenge": None,
    "evaluation": None,
    "practice_question": None,
    "quick_category": "Python",
    "challenge_number": 0,
    "last_evaluated_challenge": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# 5. QUESTION BANK
# =====================================================

QUESTION_BANK = {

    "Python": [
        {
            "question": "Write a Python program to reverse a string.",
            "answer": "Use slicing with [::-1]."
        },
        {
            "question": "What is the difference between a list and a tuple?",
            "answer": "A list is mutable, whereas a tuple is immutable."
        },
        {
            "question": "Write a Python program to find the largest number in a list.",
            "answer": "Use max() or compare elements using a loop."
        },
        {
            "question": "What is a dictionary in Python?",
            "answer": "A dictionary stores data in key-value pairs."
        }
    ],

    "Java": [
        {
            "question": "Write a Java program to find the sum of two integers.",
            "answer": "Use the plus operator to add two integers."
        },
        {
            "question": "What is a constructor in Java?",
            "answer": "A constructor initializes an object."
        },
        {
            "question": "Explain inheritance in Java.",
            "answer": "Inheritance allows one class to acquire another class properties and methods."
        }
    ],

    "C": [
        {
            "question": "Write a C program to check whether a number is even or odd.",
            "answer": "Use the modulus operator and an if-else condition."
        },
        {
            "question": "What is a pointer in C?",
            "answer": "A pointer stores the memory address of a variable."
        },
        {
            "question": "What is an array in C?",
            "answer": "An array stores multiple elements of the same data type."
        }
    ],

    "C++": [
        {
            "question": "Explain inheritance in C++.",
            "answer": "Inheritance allows a derived class to acquire properties and methods of a base class."
        },
        {
            "question": "What is a constructor in C++?",
            "answer": "A constructor initializes objects when they are created."
        }
    ],

    "JavaScript": [
        {
            "question": "What is the difference between let and const?",
            "answer": "let allows reassignment while const does not."
        },
        {
            "question": "What is an array in JavaScript?",
            "answer": "An array stores multiple values in one variable."
        }
    ],

    "Communication": [
        {
            "question": "How would you introduce yourself in a job interview?",
            "answer": "Mention your name, education, skills, interests and career goals."
        },
        {
            "question": "How can you improve your communication skills?",
            "answer": "Practice speaking, listening, reading and expressing ideas clearly."
        }
    ],

    "Aptitude": [
        {
            "question": "A number increases by 20% and becomes 120. Find the original number.",
            "answer": "100"
        },
        {
            "question": "Find the next number: 2, 4, 8, 16, ?",
            "answer": "32"
        }
    ],

    "General Knowledge": [
        {
            "question": "What does AI stand for?",
            "answer": "Artificial Intelligence."
        },
        {
            "question": "What does CPU stand for?",
            "answer": "Central Processing Unit."
        }
    ]
}


# =====================================================
# 6. CHALLENGE GENERATOR
# =====================================================

def fallback_generate(category, difficulty):

    item = random.choice(QUESTION_BANK[category])

    return {
        "question": item["question"],
        "expected_answer": item["answer"],
        "explanation": "Understand the concept and explain your answer clearly."
    }


def get_challenge(category, difficulty):

    if AI_AVAILABLE:
        try:
            result = generate_challenge(category, difficulty)

            if isinstance(result, str):
                return {
                    "question": result,
                    "expected_answer": "",
                    "explanation": ""
                }

            if isinstance(result, dict):
                result = result.copy()
                result.setdefault(
                    "expected_answer",
                    result.get("answer", "")
                )
                result.setdefault("explanation", "")
                return result

        except Exception as error:
            st.warning(f"AI generation issue: {error}")

    return fallback_generate(category, difficulty)


# =====================================================
# 7. ANSWER EVALUATOR
# =====================================================

def fallback_evaluate(expected, student_answer):

    if not student_answer.strip():
        return {
            "score": 0,
            "feedback": "Please provide an answer.",
            "correct_answer": expected,
            "suggestions": "Try answering in your own words."
        }

    if not expected:
        return {
            "score": 0,
            "feedback": "An expected answer is not available for comparison.",
            "correct_answer": "",
            "suggestions": "Connect the AI evaluator to enable proper evaluation."
        }

    expected_words = set(expected.lower().split())
    student_words = set(student_answer.lower().split())

    matches = expected_words.intersection(student_words)

    score = round(
        len(matches) / max(len(expected_words), 1) * 10
    )

    score = max(1, min(score, 10))

    return {
        "score": score,
        "feedback": "Basic keyword-based comparison completed. This is not semantic AI evaluation.",
        "correct_answer": expected,
        "suggestions": "Include the key concepts and explain them clearly."
    }


def get_evaluation(question, expected, answer, category):

    if EVALUATOR_AVAILABLE:
        try:
            result = evaluate_answer(
                question,
                expected,
                answer,
                category
            )

            if isinstance(result, dict):
                return result

        except Exception as error:
            st.warning(f"Evaluation module issue: {error}")

    return fallback_evaluate(expected, answer)


# =====================================================
# 8. NAVIGATION FUNCTION
# =====================================================

def open_category(category):

    st.session_state.navigation = "AI Challenges"
    st.session_state.quick_category = category


def generate_new_challenge(category, difficulty):

    st.session_state.challenge = get_challenge(
        category,
        difficulty
    )

    st.session_state.evaluation = None
    st.session_state.challenge_number += 1
    st.session_state.last_evaluated_challenge = None


# =====================================================
# 9. SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:10px 0 25px 0;">
        <div style="font-size:48px;">⚡</div>
        <h1 style="margin-bottom:5px;">SkillSpark</h1>
        <p style="color:#B9C9E4 !important;">
            AI-Powered Learning Platform
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    <p style="
        color:#AFC0DA !important;
        font-size:13px !important;
        font-weight:800;
        letter-spacing:1.5px;
    ">MAIN MENU</p>
    """, unsafe_allow_html=True)

    st.radio(
        "Navigation",
        [
            "Dashboard",
            "AI Challenges",
            "Practice Centre",
            "My Progress"
        ],
        key="navigation",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("""
    <p style="
        color:#AFC0DA !important;
        font-size:13px !important;
        font-weight:800;
        letter-spacing:1.5px;
    ">YOUR LEARNING STATUS</p>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="sidebar-status">
        <div class="sidebar-status-label">
            Total Experience Points
        </div>
        <div class="sidebar-xp">
            ⚡ {st.session_state.xp} XP
        </div>
        <div style="color:#C6D4EA;margin-top:12px;font-size:14px;">
            Challenges completed:
            <b style="color:#FFFFFF;">
                {st.session_state.completed}
            </b>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    <div style="
        background:#1A2946;
        padding:17px;
        border-radius:12px;
        text-align:center;
        border:1px solid #354766;
    ">
        <div style="font-size:18px;font-weight:750;color:white;">
            Keep Learning! 🚀
        </div>
        <div style="color:#B9C9E4;font-size:13px;margin-top:8px;">
            Practice today. Improve tomorrow.
        </div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# 10. DASHBOARD
# =====================================================

page = st.session_state.navigation

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Welcome to SkillSpark ⚡</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your personal AI-powered coding and learning workspace.</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    average = (
        round(sum(st.session_state.scores) /
              len(st.session_state.scores), 1)
        if st.session_state.scores else 0
    )

    with col1:
        st.metric("Total XP", st.session_state.xp)

    with col2:
        st.metric("Challenges Completed", st.session_state.completed)

    with col3:
        st.metric("Average Score", f"{average}/10")

    with col4:
        st.metric("Learning Paths", len(QUESTION_BANK))

    st.markdown(
        '<div class="section-title">Explore Learning Paths</div>',
        unsafe_allow_html=True
    )

    descriptions = {
        "Python": "Build programming logic and automate tasks.",
        "Java": "Understand object-oriented programming.",
        "C": "Master programming fundamentals.",
        "C++": "Explore efficient coding and problem solving.",
        "JavaScript": "Create interactive web applications.",
        "Communication": "Improve speaking and confidence.",
        "Aptitude": "Strengthen logical thinking.",
        "General Knowledge": "Expand your knowledge."
    }

    icons = {
        "Python": "🐍",
        "Java": "☕",
        "C": "💻",
        "C++": "⚙️",
        "JavaScript": "🌐",
        "Communication": "🎤",
        "Aptitude": "🧠",
        "General Knowledge": "🌍"
    }

    categories = list(QUESTION_BANK.keys())

    for start in range(0, len(categories), 3):

        columns = st.columns(3)

        for col, category in zip(
            columns,
            categories[start:start + 3]
        ):

            with col:

                st.markdown(f"""
                <div class="custom-card">
                    <div class="card-icon">
                        {icons[category]}
                    </div>
                    <div class="card-heading">
                        {category}
                    </div>
                    <div class="card-description">
                        {descriptions[category]}
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.button(
                    "Explore Path →",
                    key=f"explore_{category}",
                    use_container_width=True,
                    on_click=open_category,
                    args=(category,)
                )

    st.markdown(
        '<div class="section-title">Recent Activity</div>',
        unsafe_allow_html=True
    )

    if st.session_state.activity:

        for item in reversed(st.session_state.activity[-5:]):

            st.markdown(f"""
            <div class="activity-card">
                <b>{item['category']}</b>
                <span style="color:#C6D4EA;">
                    &nbsp; | Score: {item['score']}/10
                </span>
                <div style="color:#AFC0DA;font-size:12px;margin-top:7px;">
                    {item['time']}
                </div>
            </div>
            """, unsafe_allow_html=True)

    else:
        st.info(
            "Complete your first challenge to see your recent activity here."
        )


# =====================================================
# 11. AI CHALLENGES
# =====================================================

elif page == "AI Challenges":

    st.markdown(
        '<div class="main-title">AI Challenge Arena 🚀</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Test your knowledge, solve challenges and improve your skills.</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        category = st.selectbox(
            "Choose your learning category",
            list(QUESTION_BANK.keys()),
            index=list(QUESTION_BANK.keys()).index(
                st.session_state.quick_category
            )
        )

    with col2:

        difficulty = st.selectbox(
            "Choose difficulty level",
            ["Easy", "Medium", "Hard"]
        )

    st.markdown("")

    st.button(
        "⚡ Generate New Challenge",
        use_container_width=True,
        on_click=generate_new_challenge,
        args=(category, difficulty)
    )

    if st.session_state.challenge:

        challenge = st.session_state.challenge

        st.markdown(f"""
        <div class="challenge-box">
            <div class="challenge-tag">
                CHALLENGE #{st.session_state.challenge_number}
            </div>
            <div class="challenge-question">
                {challenge.get('question', 'Question unavailable')}
            </div>
            <div style="color:#C4B5FD;margin-top:15px;">
                Difficulty: {difficulty}
            </div>
        </div>
        """, unsafe_allow_html=True)

        answer = st.text_area(
            "Your Answer / Code",
            height=190,
            placeholder="Write your answer or program here...",
            key=f"challenge_answer_{st.session_state.challenge_number}"
        )

        if st.button(
            "Submit Answer & Evaluate",
            use_container_width=True
        ):

            if not answer.strip():

                st.warning("Please enter your answer first.")

            elif st.session_state.last_evaluated_challenge == st.session_state.challenge_number:

                st.warning("You have already submitted this challenge. Generate a new one to continue.")

            else:

                expected = challenge.get(
                    "expected_answer",
                    challenge.get("answer", "")
                )

                result = get_evaluation(
                    challenge.get("question", ""),
                    expected,
                    answer,
                    category
                )

                try:
                    score = max(
                        0,
                        min(10, int(result.get("score", 0)))
                    )
                except (TypeError, ValueError):
                    score = 0

                st.session_state.evaluation = result
                st.session_state.scores.append(score)
                st.session_state.completed += 1
                st.session_state.xp += score * 10
                st.session_state.last_evaluated_challenge = st.session_state.challenge_number

                st.session_state.activity.append({
                    "category": category,
                    "score": score,
                    "time": datetime.now().strftime(
                        "%d %b %Y, %I:%M %p"
                    )
                })

                st.rerun()

        if st.session_state.evaluation:

            result = st.session_state.evaluation

            try:
                score = max(
                    0,
                    min(10, int(result.get("score", 0)))
                )
            except (TypeError, ValueError):
                score = 0

            st.divider()

            st.markdown("## 🎯 Your Evaluation")

            st.metric("Your Score", f"{score}/10")

            st.progress(score / 10)

            st.success(
                result.get(
                    "feedback",
                    "Evaluation completed."
                )
            )

            if result.get("correct_answer"):
                st.markdown("### Expected Answer")
                st.info(result["correct_answer"])

            if result.get("suggestions"):
                st.markdown("### Improvement Suggestions")
                st.write(result["suggestions"])


# =====================================================
# 12. PRACTICE CENTRE
# =====================================================

elif page == "Practice Centre":

    st.markdown(
        '<div class="main-title">Practice Centre 📚</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Learn through regular practice and strengthen your fundamentals.</div>',
        unsafe_allow_html=True
    )

    category = st.selectbox(
        "Select your subject",
        list(QUESTION_BANK.keys()),
        key="practice_category"
    )

    if st.button(
        "Generate Practice Question",
        use_container_width=True
    ):

        st.session_state.practice_question = random.choice(
            QUESTION_BANK[category]
        )

    if st.session_state.practice_question:

        question = st.session_state.practice_question

        st.markdown("""
        <div class="section-title">Your Practice Question</div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="challenge-box">
            <div class="challenge-tag">
                PRACTICE SESSION
            </div>
            <div class="challenge-question">
                {question['question']}
            </div>
        </div>
        """, unsafe_allow_html=True)

        practice_answer = st.text_area(
            "Enter your answer",
            height=150,
            key="practice_answer"
        )

        if st.button("Check Reference Answer"):

            if practice_answer.strip():

                st.markdown("### Reference Answer")
                st.success(question["answer"])

                st.info(
                    "Compare your answer with the reference answer and identify what you can improve."
                )

            else:

                st.warning("Please write your answer first.")


# =====================================================
# 13. MY PROGRESS
# =====================================================

elif page == "My Progress":

    st.markdown(
        '<div class="main-title">My Learning Progress 📈</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Track your achievements and monitor your learning journey.</div>',
        unsafe_allow_html=True
    )

    average = (
        round(sum(st.session_state.scores) /
              len(st.session_state.scores), 1)
        if st.session_state.scores else 0
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total XP", st.session_state.xp)

    with col2:
        st.metric("Challenges Completed", st.session_state.completed)

    with col3:
        st.metric("Average Score", f"{average}/10")

    st.markdown(
        '<div class="section-title">Performance Overview</div>',
        unsafe_allow_html=True
    )

    if st.session_state.scores:

        chart_data = pd.DataFrame({
            "Challenge": [
                f"Challenge {i + 1}"
                for i in range(len(st.session_state.scores))
            ],
            "Score": st.session_state.scores
        })

        st.bar_chart(
            chart_data.set_index("Challenge")
        )

    else:

        st.info(
            "Complete your first challenge to see your performance chart."
        )

    st.markdown(
        '<div class="section-title">Achievements & Rewards 🏆</div>',
        unsafe_allow_html=True
    )

    achievements = [
        ("🌱", "First Step", st.session_state.completed >= 1),
        ("🔥", "5 Challenges", st.session_state.completed >= 5),
        ("🏆", "10 Challenges", st.session_state.completed >= 10),
        ("⚡", "500 XP Club", st.session_state.xp >= 500),
        ("💎", "1000 XP Club", st.session_state.xp >= 1000),
        ("👑", "2000 XP Club", st.session_state.xp >= 2000)
    ]

    columns = st.columns(3)

    for index, (icon, name, unlocked) in enumerate(achievements):

        with columns[index % 3]:

            status = "✓ Unlocked" if unlocked else "🔒 Locked"

            st.markdown(f"""
            <div class="achievement-card">
                <div class="achievement-icon">
                    {icon}
                </div>
                <div class="achievement-name">
                    {name}
                </div>
                <div class="achievement-status">
                    {status}
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Challenge History</div>',
        unsafe_allow_html=True
    )

    if st.session_state.activity:

        history = pd.DataFrame(st.session_state.activity)

        st.dataframe(
            history,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("Your challenge history will appear here.")


# =====================================================
# 14. FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    <hr style="border-color:#354766;">
    <div style="font-size:20px;font-weight:750;color:#FFFFFF;">
        ⚡ SkillSpark
    </div>
    <div style="margin-top:8px;">
        Learn • Practice • Improve • Achieve
    </div>
    <div style="margin-top:8px;">
        AI-Powered Learning Platform
    </div>
</div>
""", unsafe_allow_html=True)
