
import streamlit as st
import datetime

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Learning Assistant",
    page_icon="🤖",
    layout="wide"
)

# ==========================================
# WEBSITE DESIGN - PURPLE THEME
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F5F3FF !important;
}

/* Purple headings */
h1, h2, h3, h4, h5 {
    color: #6A0DAD !important;
    font-weight: bold !important;
}

/* General text visibility */
.stApp p,
.stApp li,
.stApp label,
.stApp .stMarkdown {
    color: #24143D !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #E9DFFF !important;
}

[data-testid="stSidebar"] * {
    color: #35204D !important;
}

/* Buttons */
div.stButton > button {
    background-color: #7136B5 !important;
    color: white !important;
    border-radius: 9px !important;
    font-weight: bold !important;
    border: none !important;
}

div.stButton > button:hover {
    background-color: #4B0082 !important;
    color: white !important;
}

/* Information, success and warning boxes */
[data-testid="stAlert"] {
    background-color: #EDE3FF !important;
    border: 1px solid #B69AE8 !important;
    border-radius: 10px !important;
}

[data-testid="stAlert"] * {
    color: #24143D !important;
    opacity: 1 !important;
}

/* Input fields */
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    color: #24143D !important;
    background-color: white !important;
}

/* Radio options */
.stRadio label {
    color: #24143D !important;
}

/* Metrics */
[data-testid="stMetricValue"] {
    color: #6A0DAD !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D6C4F5 !important;
    border-radius: 10px !important;
}

/* Quiz and profile cards */
[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #D6C4F5 !important;
}

