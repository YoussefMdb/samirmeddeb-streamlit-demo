import streamlit as st
from src.content import load_json, filter_items, DOMAINS
from src.ui import content_card

st.header("📚 Ma production")
st.caption("Explorer les contenus (démo) : écrits, posters, photos, vidéos. Filtrer par domaines, auteur, mots-clés.")

items = load_json("content.json")

kinds = ["Tous"] + sorted(list({it.get("kind","") for it in items if it.get("kind")}))
authors = ["Tous"] + sorted(list({it.get("author","") for it in items if it.get("author")}))

c1, c2, c3 = st.columns([1.2, 1, 1], gap="medium")
with c1:
    q = st.text_input("Recherche (mots-clés)", placeholder="ex: Tunisie, gouvernance, zones humides…")
with c2:
    domain = st.selectbox("Domaine", ["Tous"] + DOMAINS, index=0)
with c3:
    kind = st.selectbox("Type", kinds, index=0)

author = st.selectbox("Auteur", authors, index=0)

filtered = filter_items(items, q=q, domain=domain, author=author, kind=kind)

st.write(f"**{len(filtered)}** résultat(s)")
st.divider()

if not filtered:
    st.info("Aucun contenu ne correspond à ces filtres.")
else:
    for it in filtered:
        content_card(it)
        # Option “voir plus”
        with st.expander("Voir plus (démo)"):
            st.write("Ici : contenu complet, PDF, galerie photo, vidéo intégrée, etc.")
            if it.get("kind") == "Vidéo":
                st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
