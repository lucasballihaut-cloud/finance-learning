import streamlit as st

import navigation_pages
from acteurs import ACTEURS
import parcours as pc
import progression as prog
from contenu import A_VENIR, modules
from i18n import t
from parcours import tr

st.title("Finance Learning")
st.markdown(t("Apprendre la finance de marché et préparer les entretiens de **stage, d'alternance, de VIE, de CDD ou de CDI (full time)** "
              "(sales, trading, structuration, recherche quantitative, asset management).",
              "Learn capital markets and prepare for **internship, apprenticeship, VIE, fixed-term or full-time** interviews "
              "(sales, trading, structuring, quantitative research, asset management)."))

data = prog.load()

with st.container(border=True):
    PARCOURS = pc.actif(data)
    if PARCOURS:
        st.markdown(t("**Ton parcours : ", "**Your path: ") + tr(pc.PROFILS[PARCOURS["profil"]]["nom"]) + "**  \n"
                    + t("Le menu ne montre que les cours utiles pour ce poste.", "The menu only shows the courses useful for this role."))
        st.page_link("vues/13_Parcours.py", label=t("Continuer mon parcours", "Continue my path"))
    else:
        st.markdown(t("**Parcours sur mesure** : dis-moi quel poste tu prépares (par exemple « quant chez JP Morgan » "
                      "ou « sales produits structurés à la Société Générale »), je garde seulement ce qui t'est utile.",
                      "**Tailored path**: tell me which role you are preparing for (e.g. \"quant at JP Morgan\" or "
                      "\"structured products sales at Société Générale\"), and I keep only what is useful to you."))
        st.page_link("vues/13_Parcours.py", label=t("Créer mon parcours", "Create my path"))

st.subheader(t("Qui fait quoi en finance ?", "Who does what in finance?"))
st.markdown(t("Avant de viser un poste, il faut savoir où il se trouve. On distingue le **sell side** (les banques, "
              "qui vendent des produits et des services) et le **buy side** (ceux qui investissent : sociétés de "
              "gestion, hedge funds, private equity).",
              "Before targeting a role, you need to know where it sits. There is the **sell side** (banks, which sell "
              "products and services) and the **buy side** (those who invest: asset managers, hedge funds, private equity)."))
for nom_fr, nom_en, texte_fr, texte_en in ACTEURS:
    with st.expander(t(nom_fr, nom_en)):
        st.markdown(t(texte_fr, texte_en))

st.subheader(t("Comment réviser", "How to study"))
c1, c2, c3 = st.columns(3)
with c1.container(border=True):
    st.markdown(t("**1. Apprendre**", "**1. Learn**"))
    st.markdown(t("Choisis un cours dans le menu **📘 Cours** à gauche, joue avec les calculateurs, marque-le comme lu.",
                  "Pick a course in the **📘 Courses** menu on the left, play with the calculators, mark it as read."))
    premier = next(iter(pc.chapitres_cles(PARCOURS["profil"]))) if PARCOURS else "marches"
    st.page_link(navigation_pages.COURS[premier], label=t("Commencer par le premier cours", "Start with the first course"), icon="📘")
with c2.container(border=True):
    st.markdown(t("**2. Vérifier**", "**2. Check**"))
    st.markdown(t("Passe le **✅ Quiz** du module, puis refais seulement tes erreurs jusqu'à 100 %.",
                  "Take the module **✅ Quiz**, then redo only your mistakes until you reach 100%."))
    st.page_link("vues/2_Quiz.py", label=t("Faire un quiz", "Take a quiz"), icon="✅")
with c3.container(border=True):
    st.markdown(t("**3. Ancrer**", "**3. Retain**"))
    st.markdown(t("Chaque jour : 10 **🃏 flashcards**, une série de **⏱️ calcul mental** et une question d'entretien.",
                  "Every day: 10 **🃏 flashcards**, one **⏱️ mental maths** set and one interview question."))
    st.page_link("vues/3_Flashcards.py", label=t("Réviser les flashcards", "Review flashcards"), icon="🃏")

st.subheader(t("Modules disponibles", "Available modules"))
VISIBLES = (set(pc.chapitres_cles(PARCOURS["profil"])) if PARCOURS and not PARCOURS.get("tout_afficher")
            else set(navigation_pages.COURS))
for m in [m for m in modules() if m["id"] in VISIBLES]:
    lus = len(data["chapitres_lus"].get(m["id"], []))
    best = prog.best_score(data, m["id"])
    with st.container(border=True):
        a, b = st.columns([3, 1])
        a.markdown(f"**{m['icone']} {m['titre']}**  \n{m['resume']}")
        a.progress(lus / len(m["chapitres"]), text=t(f"{lus} / {len(m['chapitres'])} chapitres lus",
                                                       f"{lus} / {len(m['chapitres'])} chapters read"))
        b.metric(t("Meilleur quiz", "Best quiz"), f"{best:.0%}" if best is not None else "—")
        c1, c2, _ = a.columns([1, 1, 2])
        if c1.button(t("📘 Ouvrir le cours", "📘 Open the course"), key=f"cours_{m['id']}"):
            st.switch_page(navigation_pages.COURS[m["id"]])
        if c2.button(t("✅ Faire le quiz", "✅ Take the quiz"), key=f"quiz_{m['id']}"):
            st.session_state["module_id"] = m["id"]
            st.switch_page("vues/2_Quiz.py")

if A_VENIR:
    st.subheader(t("Bientôt", "Coming soon"))
for icone, titre, desc in A_VENIR:
    st.markdown(f"- {icone} **{titre}** — {desc}")

if prog.WEB:
    st.caption(t("Version en ligne : ta progression reste dans cet onglet. Pense à la télécharger dans 📈 Ma progression.",
                 "Online version: your progress stays in this tab. Remember to download it in 📈 My progress."))
else:
    st.caption(t("Toute ta progression est enregistrée localement dans `data/progression.json`.",
                 "All your progress is saved locally in `data/progression.json`."))
