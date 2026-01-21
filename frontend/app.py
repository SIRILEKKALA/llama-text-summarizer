import streamlit as st
import requests

st.title("LLaMA Text Summarizer")

text = st.text_area("Enter text")

if st.button("Summarize"):
    with st.spinner("Summarizing..."):
        try:
            res = requests.post(
                "http://localhost:8000/summarize/",
                data={"text": text},
                timeout=300
            )
            data = res.json()

            if "error" in data:
                st.error(data["summary"])
                st.write(data["error"])
            else:
                st.subheader("Summary")
                st.write(data["summary"])

        except Exception as e:
            st.error(f"Frontend error: {e}")
