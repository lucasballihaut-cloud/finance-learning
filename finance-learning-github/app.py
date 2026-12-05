"""Point d'entrée de l'application Finance Learning : définit le menu de navigation.

Lancer avec :  streamlit run app.py
Chaque page vit dans son propre fichier (accueil.py et le dossier vues/).
"""
from pathlib import Path

import streamlit as st

import compte
import navigation_pages
import parcours as pc
import progression as prog
from contenu import NOMS_MODULES, get_module
from i18n import selector, t
from ui import render_course
import vitrine

# Chemins calculés à partir de ce fichier : l'app marche même lancée depuis un autre dossier
# (par exemple en ligne, quand le projet est dans un sous-dossier du dépôt GitHub).
ASSETS = Path(__file__).parent / "assets"

st.set_page_config(page_title="Finance Learning", page_icon=str(ASSETS / "logo_icon.svg"), layout="wide")
st.logo(str(ASSETS / "logo.svg"), icon_image=str(ASSETS / "logo_icon.svg"), size="large")
selector()  # FR / EN en haut à droite de chaque page

# Titres des sections du menu de gauche (Cours, Pratiquer…) plus visibles que les pages
st.html("""
<style>
[data-testid="stNavSectionHeader"] p {
    font-weight: 800;
    font-size: 0.92rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #1f4e79;
}
[data-testid="stNavSectionHeader"] { margin-top: 0.6rem; }

/* Cases qui s'éclairent en bleu au passage de la souris */
[class*="st-key-case_"], .ac-stats > div, .vt-chiffres > div, .vt-carte {
    transition: border-color 0.15s, background-color 0.15s, box-shadow 0.15s, transform 0.15s;
}
[class*="st-key-case_"]:hover, .ac-stats > div:hover, .vt-chiffres > div:hover, .vt-carte:hover {
    border-color: #2e6da4 !important;
    background-color: #eef4fb !important;
    box-shadow: 0 6px 18px rgba(31, 78, 121, 0.16);
    transform: translateY(-2px);
}
</style>
""")



# Accès réservé aux abonnés : sinon, seule la page de présentation est visible (voir compte.py et vitrine.py)
if not compte.mode_developpement() and not compte.abonnement_actif():
    vitrine.afficher()
    st.stop()


def bloc_compte():
    """En bas du menu de gauche : compte connecté, gestion de l'abonnement, déconnexion."""
    u = compte.utilisateur()
    if not u:
        if st.session_state.get("acces_code"):
            with st.sidebar:
                st.divider()
                if st.button(t("Quitter", "Leave")):
                    compte.deconnecter()
                    st.rerun()
        return
    with st.sidebar:
        st.divider()
        st.caption(u["email"])
        if st.session_state.get("lien_gestion"):
            st.link_button(t("Ouvrir mon espace abonnement", "Open my subscription space"), st.session_state["lien_gestion"])
        elif st.button(t("Gérer mon abonnement", "Manage my subscription")):
            try:
                st.session_state["lien_gestion"] = compte.lien_gestion()
            except Exception:
                st.session_state["lien_gestion"] = None
            if not st.session_state["lien_gestion"]:
                st.sidebar.info(t("Aucun abonnement payant sur ce compte.", "No paid subscription on this account."))
            else:
                st.rerun()
        if st.button(t("Se déconnecter", "Sign out")):
            compte.deconnecter()
            st.rerun()


bloc_compte()

PARCOURS = pc.actif(prog.load())
CLES = pc.chapitres_cles(PARCOURS["profil"]) if PARCOURS else {}


def page_cours(module_id):
    """Crée la page d'un module de cours (une entrée du menu de gauche)."""
    def page():
        st.session_state["module_id"] = module_id  # le quiz s'ouvre ensuite sur ce module
        module = get_module(module_id)
        cles = CLES.get(module_id)
        if cles and len(cles) < len(module["chapitres"]):
            st.session_state.setdefault("parcours_focus", True)
            focus = st.toggle(t(f"Seulement les {len(cles)} chapitres utiles pour mon parcours",
                                f"Only the {len(cles)} chapters useful for my path"), key="parcours_focus")
            if focus:
                module = dict(module, chapitres=[c for c in module["chapitres"] if c["id"] in cles])
        render_course(module)
    page.__name__ = f"cours_{module_id}"
    return st.Page(page, title=navigation_pages.nom_court(module_id),
                   url_path=f"cours_{module_id}")


navigation_pages.COURS.clear()
navigation_pages.COURS.update({mid: page_cours(mid) for mid in NOMS_MODULES})

STRATEGIES = st.Page("vues/10_Strategies.py", title=t("Stratégies de trading", "Trading strategies"))
RISQUES = st.Page("vues/11_Risques.py", title=t("Risques", "Risk"))
MON_PARCOURS = st.Page("vues/13_Parcours.py", title=t("Mon parcours", "My learning path"))

if PARCOURS and not PARCOURS.get("tout_afficher"):
    # Parcours sur mesure : seulement les cours utiles, dans l'ordre du parcours
    utiles = pc.pages(PARCOURS["profil"])
    cours = [navigation_pages.COURS[mid] for mid in CLES]
    cours += [p for chemin, p in [(pc.STRATEGIES, STRATEGIES), (pc.RISQUES, RISQUES)] if chemin in utiles]
    section_cours = t("Cours de mon parcours", "My path's courses")
else:
    cours = list(navigation_pages.COURS.values()) + [STRATEGIES, RISQUES]
    section_cours = t("Cours", "Courses")

PAGES = {
    "": [st.Page("accueil.py", title=t("Accueil", "Home"), default=True), MON_PARCOURS],
    section_cours: cours,
    t("Pratiquer", "Practise"): [
        st.Page("vues/8_Lexique.py", title=t("Lexique", "Glossary")),
        st.Page("vues/3_Flashcards.py", title="Flashcards"),
        st.Page("vues/2_Quiz.py", title="Quiz"),
    ],
    t("Préparation entretien", "Interview prep"): [
        st.Page("vues/9_Culture_generale.py", title=t("Culture générale", "General knowledge")),
        st.Page("vues/4_Entretiens.py", title=t("Questions d'entretien", "Interview questions")),
        st.Page("vues/5_Brainteasers.py", title="Brainteasers"),
        st.Page("vues/6_Calcul_mental.py", title=t("Calcul mental", "Mental maths")),
        st.Page("vues/12_Offres.py", title=t("Offres de postes", "Job offers")),
    ],
    t("Accompagnement", "Coaching"): [
        st.Page("vues/14_Visios.py", title=t("Visios avec des pros", "Calls with professionals")),
    ],
    t("Suivi", "Tracking"): [st.Page("vues/7_Progression.py", title=t("Ma progression", "My progress"))],
}

st.navigation(PAGES, expanded=True).run()
