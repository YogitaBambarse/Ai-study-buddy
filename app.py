import streamlit as st
from openai import OpenAI
import os

st.set_page_config(page_title="AI Study Buddy", page_icon="🤖")

st.title("🤖 Real AI Study Buddy")

# API Key from Streamlit Secrets
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

topic = st.text_input("Enter a topic:")

if topic:

    if st.button("Generate AI Content"):

        with st.spinner("AI is thinking..."):

            prompt = f"""
            Explain {topic} in simple words.
            Then give a short summary.
            Then generate 3 MCQ questions with answers.
            """

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )

            result = response.choices[0].message.content

        st.subheader("📚 AI Generated Content")
        st.write(result)
