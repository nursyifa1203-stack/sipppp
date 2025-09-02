# hello_streamlit.py

import streamlit as st

# Title of the app
st.title("Hello, Streamlit! 👋")

# Text input from user
name = st.text_input("What's your name?")

# Display the greeting when the user enters their name
if name:
    st.write(f"Hello, **{name}**! Welcome to your first Streamlit app.")