/* Divider */
hr {
    border-color: #C7B5E8 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SUBJECTS AND LEARNING CONTENT
# ==========================================

subjects = {

"Artificial Intelligence": {

"Introduction to Artificial Intelligence": """
## What is Artificial Intelligence?

Artificial Intelligence (AI) is a technology that enables
computers and machines to perform tasks that normally
require human intelligence.

### Examples
- ChatGPT
- Voice assistants
- Face recognition
- Self-driving cars

### Applications
- Healthcare
- Education
- Banking
- Agriculture
""",

"Types of Artificial Intelligence": """
## Types of Artificial Intelligence

1. Narrow AI - Designed to perform specific tasks.
2. General AI - A theoretical system with broad human-level intelligence.
3. Super AI - A hypothetical intelligence beyond human capabilities.

Most AI applications today are Narrow AI.
""",

"Applications of AI": """
## Applications of Artificial Intelligence

1. Healthcare - Medical image analysis.
2. Education - Personalized learning.
3. Banking - Fraud detection.
4. Agriculture - Crop monitoring.
5. Transportation - Traffic prediction.
""",

"Machine Learning Basics": """
## Machine Learning Basics

Machine Learning is a branch of AI.

It allows computers to learn patterns from data
and make predictions.

Example:
Email spam detection.
"""
},

"Machine Learning": {

"Introduction to Machine Learning": """
## What is Machine Learning?

Machine Learning is a branch of Artificial Intelligence.

It enables computers to learn from data and
improve their performance.

Example:
A computer learns to identify cats and dogs
using labelled pictures.
""",

"Supervised Learning": """
## Supervised Learning

Supervised Learning uses labelled training data.

The computer learns from examples that already
have correct answers.

Examples:
- Predicting house prices.
- Email spam detection.
- Identifying animals.
""",

"Unsupervised Learning": """
## Unsupervised Learning

Unsupervised Learning uses data without predefined labels.

The computer discovers patterns and groups
similar information.

Example:
Grouping customers based on shopping behaviour.
""",

"Reinforcement Learning": """
## Reinforcement Learning

An agent learns by interacting with an environment.

It receives rewards for good actions and penalties
for poor actions.

Example:
Training a computer to play a game.
""",

"Applications of Machine Learning": """
## Applications of Machine Learning

- Product recommendations.
- Fraud detection.
- Medical data analysis.
- Speech recognition.
- Weather prediction.
"""
},

"Generative AI": {

"Introduction to Generative AI": """
## What is Generative AI?

Generative AI is a type of Artificial Intelligence
that creates new content.

It can generate:
- Text
- Images
- Audio
- Videos
- Computer code

Example: ChatGPT.
""",

"Large Language Models": """
## What are Large Language Models?

Large Language Models (LLMs) are AI models
trained on large amounts of text.

They can:
- Answer questions.
- Summarize information.
- Generate text.
- Explain concepts.

Example: ChatGPT.
""",

"Prompt Engineering": """
## What is Prompt Engineering?

Prompt Engineering means writing clear instructions
to get useful results from an AI system.

Example:

Poor prompt:
Explain AI.

Better prompt:
Explain Artificial Intelligence in simple English
with three real-world examples.
""",

"Applications of Generative AI": """
## Applications of Generative AI

1. Education - Learning materials.
2. Business - Content creation.
3. Software - Code generation.
4. Design - Image creation.
5. Communication - Writing assistance.
"""
},

"Python Programming": {

"Introduction to Python": """
## What is Python?

Python is a popular, beginner-friendly programming language.

Applications:
- Artificial Intelligence
- Machine Learning
- Web Development
- Data Science
- Automation

Example:

    print("Hello World")

Output:
Hello World
""",

"Variables and Data Types": """
## Variables and Data Types

Variables are used to store information.

Example:

    name = "John"
    age = 20
    height = 5.8

Common data types:

1. String - Text
2. Integer - Whole numbers
3. Float - Decimal numbers
4. Boolean - True or False
""",

"Conditional Statements": """
## Conditional Statements

Conditional statements help a program make decisions.

Example:

    age = 18

    if age >= 18:
        print("Eligible to vote")
    else:
        print("Not eligible")

The program checks the condition and executes
the appropriate block.
""",

"Loops in Python": """
## Loops in Python

Loops are used to repeat instructions.

Example:

    for i in range(5):
        print(i)

Output:
0
1
2
3
4

Python supports for loops and while loops.
""",

"Functions in Python": """
## Functions in Python

Functions are reusable blocks of code.

Example:

    def greet():
        print("Welcome to Python")

    greet()

Functions help organize code.
"""
}

}


# ==========================================
# QUIZ QUESTIONS
# ==========================================

quizzes = {

"Artificial Intelligence": [

("What does AI stand for?",
["Artificial Intelligence", "Automatic Internet", "Advanced Information"],
"Artificial Intelligence"),

("Which is an example of AI?",
["Calculator", "ChatGPT", "Keyboard"],
"ChatGPT"),

("Which type of AI is commonly used today?",
["Narrow AI", "Super AI", "General AI"],
"Narrow AI"),

("AI is widely used in which field?",
["Healthcare", "Only sports", "None"],
"Healthcare"),

("AI systems learn patterns using?",
["Data", "Paint", "Paper"],
"Data")

],

"Machine Learning": [

("Machine Learning is a branch of?",
["Artificial Intelligence", "HTML", "Networking"],
"Artificial Intelligence"),

("Supervised learning uses?",
["Labelled data", "No data", "Only images"],
"Labelled data"),

("Which technique groups similar data?",
["Clustering", "Printing", "Typing"],
"Clustering"),

("Reinforcement learning uses?",
["Rewards and penalties", "Only text", "Only images"],
"Rewards and penalties"),

("Machine Learning is used for?",
["Predictions", "Painting walls", "Cooking only"],
"Predictions")

],

"Generative AI": [

("What can Generative AI create?",
["New content", "Only numbers", "Only folders"],
"New content"),

("What does LLM stand for?",
["Large Language Model", "Long Learning Machine", "Logical Language Method"],
"Large Language Model"),

("Prompt Engineering involves?",
["Writing clear instructions", "Deleting files", "Installing hardware"],
"Writing clear instructions"),

("Which is an AI chatbot?",
["ChatGPT", "Notepad", "Calculator"],
"ChatGPT"),

("Generative AI can generate?",
["Text and images", "Only electricity", "Only folders"],
"Text and images")

],

"Python Programming": [

("Which command displays output?",
["print()", "show()", "display_text()"],
"print()"),

("Which symbol assigns a value?",
["=", "==", "+"],
"="),

("Which is a string?",
['"Hello"', "100", "True"],
'"Hello"'),

("Which loop repeats instructions?",
["for", "stop", "exit"],
"for"),

("Which keyword defines a function?",
["def", "function", "create"],
"def")

]

}


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "student_name": "",
    "student_level": "Beginner",
    "quiz_history": [],
    "completed_lessons": [],
    "last_result": None
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# SIDEBAR MENU
# ==========================================

st.sidebar.title("🤖 AI Learning Assistant")

st.sidebar.write("Your Personal Learning Platform")

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "My Profile",
        "Explore Subjects",
        "Learn & Quiz"
    ]
)

st.sidebar.divider()

