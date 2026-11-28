import random
import time

import pandas as pd
import streamlit as st

import calcul
import progression as prog
import quiz_engine as qe
from i18n import lang, t

TYPES = calcul.types(lang())

st.title(t("⏱️ Calcul mental", "⏱️ Mental maths"))
st.caption(t("Les tests en ligne des banques (et les traders en entretien) demandent des calculs rapides "
             "et justes, sans calculatrice. Vise la précision d'abord, la vitesse ensuite.",
             "Banks' online tests (and traders in interviews) expect fast, accurate calculations "
             "without a calculator. Aim for accuracy first, then speed."))

data = prog.load()
session = st.session_state.get("calc")

if session is None:
    c1, c2 = st.columns(2)
    kind = c1.selectbox(t("Type d'exercice", "Exercise type"), list(TYPES), format_func=TYPES.get)
    n = c2.select_slider(t("Nombre de calculs", "Number of calculations"), [5, 10, 20, 30], value=10)
    if st.button(t("▶️ Démarrer", "▶️ Start"), type="primary"):
        st.session_state["calc"] = {"kind": kind, "items": calcul.series(kind, n, seed=random.random(), lang=lang()),
                                    "i": 0, "good": 0, "start": time.time(), "log": [], "saved": False}
        st.rerun()
else:
    items, i = session["items"], session["i"]
    if i < len(items):
        enonce, reponse, tol = items[i]
        st.progress(i / len(items), text=t(f"Calcul {i + 1} / {len(items)} · bonnes réponses : {session['good']}",
                                           f"Calculation {i + 1} / {len(items)} · correct: {session['good']}"))
        with st.form(f"calc_{i}", clear_on_submit=True):
            st.markdown(f"## {enonce} = ?")
            ans = st.text_input(t("Réponse", "Answer"), key=f"calc_ans_{i}")
            if st.form_submit_button(t("Valider (Entrée)", "Submit (Enter)"), type="primary"):
                ok = qe.is_correct({"type": "nombre", "reponse": reponse, "tolerance": tol}, ans)
                session["good"] += ok
                session["log"].append({"calcul": enonce, "reponse": ans, "bonne": round(reponse, 4), "ok": ok})
                session["i"] += 1
                st.rerun()
        if st.button(t("⏹️ Abandonner", "⏹️ Give up")):
            del st.session_state["calc"]
            st.rerun()
    else:
        if not session["saved"]:
            session["elapsed"] = time.time() - session["start"]
            prog.record_calcul(data, session["kind"], session["good"], len(items), session["elapsed"])
            prog.save(data)
            session["saved"] = True
        c1, c2, c3 = st.columns(3)
        c1.metric("Score", f"{session['good']} / {len(items)}")
        c2.metric(t("Temps total", "Total time"), f"{session['elapsed']:.0f} s")
        c3.metric(t("Temps moyen", "Average time"), t(f"{session['elapsed'] / len(items):.1f} s / calcul",
                                                      f"{session['elapsed'] / len(items):.1f} s / calculation"))
        log = pd.DataFrame([{t("Calcul", "Calculation"): r["calcul"], t("Ta réponse", "Your answer"): r["reponse"],
                             t("Bonne réponse", "Correct answer"): r["bonne"], "": "✅" if r["ok"] else "❌"}
                            for r in session["log"]])
        st.dataframe(log, hide_index=True, width="stretch")
        if st.button(t("🔁 Nouvelle série", "🔁 New set"), type="primary"):
            del st.session_state["calc"]
            st.rerun()

if data["calcul"]:
    st.subheader(t("Mes séries", "My sets"))
    hist = pd.DataFrame(data["calcul"])
    col_s = t("s / calcul", "s / calculation")
    hist["Type"] = hist["type"].map(TYPES)
    hist["Score"] = hist["score"].astype(str) + " / " + hist["total"].astype(str)
    hist[col_s] = (hist["secondes"] / hist["total"]).round(1)
    hist["Date"] = hist["date"].str.replace("T", " ")
    st.dataframe(hist[["Date", "Type", "Score", col_s]].iloc[::-1], hide_index=True, width="stretch")
