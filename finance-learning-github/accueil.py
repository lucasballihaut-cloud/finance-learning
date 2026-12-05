"""Accueil de l'espace connecté : message de bienvenue, avancement du parcours, récapitulatif des modules."""
import html

import streamlit as st

import compte
import navigation_pages
import parcours as pc
import progression as prog
from acteurs import ACTEURS
from contenu import modules, part
from i18n import t
from parcours import tr

data = prog.load()
PARCOURS = pc.actif(data)
MODS = modules()

st.html("""
<style>
.ac-hero { padding: 1.8rem 2rem; border-radius: 18px; margin-bottom: 0.6rem;
  background: linear-gradient(135deg, #eef3fb 0%, #f6f0fb 100%); border: 1px solid #e3e8f2; }
.ac-hero h1 { font-size: 2.3rem; line-height: 1.2; color: #1f4e79; margin: 0 0 0.5rem; padding: 0; }
.ac-hero p { font-size: 1.08rem; color: #4a4f5c; margin: 0; }
.ac-hero .ac-objectif { display: inline-block; margin-top: 0.9rem; padding: 0.3rem 0.8rem; border-radius: 1rem;
  background: #fff; border: 1px solid #d9def0; color: #1f4e79; font-weight: 600; font-size: 0.92rem; }
.ac-stats { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 0.6rem; margin: 0.4rem 0; }
.ac-stats div { border: 1px solid rgba(49,51,63,0.15); border-radius: 0.7rem; padding: 0.7rem 0.9rem; background: #fff; }
.ac-stats b { display: block; font-size: 1.5rem; color: #1f4e79; line-height: 1.2; }
.ac-stats span { font-size: 0.82rem; color: #666; }
</style>
""")

# ---------------------------------------------------------------- bienvenue
u = compte.utilisateur() or {}
prenom = (data.get("prenom") or u.get("prenom") or "").strip()
if prenom and not data.get("prenom"):
    data["prenom"] = prenom
    prog.save(data)

titre = (t(f"{prenom}, bienvenue dans votre espace de préparation", f"{prenom}, welcome to your preparation space")
         if prenom else t("Bienvenue dans votre espace de préparation", "Welcome to your preparation space"))
if PARCOURS:
    sous_titre = t("Content de te revoir ! Voici où tu en es et ce qui t'attend aujourd'hui.",
                   "Good to see you again! Here is where you stand and what's next today.")
    objectif = t("Objectif : ", "Goal: ") + tr(pc.PROFILS[PARCOURS["profil"]]["nom"])
    ent = pc.entreprise(PARCOURS.get("texte"))
    if ent:
        objectif += f" · {ent[0]}"
    badge = f'<div class="ac-objectif">{html.escape(objectif)}</div>'
else:
    sous_titre = t("Tout ce qu'il faut pour décrocher ton stage, ton alternance ou ton CDI en finance, au même endroit.",
                   "Everything you need to land your internship, apprenticeship or full-time role in finance, in one place.")
    badge = ""
st.html(f'<div class="ac-hero"><h1>{html.escape(titre)}</h1><p>{sous_titre}</p>{badge}</div>')

if not prenom:
    with st.form("prenom_form", border=False):
        c1, c2 = st.columns([3, 1], vertical_alignment="bottom")
        saisi = c1.text_input(t("Comment t'appelles-tu ?", "What's your first name?"), max_chars=40)
        if c2.form_submit_button(t("Valider", "Save"), width="stretch") and saisi.strip():
            data["prenom"] = saisi.strip()
            prog.save(data)
            st.rerun()

# ---------------------------------------------------------------- avancement
st.subheader(t("Ton avancement", "Your progress"))

