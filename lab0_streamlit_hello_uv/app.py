import streamlit as st

st.set_page_config(page_title="Lab 0 - Hello Streamlit", page_icon="👋")
st.title("👋 Hello Streamlit!")
st.write("Lab 0: Streamlit Hello World using uv.")

name = st.text_input("What is your name?", "Student")
st.success(f"Welcome, {name}! 🎉")
