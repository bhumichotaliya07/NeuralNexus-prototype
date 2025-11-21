import streamlit as st
import requests

st.title("NeuralNexus Prototype")

prompt = st.text_input("Enter your query:")

if st.button("Run"):
    res = requests.post(
        "http://127.0.0.1:8000/ask",
        json={"prompt": prompt}
    ).json()

    st.subheader("Creative Agent Output")
    st.write(res["creative"])

    st.subheader("Analyst Agent Output")
    st.write(res["analyst"])

    st.subheader("Retrieval Agent Output")
    st.write(res["retrieval"])

    st.subheader("Final Answer")
    st.success(res["final_answer"])