if PARCOURS:
    cles = pc.chapitres_cles(PARCOURS["profil"])
    total = sum(len(c) for c in cles.values())
    faits = sum(len(set(c) & set(data["chapitres_lus"].get(m, []))) for m, c in cles.items())
    prochaine = None
    for mid, chaps in cles.items():
        lus = set(data["chapitres_lus"].get(mid, []))
        restants = [c for c in chaps if c not in lus]
        if restants:
            module = next(m for m in MODS if m["id"] == mid)
            titres = {c["id"]: c["titre"] for c in module["chapitres"]}
            prochaine = (mid, chaps.index(restants[0]), titres[restants[0]])
            break
    with st.container(border=True):
        a, b = st.columns([3, 1], vertical_alignment="center")
        a.markdown(t(f"**Ton parcours** : {faits} chapitres clés lus sur {total}",
                     f"**Your path**: {faits} of {total} key chapters read"))
        a.progress(faits / total if total else 0)
        if prochaine:
            mid, idx, titre_chap = prochaine
            a.caption(t(f"Prochaine étape : {navigation_pages.nom_court(mid)} — {titre_chap}",
                        f"Next step: {navigation_pages.nom_court(mid)} — {titre_chap}"))
            if b.button(t("Reprendre", "Resume"), type="primary", width="stretch"):
                st.session_state[f"chap_{mid}"] = idx
                st.session_state["parcours_focus"] = True
                st.switch_page(navigation_pages.COURS[mid])
        else:
            a.caption(t("Bravo, tous les chapitres clés sont lus ! Place aux quiz et aux questions d'entretien.",
                        "Well done, every key chapter is read! Time for quizzes and interview questions."))
        if b.button(t("Voir mon parcours", "See my path"), width="stretch"):
            st.switch_page("vues/13_Parcours.py")
else:
    with st.container(border=True):
        a, b = st.columns([3, 1], vertical_alignment="center")
        a.markdown(t("**Crée ton parcours sur mesure** : dis quel poste tu prépares (par exemple « quant chez JP Morgan » "
                     "ou « sales produits structurés à la Société Générale ») et l'app garde seulement ce qui t'est utile.",
                     "**Create your tailored path**: say which role you are preparing for (e.g. \"quant at JP Morgan\" or "
                     "\"structured products sales at Société Générale\") and the app keeps only what is useful to you."))
        if b.button(t("Créer mon parcours", "Create my path"), type="primary", width="stretch"):
            st.switch_page("vues/13_Parcours.py")

chapitres_lus = sum(len(v) for v in data["chapitres_lus"].values())
quiz_faits = len(data["quiz"])
scores = [prog.best_score(data, m["id"]) for m in MODS]
scores = [s for s in scores if s is not None]
# une carte est « validée » dès qu'on a cliqué « Je savais » (elle quitte la boîte 1) ; ratée, elle y retourne
cartes_sues = sum(1 for b in data["flashcards"].values() if b >= 2)
entretiens_ok = sum(1 for n in data["entretiens"].values() if n == 2)
bt_ok = sum(1 for v in data["brainteasers"].values() if v)
stats = [
    (chapitres_lus, t("chapitres lus", "chapters read")),
    (quiz_faits, t("quiz passés", "quizzes taken")),
    (f"{sum(scores) / len(scores):.0%}" if scores else "—", t("score moyen aux quiz", "average quiz score")),
    (cartes_sues, t("flashcards validées", "flashcards validated")),
    (entretiens_ok, t("questions d'entretien maîtrisées", "interview questions mastered")),
    (bt_ok, t("brainteasers résolus", "brainteasers solved")),
]
st.html('<div class="ac-stats">' + "".join(f"<div><b>{v}</b><span>{l}</span></div>" for v, l in stats) + "</div>")

# ---------------------------------------------------------------- récapitulatif des modules
st.subheader(t("Tous nos modules", "All our modules"))
st.caption(t("Les cours, du plus général au plus technique. Ceux de ton parcours sont mis en avant.",
             "The courses, from general to technical. Those in your path are highlighted."))
