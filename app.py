import streamlit as st
import google.generativeai as genai
import json

st.set_page_config(page_title="AI Study Buddy", page_icon="🤖")

st.title("🤖 Real AI Study Buddy (Gemini Powered)")

# API key from secrets
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

model = genai.GenerativeModel("gemini-1.5-flash")

topic = st.text_input("Enter a topic:")

if topic:
    if st.button("Generate AI Content"):

        with st.spinner("AI is generating content..."):

            prompt = f"""
            Explain {topic} in simple words.
            Then give a short summary (5 bullet points).
            Then generate 3 multiple choice questions with 4 options each.
            Also provide correct answers clearly.

            Format response like:
            Explanation:
            ...
            Summary:
            ...
            Quiz:
            Q1...
            """

            response = model.generate_content(prompt)
            result = response.text

        st.subheader("📚 AI Generated Content")
        st.write(result)
