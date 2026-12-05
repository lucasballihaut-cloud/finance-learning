import random

import streamlit as st

import parcours as pc
import progression as prog
from contenu import part
from i18n import t

ent = part("entretiens")
NOTES = [t("🔴 À retravailler", "🔴 Needs work"), t("🟠 Moyen", "🟠 Fair"), t("🟢 Maîtrisé", "🟢 Mastered")]
TOUS = ent.METIERS[0]  # « Tous » / « All »

st.title(t("Questions d'entretien", "Interview questions"))
st.caption(t("Entraîne-toi à répondre **à voix haute** avant d'ouvrir le corrigé, puis note-toi honnêtement. "
             "Les corrigés donnent une structure : adapte-les à ton parcours.",
             "Practise answering **out loud** before opening the model answer, then grade yourself honestly. "
             "The model answers give a structure: adapt them to your own background."))

data = prog.load()
PARCOURS = pc.actif(data)
if PARCOURS and "ent_themes" not in st.session_state:
    st.session_state["ent_themes"] = pc.PROFILS[PARCOURS["profil"]]["themes"]
with st.sidebar:
    metier = st.selectbox(t("Métier visé", "Target role"), ent.METIERS,
                          index=pc.PROFILS[PARCOURS["profil"]]["metier"] if PARCOURS else 0)
    types = st.multiselect("Type", ent.TYPES, default=ent.TYPES)
    themes_idx = st.multiselect(t("Thème", "Theme"), list(range(len(ent.THEMES))), format_func=ent.THEMES.__getitem__,
                                placeholder=t("Tous les thèmes", "All themes"), key="ent_themes")
    themes = [ent.THEMES[i] for i in themes_idx] or ent.THEMES
    recherche = st.text_input(t("🔎 Rechercher", "🔎 Search"), key="ent_search")
    seulement = st.checkbox(t("Masquer les questions maîtrisées", "Hide mastered questions"))

selection = [q for q in ent.QUESTIONS
             if (metier == TOUS or metier in q["metiers"] or TOUS in q["metiers"])
             and q["type"] in types
             and q["theme"] in themes
             and (not recherche or recherche.lower() in (q["question"] + q["corrige"]).lower())
             and not (seulement and data["entretiens"].get(q["id"]) == 2)]

notes = [data["entretiens"].get(q["id"]) for q in selection]
c1, c2, c3 = st.columns(3)
c1.metric("Questions", len(selection))
c2.metric(t("Maîtrisées", "Mastered"), sum(n == 2 for n in notes))
c3.metric(t("Pas encore notées", "Not graded yet"), sum(n is None for n in notes))


def save_note(qid, key):
    value = st.session_state[key]
    if value is not None:
        data["entretiens"][qid] = value
        prog.save(data)


if selection and st.button(t("🎲 Simulation : une question au hasard", "🎲 Mock interview: a random question")):
    st.session_state["ent_tirage"] = random.choice(selection)["id"]
tirage = st.session_state.get("ent_tirage")

for q in selection:
    note = data["entretiens"].get(q["id"])
    label = f"{NOTES[note][:1] if note is not None else '⚪'} [{q['theme']}] {q['question']}"
    with st.expander(label, expanded=q["id"] == tirage):
        st.caption(f"{q['type']} · " + t("Métiers : ", "Roles: ") + ", ".join(q["metiers"]))
        if st.toggle(t("Afficher le corrigé", "Show the model answer"), key=f"show_{q['id']}"):
            st.markdown(q["corrige"])
        key = f"note_{q['id']}"
        st.radio(t("Comment t'en es-tu sorti ?", "How did you do?"), [0, 1, 2], format_func=NOTES.__getitem__,
                 index=note, horizontal=True, key=key, on_change=save_note, args=(q["id"], key))
