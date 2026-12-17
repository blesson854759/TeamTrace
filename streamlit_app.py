
import streamlit as st

st.set_page_config(
    page_title="My AI Project",
    page_icon="😊",
    layout="centered"
)

st.title("😊 My First AI Application")

st.write("Welcome to my AI project!")

name = st.text_input("Enter your name")

if st.button("Submit"):
    if name:
        st.success(f"Hello {name}! Welcome to my AI application.")
    else:
        st.warning("Please enter your name.")
