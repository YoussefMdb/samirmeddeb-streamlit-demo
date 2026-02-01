import streamlit as st
from src.storage import add_forum_post, list_forum_posts
from src.content import DOMAINS

st.header("💡 Forum d’idées")
st.caption("Espace participatif (démo). Contributions soumises ici sont affichées et stockées localement (SQLite).")

with st.expander("Charte & modération (démo)", expanded=True):
    st.write(
        "Modération éthique : respect, rigueur, créativité. "
        "Les contenus offensants, diffamatoires ou non sourcés peuvent être retirés."
    )

st.subheader("Soumettre une contribution")
with st.form("forum_form", clear_on_submit=True):
    title = st.text_input("Titre *")
    category = st.selectbox("Type", ["Réflexion", "Analyse", "Témoignage", "Initiative", "Proposition"], index=0)
    domain = st.selectbox("Domaine", [""] + DOMAINS, index=0)
    author_name = st.text_input("Nom (optionnel)")
    author_email = st.text_input("Email (optionnel)")
    content = st.text_area("Contenu *", height=180, placeholder="Votre texte…")
    submitted = st.form_submit_button("Publier")

    if submitted:
        if not title.strip() or not content.strip():
            st.error("Merci de remplir au minimum le titre et le contenu.")
        else:
            add_forum_post(
                title=title,
                content=content,
                domain=domain,
                category=category,
                author_name=author_name,
                author_email=author_email,
            )
            st.success("Contribution publiée (démo).")

st.divider()
st.subheader("Dernières contributions")

posts = list_forum_posts(limit=30)
if not posts:
    st.info("Aucune contribution pour le moment.")
else:
    for p in posts:
        meta = " • ".join([x for x in [p.get("created_at"), p.get("category"), p.get("domain"), p.get("author_name")] if x])
        with st.container(border=True):
            st.markdown(f"**{p.get('title','')}**")
            st.caption(meta)
            st.write(p.get("content", ""))
