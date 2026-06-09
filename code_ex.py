import streamlit as st
import google.generativeai as genai
genai.configure(api_key="AQ.Ab8RN6KDJU_X04GdTcvakEelbiyJicSRlhwRHvVb-hZjFrGQWQ")
model=genai.GenerativeModel("gemini-2.5-flash")
qns=st.text_input("Enter the Code:")
if st.button("submit"):
    res=model.generate_content(qns+"you are the expert in coding and you are pro  and you can explain the code very easily ")
    st.write(res.text)