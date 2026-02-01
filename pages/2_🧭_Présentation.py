import streamlit as st
from src.ui import hero

lang = st.session_state.get("lang", "fr")
rtl = (lang == "ar")

hero(
    "Vision & valeurs",
    "Présentation du site",
    "Transparence, partage du savoir, dialogue interdisciplinaire et engagement pour un avenir durable — version démonstration.",
    rtl=rtl,
)

st.markdown(
    """
- **Objectif** : diffuser des connaissances et des productions (écrits, posters, photos, vidéos).
- **Dynamique** : ouvrir un espace de dialogue et de contributions (forum).
- **Navigation** : accès par domaines et recherche transversale.
    """
)

st.info("Cette page est une base : on pourra la rendre plus narrative (timeline, carte, citations, etc.).")
