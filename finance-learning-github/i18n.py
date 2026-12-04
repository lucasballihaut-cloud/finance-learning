"""Langue de l'interface (FR / EN).

La langue choisie est gardée dans st.session_state["lang"]. `t("texte FR", "text EN")`
renvoie le texte dans la langue courante. Un lien terminé par ?lang=en ouvre l'app en anglais.
"""
import streamlit as st

LANGS = ("fr", "en")


def lang():
    try:
        return st.session_state.get("lang", "fr")
    except Exception:  # hors de Streamlit (tests) : français
        return "fr"


def t(fr, en):
    return en if lang() == "en" else fr


def selector():
    """Sélecteur FR / EN, à afficher une fois par exécution (dans app.py)."""
    if "lang" not in st.session_state:
        wanted = st.query_params.get("lang", "fr")
        st.session_state["lang"] = wanted if wanted in LANGS else "fr"
    st.session_state.setdefault("lang_pick", st.session_state["lang"])

    def keep():
        if st.session_state["lang_pick"] is None:  # clic sur la langue déjà choisie : on la garde
            st.session_state["lang_pick"] = st.session_state["lang"]
        else:
            st.session_state["lang"] = st.session_state["lang_pick"]

    # Conteneur aligné à droite : le sélecteur reste en haut à droite, même sur téléphone
    with st.container(horizontal=True, horizontal_alignment="right"):
        st.segmented_control("Langue / Language", LANGS, key="lang_pick", on_change=keep,
                             format_func=lambda x: {"fr": "🇫🇷 FR", "en": "🇬🇧 EN"}[x],
                             label_visibility="collapsed")
