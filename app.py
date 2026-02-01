import uuid
import streamlit as st

from src.ui import load_css
from src.storage import bump_visits_once_per_session

st.set_page_config(
    page_title="samirmeddeb.com — Démo",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# CSS
load_css("assets/style.css")

# Compteur de visites (1 fois par session)
if "session_key" not in st.session_state:
    st.session_state.session_key = str(uuid.uuid4())

visits = bump_visits_once_per_session(st.session_state.session_key)

with st.sidebar:
    st.markdown("### 🌿 samirmeddeb.com (démo)")
    st.caption("Plateforme de partage, dialogue et réseautage autour des transitions.")
    st.metric("Visites (démo)", visits)

# Multipage (méthode moderne)
home = st.Page("pages/1_🏠_Accueil.py", title="Accueil", icon="🏠")
about = st.Page("pages/2_🧭_Présentation.py", title="Présentation", icon="🧭")
forum = st.Page("pages/3_💡_Forum_d_idées.py", title="Forum d’idées", icon="💡")
news = st.Page("pages/4_🗞️_Nouvelles.py", title="Nouvelles & bonnes pratiques", icon="🗞️")
prod = st.Page("pages/5_📚_Ma_production.py", title="Ma production", icon="📚")
stud = st.Page("pages/6_🧠_Études_stratégiques.py", title="Études & réflexions", icon="🧠")
contact = st.Page("pages/7_✉️_Contact.py", title="Contact", icon="✉️")

pg = st.navigation(
    {
        "Découvrir": [home, about, news],
        "Participer": [forum, contact],
        "Explorer": [prod, stud],
    }
)
pg.run()
