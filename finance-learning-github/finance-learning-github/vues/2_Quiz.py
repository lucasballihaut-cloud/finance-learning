import random

import pandas as pd
import streamlit as st

import progression as prog
import quiz_engine as qe
from i18n import lang, t
from ui import module_picker, score_color

module = module_picker()
data = prog.load()
questions = {q["id"]: q for q in module["quiz"]}

st.title(f"✅ Quiz — {module['titre']}")

missed = prog.missed_questions(data, module["id"])
best = prog.best_score(data, module["id"])
c1, c2, c3 = st.columns(3)
c1.metric(t("Questions dans le module", "Questions in the module"), len(questions))
c2.metric(t("Meilleur score", "Best score"), f"{best:.0%}" if best is not None else "—")
c3.metric(t("Questions à revoir", "Questions to review"), len(missed))

# ---------- Lancer un quiz ----------
MODES = [t("Tout le module", "Whole module"), t("Seulement mes erreurs", "Only my mistakes")]
with st.sidebar:
    st.subheader(t("Nouveau quiz", "New quiz"))
    mode = st.radio("Questions", [0, 1], format_func=MODES.__getitem__, disabled=not missed,
                    help=t("« Mes erreurs » = questions ratées lors de ta dernière tentative.",
                           "“My mistakes” = questions you got wrong on your last attempt."))
    n = st.slider(t("Nombre de questions", "Number of questions"), 3, len(questions), min(10, len(questions)))
    start = st.button(t("🎲 Lancer un nouveau quiz", "🎲 Start a new quiz"), type="primary", width="stretch")

quiz = st.session_state.get("quiz")
if start or quiz is None or quiz["module"] != module["id"]:
    ids = [q["id"] for q in qe.pick_questions(module["quiz"], n, missed if mode == 1 and missed else None)]
    quiz = {"module": module["id"], "ids": ids, "nonce": random.randint(0, 10 ** 9), "result": None}
    st.session_state["quiz"] = quiz

st.caption(t("Pour les réponses numériques, tu peux écrire « 7,88 » ou « 7.88 ». "
             "Les pourcentages s'écrivent sans le signe % (ex. −2,5 pour −2,5 %).",
             "For numerical answers you can type “7.88” or “7,88”. "
             "Write percentages without the % sign (e.g. −2.5 for −2.5%)."))

# ---------- Formulaire ----------
if quiz["result"] is None:
    with st.form(f"quiz_form_{quiz['nonce']}"):
        answers = {}
        for i, qid in enumerate(quiz["ids"], 1):
            q = questions[qid]
            st.markdown(f"**Question {i}.** {q['question']}")
            if q["type"] == "qcm":
                answers[qid] = st.radio(t("Ta réponse", "Your answer"), range(len(q["choix"])), index=None,
                                        format_func=lambda k, q=q: q["choix"][k],
                                        key=f"{quiz['nonce']}_{qid}", label_visibility="collapsed")
            else:
                answers[qid] = st.text_input(t("Ta réponse", "Your answer"), key=f"{quiz['nonce']}_{qid}",
                                             placeholder=t("Ta réponse (nombre)", "Your answer (number)"),
                                             label_visibility="collapsed")
            st.divider()
        submitted = st.form_submit_button(t("📝 Valider mes réponses", "📝 Submit my answers"), type="primary")
    if submitted:
        score, details = qe.grade([questions[i] for i in quiz["ids"]], answers)
        prog.record_quiz(data, module["id"], score, len(quiz["ids"]), details)
        prog.save(data)
        quiz["result"] = {"score": score, "details": details, "answers": answers}
        st.rerun()

# ---------- Correction ----------
else:
    res = quiz["result"]
    total = len(quiz["ids"])
    pct = res["score"] / total
    st.subheader(f"{score_color(pct)} Score : {res['score']} / {total} ({pct:.0%})")
    if pct == 1:
        st.balloons()
    st.caption(t("Ton score est enregistré dans ta progression.", "Your score has been saved to your progress."))
    none = t("(pas de réponse)", "(no answer)")
    for i, qid in enumerate(quiz["ids"], 1):
        q, ok, ans = questions[qid], res["details"][qid], res["answers"].get(qid)
        with st.container(border=True):
            st.markdown(f"{'✅' if ok else '❌'} **Question {i}.** {q['question']}")
            if q["type"] == "qcm":
                given = q["choix"][ans] if ans is not None else none
                good = q["choix"][q["reponse"]]
            else:
                given = ans if ans else none
                good = f"{q['reponse']:g}"
                if lang() == "fr":
                    good = good.replace(".", ",")
            st.markdown(t(f"Ta réponse : {given}  \nBonne réponse : **{good}**",
                          f"Your answer: {given}  \nCorrect answer: **{good}**"))
            st.markdown(f"💡 {q['explication']}")
    if st.button(t("🔁 Recommencer avec de nouvelles questions", "🔁 Start again with new questions"), type="primary"):
        del st.session_state["quiz"]
        st.rerun()

# ---------- Historique ----------
attempts = [a for a in data["quiz"] if a["module"] == module["id"]]
if attempts:
    st.subheader(t("Historique de ce module", "History for this module"))
    col_score, col_good = t("Score (%)", "Score (%)"), t("Bonnes réponses", "Correct answers")
    hist = pd.DataFrame([{"Date": a["date"].replace("T", " "), col_score: round(100 * a["score"] / a["total"]),
                          col_good: f"{a['score']} / {a['total']}"} for a in attempts])
    st.line_chart(hist.set_index("Date")[col_score])
    st.dataframe(hist.iloc[::-1], hide_index=True, width="stretch")
