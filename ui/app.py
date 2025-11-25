import streamlit as st
import requests

API = st.text_input("Backend URL", value="http://127.0.0.1:8000")
st.title("Sahaya — Accessible India Agent")

user_id = st.text_input("User ID", value="ridhi")
session_id = st.text_input("Session ID", value="sess1")
query = st.text_area("Type your request")

if st.button("Send"):
    payload = {"user_id": user_id, "session_id": session_id, "query": query}
    r = requests.post(f"{API}/chat", json=payload)
    if r.ok:
        st.success(r.json()["reply"])
    else:
        st.error("Request failed")


