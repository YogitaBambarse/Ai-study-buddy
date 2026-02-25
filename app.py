import streamlit as st
import random

st.set_page_config(page_title="AI Study Buddy", page_icon="🤖")

st.title("🤖 AI-Powered Study Buddy")
st.markdown("Smart Learning Assistant for Students")

topic = st.text_input("Enter a topic:")

difficulty = st.selectbox("Select Difficulty Level:",
                           ["Easy", "Medium", "Hard"])

if topic:

    st.divider()

    # Smart Explanation Generator
    st.subheader("📖 AI Explanation")

    if difficulty == "Easy":
        explanation = f"{topic} is a simple concept that helps students understand basic ideas and real-life applications."
    elif difficulty == "Medium":
        explanation = f"{topic} involves understanding theoretical concepts and applying them in structured situations."
    else:
        explanation = f"{topic} is an advanced subject that requires deep understanding, analytical thinking, and practical implementation."

    st.write(explanation)

    # Smart Summary
    st.subheader("📝 AI Summary")

    summary_points = [
        f"{topic} improves logical thinking.",
        f"{topic} has real-world applications.",
        f"Understanding fundamentals of {topic} is important.",
        f"{topic} supports academic and career growth.",
        f"Practice helps master {topic}."
    ]

    random.shuffle(summary_points)

    for point in summary_points[:4]:
        st.write("•", point)

    st.divider()

    # Dynamic Quiz
    st.subheader("🧠 AI Generated Quiz")

    question_bank = [
        {
            "question": f"What is the main goal of {topic}?",
            "options": ["Entertainment", "Problem Solving", "Decoration", "Gaming"],
            "answer": "Problem Solving"
        },
        {
            "question": f"{topic} mainly helps in?",
            "options": ["Cooking", "Career Development", "Sleeping", "Drawing"],
            "answer": "Career Development"
        },
        {
            "question": f"Why is {topic} important?",
            "options": ["Time pass", "Skill Improvement", "No reason", "Fun only"],
            "answer": "Skill Improvement"
        },
        {
            "question": f"{topic} is widely used in?",
            "options": ["Technology", "Movies only", "Sports only", "Painting only"],
            "answer": "Technology"
        }
    ]

    random_questions = random.sample(question_bank, 3)

    score = 0
    user_answers = []

    for i, q in enumerate(random_questions):
        user_answer = st.radio(q["question"], q["options"], key=i)
        user_answers.append(user_answer)

    if st.button("Submit Quiz"):

        for i in range(len(random_questions)):
            if user_answers[i] == random_questions[i]["answer"]:
                score += 1

        st.success(f"🎯 Your Score: {score}/3")
        st.progress(score / 3)

        st.subheader("📌 Correct Answers:")
        for q in random_questions:
            st.write(f"✔ {q['question']} → {q['answer']}")

    st.divider()

    # Download Notes
    notes = explanation + "\n\nSummary:\n"
    for point in summary_points[:4]:
        notes += "- " + point + "\n"

    st.download_button("⬇ Download AI Notes", notes, file_name="AI_notes.txt")
