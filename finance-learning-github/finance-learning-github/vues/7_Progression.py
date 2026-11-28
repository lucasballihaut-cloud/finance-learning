import pandas as pd
import streamlit as st

import progression as prog
from contenu import all_flashcards, modules, part
from i18n import t

BRAINTEASERS = part("brainteasers").BRAINTEASERS
QUESTIONS = part("entretiens").QUESTIONS
MODULES = modules()

st.title(t("📈 Ma progression", "📈 My progress"))
if prog.WEB:
    st.info(t("Version en ligne : ta progression est gardée tant que cet onglet reste ouvert. "
              "**Télécharge-la** en bas de page pour la retrouver la prochaine fois (puis réimporte-la).",
              "Online version: your progress is kept as long as this tab stays open. "
              "**Download it** at the bottom of the page to get it back next time (then import it)."))
else:
    st.caption(t("Sauvegardée automatiquement dans `data/progression.json`.",
                 "Saved automatically in `data/progression.json`."))

data = prog.load()

# ---------- Vue d'ensemble ----------
n_chap = sum(len(m["chapitres"]) for m in MODULES)
n_lus = sum(len(data["chapitres_lus"].get(m["id"], [])) for m in MODULES)
cards = all_flashcards()
maitrisees = sum(data["flashcards"].get(c["id"], 1) >= 4 for c in cards)
c1, c2, c3, c4 = st.columns(4)
c1.metric(t("Chapitres lus", "Chapters read"), f"{n_lus} / {n_chap}")
c2.metric(t("Quiz passés", "Quizzes taken"), len(data["quiz"]))
c3.metric(t("Flashcards en boîte 4-5", "Flashcards in box 4-5"), f"{maitrisees} / {len(cards)}")
c4.metric(t("Questions d'entretien maîtrisées", "Interview questions mastered"),
          f"{sum(v == 2 for v in data['entretiens'].values())} / {len(QUESTIONS)}")

# ---------- Par module ----------
st.subheader(t("Par module", "By module"))
rows = []
for m in MODULES:
    attempts = [a for a in data["quiz"] if a["module"] == m["id"]]
    stats = prog.question_stats(data, m["id"])
    best = prog.best_score(data, m["id"])
    rows.append({
        "Module": f"{m['icone']} {m['titre']}",
        t("Chapitres lus", "Chapters read"): f"{len(data['chapitres_lus'].get(m['id'], []))} / {len(m['chapitres'])}",
        t("Quiz passés", "Quizzes taken"): len(attempts),
        t("Meilleur score", "Best score"): f"{best:.0%}" if best is not None else "—",
        t("Dernier score", "Last score"): f"{attempts[-1]['score'] / attempts[-1]['total']:.0%}" if attempts else "—",
        t("Questions vues", "Questions seen"): f"{len(stats)} / {len(m['quiz'])}",
        t("À revoir", "To review"): len(prog.missed_questions(data, m["id"])),
    })
st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")

if data["quiz"]:
    st.subheader(t("Évolution des scores de quiz", "Quiz scores over time"))
    col_try, col_score = t("Tentative", "Attempt"), "Score (%)"
    hist = pd.DataFrame([{col_try: i + 1, "Module": a["module"], col_score: 100 * a["score"] / a["total"]}
                         for i, a in enumerate(data["quiz"])])
    st.line_chart(hist.pivot_table(index=col_try, columns="Module", values=col_score))

    st.subheader(t("Questions les plus ratées", "Most missed questions"))
    worst = []
    for m in MODULES:
        qs = {q["id"]: q for q in m["quiz"]}
        for qid, (good, n) in prog.question_stats(data, m["id"]).items():
            if qid in qs and good < n:
                worst.append({"Module": m["titre"], "Question": qs[qid]["question"],
                              t("Réussite", "Success"): f"{good} / {n}", "_taux": good / n})
    if worst:
        df = pd.DataFrame(worst).sort_values("_taux").drop(columns="_taux").head(10)
        st.dataframe(df, hide_index=True, width="stretch")
    else:
        st.success(t("Aucune question ratée pour l'instant 👏", "No missed questions so far 👏"))

# ---------- Autres activités ----------
col1, col2 = st.columns(2)
with col1:
    st.subheader("Flashcards")
    boxes = pd.Series([data["flashcards"].get(c["id"], 1) for c in cards]).value_counts()
    st.bar_chart(pd.DataFrame({t("Cartes", "Cards"): [int(boxes.get(b, 0)) for b in range(1, 6)]},
                              index=[t(f"Boîte {b}", f"Box {b}") for b in range(1, 6)]))
with col2:
    st.subheader(t("Brainteasers et calcul mental", "Brainteasers and mental maths"))
    st.metric(t("Brainteasers résolus", "Brainteasers solved"),
              f"{sum(bool(v) for v in data['brainteasers'].values())} / {len(BRAINTEASERS)}")
    if data["calcul"]:
        last = data["calcul"][-1]
        st.metric(t("Dernière série de calcul", "Last mental maths set"), f"{last['score']} / {last['total']}",
                  help=t(f"{last['secondes'] / last['total']:.1f} s par calcul",
                         f"{last['secondes'] / last['total']:.1f} s per calculation"))

# ---------- Sauvegarder / restaurer ----------
st.subheader(t("Sauvegarder ou restaurer ma progression", "Save or restore my progress"))
c1, c2 = st.columns(2)
c1.download_button(t("⬇️ Télécharger ma progression", "⬇️ Download my progress"), prog.to_json(data),
                   file_name="progression-finance-learning.json", mime="application/json", type="primary")
fichier = c2.file_uploader(t("⬆️ Importer une progression (fichier .json)", "⬆️ Import a progress file (.json)"),
                           type="json")
if fichier is not None and st.session_state.get("import_fait") != fichier.file_id:
    try:
        prog.save(prog.from_json(fichier.getvalue().decode("utf-8")))
        st.session_state["import_fait"] = fichier.file_id
        st.success(t("Progression importée.", "Progress imported."))
        st.rerun()
    except (ValueError, UnicodeDecodeError) as err:
        st.error(t(f"Ce fichier n'est pas une progression valide ({err}).",
                   f"This file is not a valid progress file ({err})."))

# ---------- Réinitialiser ----------
with st.expander(t("⚠️ Remettre ma progression à zéro", "⚠️ Reset my progress")):
    st.write(t("Efface tous les scores, chapitres lus, flashcards et notes. Action irréversible.",
               "Erases all scores, chapters read, flashcards and grades. This cannot be undone."))
    if st.checkbox(t("Je confirme vouloir tout effacer", "I confirm I want to erase everything")):
        if st.button(t("Tout effacer", "Erase everything"), type="primary"):
            prog.save(prog.empty())
            kept = {k: st.session_state[k] for k in ("lang", "lang_pick") if k in st.session_state}
            st.session_state.clear()
            st.session_state.update(kept)
            st.rerun()