st.sidebar.info("Learn Today, Lead Tomorrow! 🚀")


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.title("📚 AI-Powered Learning Assistant")

    st.subheader("Welcome to Your Learning Space! 👋")

    st.write(
        "Learn smarter, explore new skills and achieve "
        "your goals with your personal learning assistant."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("Available Subjects", "4")

    col2.metric(
        "Completed Lessons",
        len(st.session_state.completed_lessons)
    )

    col3.metric(
        "Quizzes Completed",
        len(st.session_state.quiz_history)
    )

    st.divider()

    st.header("Explore Your Subjects")

    for subject, lessons in subjects.items():

        with st.expander("📘 " + subject):

            st.write("Available lessons:", len(lessons))

            for topic in lessons:
                st.write("• " + topic)


# ==========================================
# MY PROFILE
# ==========================================

elif page == "My Profile":

    st.title("👤 My Student Profile")

    st.subheader("Personal Information")

    with st.form("profile_form"):

        name = st.text_input(
            "Enter Your Name",
            value=st.session_state.student_name
        )

        level = st.selectbox(
            "Learning Level",
            ["Beginner", "Intermediate", "Advanced"],
            index=[
                "Beginner",
                "Intermediate",
                "Advanced"
            ].index(st.session_state.student_level)
        )

        save = st.form_submit_button("Save Profile")

    if save:

        if name.strip():

            st.session_state.student_name = name.strip()

            st.session_state.student_level = level

            st.success("Profile saved successfully!")

        else:

            st.warning("Please enter your name.")

    st.divider()

    st.subheader("📊 My Learning Statistics")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Completed Lessons",
        len(st.session_state.completed_lessons)
    )

    c2.metric(
        "Quizzes Taken",
        len(st.session_state.quiz_history)
    )

    average = 0

    if st.session_state.quiz_history:

        average = sum(
            x["percentage"]
            for x in st.session_state.quiz_history
        ) / len(st.session_state.quiz_history)

    c3.metric("Average Score", f"{average:.0f}%")

    st.divider()

    st.subheader("🏆 My Quiz Results")

    if st.session_state.quiz_history:

        for item in reversed(st.session_state.quiz_history):

            with st.container(border=True):

                st.markdown(
                    f"### 📘 {item['subject']}"
                )

                st.write(
                    f"Score: {item['score']}/{item['total']}"
                )

                st.write(
                    f"Percentage: {item['percentage']:.0f}%"
                )

                st.progress(
                    int(item["percentage"])
                )

                st.caption(item["date"])

    else:

        st.info(
            "You haven't completed any quizzes yet. "
            "Go to Learn & Quiz to start!"
        )


# ==========================================
# EXPLORE SUBJECTS
# ==========================================

elif page == "Explore Subjects":

    st.title("📚 Explore Learning Subjects")

    st.write(
        "Choose any subject and explore its topics."
    )

    subject = st.selectbox(
        "Choose Your Subject",
        list(subjects.keys())
    )

    topic = st.selectbox(
        "Choose Your Topic",
        list(subjects[subject].keys())
    )

    st.divider()

    st.header(topic)

    st.markdown(
        subjects[subject][topic]
    )

    if st.button("Mark as Completed"):

        lesson_id = subject + " - " + topic

        if lesson_id not in st.session_state.completed_lessons:

            st.session_state.completed_lessons.append(lesson_id)

        st.success("Lesson completed successfully!")


# ==========================================
# LEARN AND QUIZ
# ==========================================

elif page == "Learn & Quiz":

    st.title("🎓 Learn and Test Your Knowledge")

    st.write(
        "Study the topics and complete quizzes "
        "to check your understanding."
    )

    subject = st.selectbox(
        "Select Subject",
        list(subjects.keys()),
        key="quiz_subject"
    )

    tab1, tab2 = st.tabs(
        ["📖 Learning Materials", "📝 Take Quiz"]
    )

    # LEARNING MATERIALS

    with tab1:

        st.subheader("Learning Materials")

        topic = st.selectbox(
            "Select Topic",
            list(subjects[subject].keys()),
            key="learning_topic"
        )

        st.markdown("---")

        st.markdown(
            subjects[subject][topic]
        )

        if st.button("Complete This Lesson"):

            lesson_id = subject + " - " + topic

            if lesson_id not in st.session_state.completed_lessons:

                st.session_state.completed_lessons.append(lesson_id)

            st.success("Lesson marked as completed!")

    # QUIZ SECTION

    with tab2:

        st.subheader("📝 " + subject + " Quiz")

        st.write(
            "Answer all five questions and submit "
            "to calculate your score."
        )

        questions = quizzes[subject]

        with st.form("quiz_form"):

            answers = []

            for i, question in enumerate(questions):

                st.markdown(f"### Question {i+1}")

                st.write(question[0])

                answer = st.radio(
                    "Choose your answer",
                    question[1],
                    key=f"answer_{subject}_{i}"
                )

                answers.append(answer)

            submitted = st.form_submit_button(
                "Submit My Quiz"
            )

        if submitted:

            score = 0

            for i, question in enumerate(questions):

                if answers[i] == question[2]:

                    score += 1

            percentage = score / len(questions) * 100

            result = {
                "subject": subject,
                "score": score,
                "total": len(questions),
                "percentage": percentage,
                "date": datetime.datetime.now().strftime(
                    "%d-%m-%Y %I:%M %p"
                )
            }

            st.session_state.quiz_history.append(result)

            st.session_state.last_result = result

        # DISPLAY QUIZ RESULT

        result = st.session_state.last_result

        if result:

            st.divider()

            st.subheader("🏆 Your Quiz Result")

            st.metric(
                "Your Score",
                f"{result['score']}/{result['total']}"
            )

            st.progress(
                int(result["percentage"])
            )

            st.write(
                f"Percentage: {result['percentage']:.0f}%"
            )

            if result["percentage"] == 100:

                st.balloons()

                st.success("Excellent! You got a perfect score!")

            elif result["percentage"] >= 60:

                st.success("Good job! Keep practising!")

            else:

                st.info(
                    "Keep learning and try again. "
                    "You can improve your score!"
                )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <p style="
        text-align:center;
        color:#6A0DAD !important;
        font-weight:bold;
    ">
    🤖 AI Learning Assistant |
    Learn • Practise • Achieve 🚀
    </p>
    """,
    unsafe_allow_html=True
)
