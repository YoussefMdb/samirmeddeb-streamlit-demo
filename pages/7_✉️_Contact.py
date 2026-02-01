import streamlit as st
from src.storage import add_contact_message

st.header("✉️ Contact")
st.caption("Formulaire (démo). Les messages sont stockés localement (SQLite). Plus tard : envoi email / CRM / Google Sheet.")

with st.form("contact_form", clear_on_submit=True):
    name = st.text_input("Nom (optionnel)")
    email = st.text_input("Email (optionnel)")
    subject = st.text_input("Sujet (optionnel)")
    message = st.text_area("Message *", height=180, placeholder="Votre message…")
    ok = st.form_submit_button("Envoyer")

    if ok:
        if not message.strip():
            st.error("Merci d’écrire un message.")
        else:
            add_contact_message(message=message, name=name, email=email, subject=subject)
            st.success("Message reçu (démo).")
