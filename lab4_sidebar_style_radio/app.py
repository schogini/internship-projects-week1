import os
import streamlit as st
from google import genai

st.set_page_config(page_title="Lab 4 - Gemini Style Selector", page_icon="🎭")
st.title("🎭 Lab 4: Gemini Bot with Style Selector (Normal / Jovial / Poetic)")

# --- API key: Streamlit secrets first, env var fallback ---
api_key = ""
try:
    api_key = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    pass
api_key = api_key or os.getenv("GEMINI_API_KEY", "")

if not api_key:
    st.warning("Missing GEMINI_API_KEY. Add it to .streamlit/secrets.toml or set an env var.")
    st.stop()

client = genai.Client(api_key=api_key)

# --- Sidebar controls ---
with st.sidebar:
    st.header("Style")
    style = st.radio("Choose response style:", ["Normal", "Jovial", "Poetic"], index=0)
    st.divider()
    st.caption("This lab teaches: sidebar controls + prompt engineering + real Gemini API call.")

# --- Style prompts (prompt engineering) ---
STYLE_SYSTEM = {
    "Normal": (
        "You are a helpful assistant. "
        "Give a clear, concise, practical answer. "
        "Use simple wording. Avoid emojis unless the user uses them."
    ),
    "Jovial": (
        "You are a helpful assistant with a light, cheerful tone. "
        "Give a practical answer, then add ONE clean, family-friendly joke related to the topic. "
        "Keep it friendly and not too long. You may use a couple of emojis."
    ),
    "Poetic": (
        "You are a helpful assistant who answers in a poetic style. "
        "Be accurate first, then express it with rhythm and imagery. "
        "Keep it short (6-12 lines max). Avoid being vague—still answer the question."
    ),
}

def gemini_generate(user_text: str, chosen_style: str) -> str:
    system = STYLE_SYSTEM[chosen_style]
    prompt = (
        f"SYSTEM INSTRUCTIONS:\n{system}\n\n"
        f"USER QUESTION:\n{user_text}\n\n"
        "ASSISTANT ANSWER:"
    )
    resp = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt,
    )
    return resp.text or "(No response)"

# --- Chat UI with memory ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Ask me anything. Use the sidebar to switch: Normal / Jovial / Poetic."
        }
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_msg = st.chat_input("Ask your question...")
if user_msg:
    st.session_state.messages.append({"role": "user", "content": user_msg})
    with st.chat_message("user"):
        st.markdown(user_msg)

    with st.chat_message("assistant"):
        with st.spinner("Gemini is responding..."):
            answer = gemini_generate(user_msg, style)
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})

