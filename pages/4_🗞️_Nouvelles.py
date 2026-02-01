import streamlit as st
from src.content import load_json
from src.ui import content_card

st.header("🗞️ Nouvelles & bonnes pratiques")
st.caption("Rubrique dynamique (démo) : actualités, projets, conférences, publications, veille sélective.")

items = load_json("news.json")
for it in items:
    # Adapt to card format
    item = {
        "kind": "Veille / Actualité",
        "title": it["title"],
        "author": it.get("source",""),
        "date": it.get("date",""),
        "domain": "",
        "keywords": [],
        "summary": it.get("summary",""),
    }
    content_card(item)
    st.write("")
