import streamlit as st
import google.generativeai as genai

genai.configure(api_key="AIzaSyBW-6cbloonZGnnC3gws8Y1kBuLKWJPPcs")

model = genai.GenerativeModel("gemini-pro")

st.title("Simple Gemini Chatbot")

user_input = st.text_input("You")

if user_input:
    response = model.generate_content(user_input)
    st.write("Bot:", response.text)