dans_parcours = set(pc.chapitres_cles(PARCOURS["profil"])) if PARCOURS else set()
visibles = dans_parcours if PARCOURS and not PARCOURS.get("tout_afficher") else set(navigation_pages.COURS)
for ligne in range(0, len(MODS), 3):
    cols = st.columns(3)
    for col, m in zip(cols, MODS[ligne:ligne + 3]):
        with col.container(border=True, height="stretch", key=f"case_module_{m['id']}"):
            lus = len(data["chapitres_lus"].get(m["id"], []))
            nb = len(m["chapitres"])
            etiquette = t(" · dans ton parcours", " · in your path") if m["id"] in dans_parcours else ""
            st.markdown(f"**{navigation_pages.nom_court(m['id'])}**")
            st.caption(t(f"{nb} chapitres{etiquette}", f"{nb} chapters{etiquette}"))
            st.markdown(m["resume"])
            st.progress(lus / nb, text=t(f"{lus} / {nb} lus", f"{lus} / {nb} read"))
            if m["id"] in visibles:
                if st.button(t("Ouvrir", "Open"), key=f"ouvrir_{m['id']}", width="stretch"):
                    st.switch_page(navigation_pages.COURS[m["id"]])
            else:
                st.caption(t("Hors de ton parcours (réactivable dans « Mon parcours »)",
                             "Outside your path (can be shown again in \"My path\")"))

st.subheader(t("Pour t'entraîner", "To practise"))
n_ent = len(part("entretiens").QUESTIONS)
n_bt = len(part("brainteasers").BRAINTEASERS)
outils = [
    ("vues/2_Quiz.py", "Quiz", t(f"{sum(len(m['quiz']) for m in MODS)} questions, module par module.",
                                 f"{sum(len(m['quiz']) for m in MODS)} questions, module by module.")),
    ("vues/3_Flashcards.py", "Flashcards", t("Des cartes à retourner pour retenir l'essentiel.",
                                             "Cards to flip to remember the essentials.")),
    ("vues/4_Entretiens.py", t("Questions d'entretien", "Interview questions"),
     t(f"{n_ent} questions corrigées, techniques et comportementales.", f"{n_ent} questions with model answers.")),
    ("vues/5_Brainteasers.py", "Brainteasers", t(f"{n_bt} énigmes de logique et de probabilités.",
                                                 f"{n_bt} logic and probability puzzles.")),
    ("vues/6_Calcul_mental.py", t("Calcul mental", "Mental maths"), t("Des séries chronométrées.", "Timed sets.")),
    ("vues/12_Offres.py", t("Offres de postes", "Job offers"), t("Toutes les offres des banques et des fonds.",
                                                                  "Every offer from banks and funds.")),
    ("vues/14_Visios.py", t("Visios avec des pros", "Calls with professionals"),
     t("Conseils CV, orientation, entretien blanc.", "CV advice, guidance, mock interview.")),
]
for ligne in range(0, len(outils), 4):
    cols = st.columns(4)
    for i, (col, (page, nom, desc)) in enumerate(zip(cols, outils[ligne:ligne + 4])):
        with col.container(border=True, height="stretch", key=f"case_outil_{ligne + i}"):
            st.page_link(page, label=f"**{nom}**")
            st.caption(desc)

# ---------------------------------------------------------------- repères
st.subheader(t("Qui fait quoi en finance ?", "Who does what in finance?"))
st.markdown(t("Avant de viser un poste, il faut savoir où il se trouve. On distingue le **sell side** (les banques, "
              "qui vendent des produits et des services) et le **buy side** (ceux qui investissent : sociétés de "
              "gestion, hedge funds, private equity).",
              "Before targeting a role, you need to know where it sits. There is the **sell side** (banks, which sell "
              "products and services) and the **buy side** (those who invest: asset managers, hedge funds, private equity)."))
for nom_fr, nom_en, texte_fr, texte_en in ACTEURS:
    with st.expander(t(nom_fr, nom_en)):
        st.markdown(t(texte_fr, texte_en))
