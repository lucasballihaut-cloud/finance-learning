"""Point d'entrée de l'application Finance Prep : définit le menu de navigation.

Lancer avec :  streamlit run app.py
Chaque page vit dans son propre fichier (accueil.py et le dossier vues/).
"""
from pathlib import Path

import streamlit as st

from i18n import selector, t

# Chemins calculés à partir de ce fichier : l'app marche même lancée depuis un autre dossier
# (par exemple en ligne, quand le projet est dans un sous-dossier du dépôt GitHub).
ASSETS = Path(__file__).parent / "assets"

st.set_page_config(page_title="Finance Prep", page_icon=str(ASSETS / "logo_icon.svg"), layout="wide")
st.logo(str(ASSETS / "logo.svg"), icon_image=str(ASSETS / "logo_icon.svg"))
selector()  # FR / EN en haut à droite de chaque page

PAGES = {
    "": [st.Page("accueil.py", title=t("Accueil", "Home"), icon="🏠", default=True)],
    t("Apprendre", "Learn"): [
        st.Page("vues/1_Cours.py", title=t("Cours", "Courses"), icon="📘"),
        st.Page("vues/8_Lexique.py", title=t("Lexique", "Glossary"), icon="📖"),
        st.Page("vues/3_Flashcards.py", title="Flashcards", icon="🃏"),
        st.Page("vues/2_Quiz.py", title="Quiz", icon="✅"),
        st.Page("vues/10_Strategies.py", title=t("Stratégies de trading", "Trading strategies"), icon="♟️"),
        st.Page("vues/11_Risques.py", title=t("Risques", "Risk"), icon="⚠️"),
    ],
    t("Préparation entretien", "Interview prep"): [
        st.Page("vues/9_Culture_generale.py", title=t("Culture générale", "General knowledge"), icon="🌍"),
        st.Page("vues/4_Entretiens.py", title=t("Questions d'entretien", "Interview questions"), icon="🎤"),
        st.Page("vues/5_Brainteasers.py", title="Brainteasers", icon="🧠"),
        st.Page("vues/6_Calcul_mental.py", title=t("Calcul mental", "Mental maths"), icon="⏱️"),
    ],
    t("Suivi", "Tracking"): [st.Page("vues/7_Progression.py", title=t("Ma progression", "My progress"), icon="📈")],
}

st.navigation(PAGES).run()
