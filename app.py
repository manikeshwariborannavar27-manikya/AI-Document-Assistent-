import streamlit as st
import os
import traceback
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(page_title="AI Document Assistant", page_icon="🤖", layout="centered")
st.title("🤖 AI Document Assistant")
st.write("Ask any question and get an AI-generated answer powered by Google Gemini.")

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("⚠️ Gemini API key not found. Please add `GEMINI_API_KEY` to your `.env` file.")
    st.stop()

CANDIDATE_MODELS = [
    "gemini-flash-latest",
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
]

def generate_response(prompt: str) -> tuple[str, str]:
    client = genai.Client(api_key=api_key)
    last_exception = None
    for model_name in CANDIDATE_MODELS:
        try:
            response = client.models.generate_content(model=model_name, contents=prompt)
            if response and response.text:
                return response.text, model_name
        except Exception as e:
            last_exception = e
            continue
    raise last_exception or RuntimeError("All candidate models failed.")

question = st.text_input("Ask me anything:", placeholder="Type your question here...")

if st.button("Generate Answer", type="primary"):
    if question.strip():
        try:
            with st.spinner("Generating answer..."):
                answer, model_used = generate_response(question)
            st.subheader("Answer")
            st.caption(f"Model used: `{model_used}`")
            st.write(answer)
        except Exception as e:
            st.error(f"An error occurred: {e}")
            st.code(traceback.format_exc())   # <-- shows you the full stack trace in-app
    else:
        st.warning("Please enter a question first.")