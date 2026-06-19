import streamlit as st
import joblib

model = joblib.load("scam_model.pkl")

st.title("AI Scam Call & Fraud Detection System")

message = st.text_area("Enter Message")

if st.button("Check"):
    prediction = model.predict([message])

    if prediction[0] == 1:
        st.error("SCAM CALL / FRAUD ALERT")
    else:
        st.success("SAFE CALL")