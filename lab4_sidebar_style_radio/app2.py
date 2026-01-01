import streamlit as st

st.set_page_config(page_title="Lab 4 - Style Selector", page_icon="🎭")
st.title("🎭 Style Selector")

with st.sidebar:
    style = st.radio("Choose style", ["Normal", "Jovial", "Poetic"])

topic = st.text_input("Topic", "Streamlit")

if style == "Normal":
    st.write(f"Streamlit is a Python web app framework. Topic: {topic}")
elif style == "Jovial":
    st.write(f"😄 Hey! {topic} is fun with Streamlit — coding made joyful!")
else:
    st.write(f"🌙 In silent code, {topic} flows. Streamlit turns scripts to shows.")
