import random

import pandas as pd
import streamlit as st

import progression as prog
from contenu import part
from i18n import t

c = part("culture")

st.title(t("🌍 Culture générale", "🌍 General knowledge"))
st.caption(t(f"Données vérifiées le **{c.DATE_MAJ}**. Capitalisations et dirigeants changent : revérifie avant un entretien.",
             f"Data checked on **{c.DATE_MAJ}**. Market caps and leaders change: double-check before an interview."))

tabs = st.tabs([t("🏢 Capitalisations", "🏢 Market caps"), t("🏦 Banques centrales", "🏦 Central banks"),
                t("📈 Indices", "📈 Indices"), t("🏛️ Institutions et devises", "🏛️ Institutions and currencies"), "✅ Quiz"])
COMPANY, CAP, RANK = t("Entreprise", "Company"), t("Capitalisation (Md$)", "Market cap ($bn)"), t("Rang", "Rank")


def first_or(options, wanted):
    return wanted if wanted in options else options[0]


with tabs[0]:
    st.subheader(t("Les 15 plus grandes capitalisations mondiales", "The 15 largest market caps in the world"))
    st.dataframe(pd.DataFrame(c.MONDE, columns=[RANK, COMPANY, t("Pays", "Country"), CAP, t("Secteur", "Sector")]),
                 hide_index=True, width="stretch")
    st.subheader(t("Par continent et par pays (top 5)", "By continent and country (top 5)"))
    zones = list(c.PAR_ZONE)
    zone = st.pills(t("Continent", "Continent"), zones, default=first_or(zones, "Europe"))
    for pays, top in c.PAR_ZONE.get(zone or first_or(zones, "Europe"), []):
        st.markdown(f"**{pays}**")
        st.dataframe(pd.DataFrame([(i + 1, n, v) for i, (n, v) in enumerate(top)], columns=[RANK, COMPANY, CAP]),
                     hide_index=True, width="stretch")

with tabs[1]:
    conts = sorted({b[0] for b in c.BANQUES_CENTRALES})
    cont = st.pills(t("Continent ", "Continent "), conts, default=first_or(conts, "Europe"))
    for b in c.BANQUES_CENTRALES:
        if b[0] == cont:
            with st.container(border=True):
                st.markdown(t(f"**{b[2]}** — {b[1]}  \n👤 {b[4]} : **{b[3]}** (depuis {b[5]})  \n🎯 Cible d'inflation : {b[6]}",
                              f"**{b[2]}** — {b[1]}  \n👤 {b[4]}: **{b[3]}** (since {b[5]})  \n🎯 Inflation target: {b[6]}"))
                if b[7]:
                    st.caption(b[7])

with tabs[2]:
    st.dataframe(pd.DataFrame(c.INDICES, columns=[t("Pays", "Country"), t("Indice", "Index"), "Composition"]),
                 hide_index=True, width="stretch")

with tabs[3]:
    st.subheader(t("Institutions internationales", "International institutions"))
    st.dataframe(pd.DataFrame(c.INSTITUTIONS, columns=["Institution", t("Siège", "Headquarters"),
                                                       t("Dirigeant", "Head"), t("Rôle", "Role")]),
                 hide_index=True, width="stretch")
    st.subheader(t("Devises et codes ISO", "Currencies and ISO codes"))
    st.dataframe(pd.DataFrame(c.DEVISES, columns=[t("Pays", "Country"), t("Devise", "Currency"), "Code"]),
                 hide_index=True, width="stretch")
    st.subheader("Sources")
    for label, url in c.SOURCES:
        st.markdown(f"- [{label}]({url})")


def make_questions(rng, n=10):
    qs = []
    banks = c.BANQUES_CENTRALES
    for b in rng.sample(banks, 4):
        wrong = rng.sample([x[3] for x in banks if x[3] != b[3]], 3)
        qs.append((t(f"Qui dirige la **{b[2]}** ({b[1]}) ?", f"Who heads the **{b[2]}** ({b[1]})?"), b[3], wrong))
    countries = [(p, top) for zone in c.PAR_ZONE.values() for p, top in zone if p != c.UE]
    for p, top in rng.sample(countries, 3):
        others = rng.sample([tp[0][0] for q, tp in countries if q != p], 3)
        qs.append((t(f"Quelle est la plus grande capitalisation boursière de **{p}** ?",
                     f"What is the largest listed company by market cap in **{p}**?"), top[0][0], others))
    for code_q in rng.sample(c.DEVISES, 2):
        wrong = rng.sample([d[2] for d in c.DEVISES if d != code_q], 3)
        qs.append((t(f"Quel est le code ISO de la devise **{code_q[1]}** ?",
                     f"What is the ISO code of the **{code_q[1]}**?"), code_q[2], wrong))
    first = c.MONDE[0][1]
    qs.append((t("Quelle est la première capitalisation boursière mondiale ?",
                 "What is the largest company in the world by market cap?"), first,
               rng.sample([m[1] for m in c.MONDE[1:8]], 3)))
    rng.shuffle(qs)
    return [(q, good, rng.sample([good] + wrong, 4)) for q, good, wrong in qs[:n]]


with tabs[4]:
    new = st.button(t("🎲 Nouveau quiz de culture générale", "🎲 New general knowledge quiz"), type="primary")
    quiz = st.session_state.get("culture_quiz")
    # Nouveau quiz si demandé, ou si la langue a changé (les questions sont rédigées dans une langue)
    if new or quiz is None or quiz.get("lang") != c.LANG:
        quiz = {"qs": make_questions(random.Random()), "done": None, "nonce": random.randint(0, 10 ** 9), "lang": c.LANG}
        st.session_state["culture_quiz"] = quiz
    with st.form(f"culture_{quiz['nonce']}"):
        answers = [st.radio(q, options, index=None, key=f"cq_{quiz['nonce']}_{i}")
                   for i, (q, good, options) in enumerate(quiz["qs"])]
        if st.form_submit_button(t("📝 Valider", "📝 Submit")) and quiz["done"] is None:
            details = {f"culture-{i}": a == q[1] for i, (q, a) in enumerate(zip(quiz["qs"], answers))}
            data = prog.load()
            prog.record_quiz(data, "culture", sum(details.values()), len(details), details)
            prog.save(data)
            quiz["done"] = (sum(details.values()), answers)
    if quiz["done"]:
        score, answers = quiz["done"]
        st.subheader(f"Score : {score} / {len(quiz['qs'])}")
        for (q, good, _), a in zip(quiz["qs"], answers):
            st.markdown(f"{'✅' if a == good else '❌'} {q} → **{good}**")
