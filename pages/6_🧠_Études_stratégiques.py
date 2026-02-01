import streamlit as st
from src.ui import hero, content_card

hero("Travaux", "Études & réflexions stratégiques", "Espace pour des notes structurées, diagnostics, scénarios, propositions.", rtl=False)

demo = [
    {
        "kind": "Étude (démo)",
        "title": "Cadre d’analyse : transition écologique & territoriale",
        "author": "Samir Meddeb",
        "date": "2025-08-01",
        "domain": "Territoire et aménagement",
        "keywords": ["scénarios", "indicateurs", "gouvernance"],
        "summary": "Structure type : problématique → objectifs → données → scénarios → recommandations → suivi.",
    },
    {
        "kind": "Note (démo)",
        "title": "Dialogue interdisciplinaire : méthode de travail",
        "author": "Samir Meddeb",
        "date": "2025-06-15",
        "domain": "Culture, sciences et éducation",
        "keywords": ["atelier", "forum", "intelligence collective"],
        "summary": "Comment organiser des contributions : charte, modération, mise en forme, synthèses et capitalisation.",
    },
]

for it in demo:
    content_card(it)
    st.write("")
