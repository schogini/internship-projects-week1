import os
import streamlit as st
from google import genai

st.title("Gemini Joke Bot")

api_key = st.secrets.get("GEMINI_API_KEY", "") or os.getenv("GEMINI_API_KEY", "")
if not api_key:
    st.warning("Add GEMINI_API_KEY as env var or Streamlit secret")
    st.stop()

client = genai.Client(api_key=api_key)

prompt = st.text_input("Ask anything")
if prompt:
    resp = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=f"Answer briefly and add a joke: {prompt}"
    )
    st.write(resp.text)
