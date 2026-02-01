import streamlit as st
from src.ui import hero, ad_box
from src.content import load_json

STRINGS = {
    "fr": {
        "kicker": "Regards multiples — environnement, climat, territoires",
        "title": "samirmeddeb.com",
        "sub": "Une plateforme pour capitaliser les savoirs, partager des productions, et favoriser un dialogue interdisciplinaire autour des transitions écologiques, climatiques et territoriales.",
        "region": "Priorités géographiques (démo) : Tunisie → région proche → Afrique",
        "highlights": "À la une",
        "lang": "Langue"
    },
    "en": {
        "kicker": "Multiple perspectives — environment, climate, territories",
        "title": "samirmeddeb.com",
        "sub": "A platform to consolidate knowledge, share work, and foster interdisciplinary dialogue on ecological, climate and territorial transitions.",
        "region": "Geographic focus (demo): Tunisia → nearby region → Africa",
        "highlights": "Highlights",
        "lang": "Language"
    },
    "ar": {
        "kicker": "رؤى متعددة — البيئة والمناخ والمجالات الترابية",
        "title": "samirmeddeb.com",
        "sub": "منصة لتجميع المعرفة ونشر الإنتاجات وتشجيع الحوار متعدد التخصصات حول التحولات البيئية والمناخية والترابية.",
        "region": "الأولوية الجغرافية (نسخة تجريبية): تونس → المنطقة القريبة → إفريقيا",
        "highlights": "مختارات",
        "lang": "اللغة"
    },
}

# Lang picker
lang = st.session_state.get("lang", "fr")
lang = st.sidebar.selectbox(STRINGS[lang]["lang"], ["fr", "en", "ar"], index=["fr","en","ar"].index(lang))
st.session_state.lang = lang
rtl = (lang == "ar")

s = STRINGS[lang]

hero(s["kicker"], s["title"], s["sub"], rtl=rtl)

cols = st.columns([1.35, 0.65], gap="large")

with cols[0]:
    st.subheader("Samir Meddeb")
    bio = (
        "Biographie (démo) : parcours, engagements et axes de réflexion. "
        "Ici tu mettras une photo + un texte court avec une idée forte."
    )
    if rtl:
        st.markdown(f'<div class="rtl">{bio}</div>', unsafe_allow_html=True)
        st.info(s["region"])
    else:
        st.write(bio)
        st.info(s["region"])

    st.divider()
    st.subheader(s["highlights"])
    st.write("— Sélection de contenus récents / populaires (démo).")

with cols[1]:
    ads = load_json("ads.json")
    for a in ads:
        ad_box(a["title"], a["body"])

    st.caption("Astuce démo : ces zones peuvent devenir “publicités” / “initiatives” / “événements”.")
