import random

import altair as alt
import pandas as pd
import streamlit as st

import progression as prog
import strategies as eng
from contenu import part
from i18n import lang, t

c = part("strategies")
F = c.FICHES
IDS = list(eng.STRATS)  # ordre : haussières, baissières, neutres
LABELS = {"call": "call", "put": "put", "stock": t("action", "stock")}


def num(x, d=2):
    s = f"{x:.{d}f}"
    return s.replace(".", ",") if lang() == "fr" else s


def calendar_of(sid):
    return any(leg[3] == "T2" for leg in eng.STRATS[sid]["jambes"])


@st.cache_data(show_spinner=False)
def chart_data(sid):
    return eng.chart_data(sid)


BLEU, ROUGE = "#4472C4", "#C0504D"


def line_chart(xs, series, title, y_title, single=False):
    """Graphique fixe (sans zoom ni déplacement) : une ou deux courbes et l'axe zéro."""
    rows = [{"Spot": x, "Série": name, "Valeur": v} for name, vals in series.items() for x, v in zip(xs, vals)]
    df = pd.DataFrame(rows)
    names = list(series)
    colors = [BLEU] if single else [BLEU, ROUGE]
    lines = alt.Chart(df).mark_line(strokeWidth=2.5).encode(
        x=alt.X("Spot:Q", title=t("Cours du sous-jacent à l'échéance", "Underlying price"), scale=alt.Scale(domain=[min(xs), max(xs)])),
        y=alt.Y("Valeur:Q", title=y_title),
        color=alt.Color("Série:N", scale=alt.Scale(domain=names, range=colors),
                        legend=None if single else alt.Legend(orient="bottom", title=None, labelLimit=0)),
    )
    zero = alt.Chart(pd.DataFrame({"y": [0]})).mark_rule(color="#888", strokeWidth=1).encode(y="y:Q")
    return (zero + lines).properties(title=title, height=230 if single else 340)


st.title(t("♟️ Stratégies de trading", "♟️ Trading strategies"))
st.caption(t("30 stratégies d'options classées par vue de marché, avec fiche, exemple chiffré, graphique de payoff et grecques.",
             "30 option strategies grouped by market view, each with a sheet, a worked example, a payoff chart and the Greeks."))
with st.expander(t("ℹ️ Comment lire les fiches (et tableau des primes des exemples)",
                   "ℹ️ How to read the sheets (and premium table for the examples)")):
    st.markdown(c.INTRO)

data = prog.load()
maitrisees = set(data["chapitres_lus"].get("strategies", []))
st.progress(len(maitrisees) / len(IDS), text=t(f"Stratégies maîtrisées : {len(maitrisees)} / {len(IDS)}",
                                               f"Strategies mastered: {len(maitrisees)} / {len(IDS)}"))

tab_fiche, tab_recap, tab_quiz = st.tabs([t("📋 Fiches", "📋 Sheets"), t("📊 Tableau récapitulatif", "📊 Summary table"),
                                          "✅ Quiz"])

# ======================================================================== Fiches + graphiques fixes
with tab_fiche:
    cat = st.pills(t("Vue de marché", "Market view"), eng.CATEGORIES, format_func=c.CATEGORIES.get,
                   default=st.session_state.get("strat_cat", eng.HAUSSE), key="strat_cat_pills")
    cat = cat or st.session_state.get("strat_cat", eng.HAUSSE)
    st.session_state["strat_cat"] = cat
    ids = [i for i in IDS if eng.STRATS[i]["categorie"] == cat]
    sid = st.selectbox(t("Stratégie", "Strategy"), ids,
                       format_func=lambda i: ("✅ " if i in maitrisees else "⬜ ") + F[i]["nom"], key=f"strat_sel_{cat}")
    f = F[sid]

    st.header(f["nom"])
    st.markdown(t(f"**Vue de marché** : {f['vue']}  \n**Quand l'utiliser** : {f['quand']}",
                  f"**Market view**: {f['vue']}  \n**When to use it**: {f['quand']}"))
    with st.container(border=True):
        st.markdown(t("**Construction** : ", "**Construction**: ") + f["construction"])
        a, b, d = st.columns(3)
        a.markdown(t("**Gain maximal**", "**Maximum gain**") + "  \n" + f["gain_max"])
        b.markdown(t("**Perte maximale**", "**Maximum loss**") + "  \n" + f["perte_max"])
        d.markdown(t("**Point(s) mort(s)**", "**Breakeven(s)**") + "  \n" + f["point_mort"])
        st.markdown(t("**Grecques** : ", "**Greeks**: ") + f["grecques"])
    st.info(t("**Exemple** : ", "**Example**: ") + f["exemple"])
    st.success(t("**À retenir** : ", "**Key point**: ") + f["a_retenir"])

    # ---------------- Tableau des jambes et graphiques fixes
    d = chart_data(sid)
    rows = []
    for leg in d["legs"]:
        rows.append({t("Achat / vente", "Buy / sell"): (t("Achat", "Buy") if leg["qte"] > 0 else t("Vente", "Sell")) + f" {abs(leg['qte'])}",
                     "Strike": num(leg["K"], 0) if leg["K"] else "—",
                     "Type": LABELS[leg["type"]] + ("" if leg["type"] == "stock" or not calendar_of(sid) else
                                                    (t(" (3 mois)", " (3 months)") if leg["echeance"] == "T1" else t(" (6 mois)", " (6 months)"))),
                     t("Prix", "Price"): num(leg["prime"])})
    net = eng.net_premium(d["legs"])
    rows.append({t("Achat / vente", "Buy / sell"): t("**Débit net**", "**Net debit**") if net > 0 else t("**Crédit net**", "**Net credit**"),
                 "Strike": "", "Type": "", t("Prix", "Price"): num(abs(net))})
    st.table(pd.DataFrame(rows).set_index(t("Achat / vente", "Buy / sell")))
    st.caption(t("Prix Black-Scholes : spot 100, volatilité 30 %, échéance 3 mois, taux nuls. Hors sous-jacent pour le débit / crédit.",
                 "Black-Scholes prices: spot 100, 30% volatility, 3-month expiry, zero rates. Debit / credit excludes the stock."))

    st.altair_chart(line_chart(d["x"], {t("Payoff à l'échéance", "Payoff at expiry"): d["payoff"],
                                        t("P&L théorique (30 jours avant l'échéance)", "Theoretical P&L (30 days to expiry)"): d["pnl30"]},
                               f"{f['nom']}", "P&L"), width="stretch")
    st.markdown(t("##### Les grecques de la position", "##### The position's Greeks"))
    for g, titre in [("delta", "Delta"), ("gamma", "Gamma"), ("vega", "Vega"), ("theta", "Theta")]:
        left, right = st.columns(2)
        left.altair_chart(line_chart(d["x"], {titre: d["g30"][g]}, f"{titre} — " + t("30 jours avant l'échéance", "30 days to expiry"),
                                     titre, single=True), width="stretch")
        right.altair_chart(line_chart(d["x"], {titre: d["g3"][g]}, f"{titre} — " + t("3 jours avant l'échéance", "3 days to expiry"),
                                      titre, single=True), width="stretch")
    st.caption(t("Vega pour +1 point de volatilité, theta par jour. Pour les calendars, « l'échéance » est celle des options courtes.",
                 "Vega per +1 vol point, theta per day. For calendars, \"expiry\" means the short-dated options' expiry."))

    deja = sid in maitrisees
    if st.button(t("↩️ Ne plus marquer comme maîtrisée", "↩️ Unmark as mastered") if deja
                 else t("✅ Je maîtrise cette stratégie", "✅ I have mastered this strategy"),
                 type="secondary" if deja else "primary"):
        prog.mark_chapter(data, "strategies", sid, read=not deja)
        prog.save(data)
        st.rerun()

# ======================================================================== Tableau récapitulatif
with tab_recap:
    rows = []
    for sid in IDS:
        spec = eng.STRATS[sid]
        legs = eng.legs_with_prices(sid, spec["strikes"], 100.0, 0.30, 0.25, 0.5)
        g, l, _, _, _ = eng.profile(legs, 100.0, 0.30, 0.25, 0.5)
        rows.append({t("Stratégie", "Strategy"): F[sid]["nom"], t("Catégorie", "Category"): c.CATEGORIES[spec["categorie"]],
                     t("Vue", "View"): F[sid]["vue"],
                     t("Gain max", "Max gain"): t("illimité", "unlimited") if g is None else t("limité", "limited"),
                     t("Perte max", "Max loss"): t("illimitée", "unlimited") if l is None else t("limitée", "limited"),
                     t("Grecques", "Greeks"): F[sid]["grecques"]})
    st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch", height=1100)


# ======================================================================== Quiz
def make_quiz(rng, n=10):
    qs = []
    cats = c.CATEGORIES
    for sid in rng.sample(IDS, n):
        f = F[sid]
        kind = rng.choice(["construction", "vue", "perte"])
        if kind == "construction":
            same = [i for i in IDS if i != sid and eng.STRATS[i]["categorie"] == eng.STRATS[sid]["categorie"]]
            wrong = [F[i]["nom"] for i in rng.sample(same, 3)]
            qs.append((t(f"Quelle stratégie correspond à : {f['construction']}", f"Which strategy is this: {f['construction']}"),
                       f["nom"], wrong))
        elif kind == "vue":
            good = cats[eng.STRATS[sid]["categorie"]]
            qs.append((t(f"Dans quelle catégorie range-t-on le **{f['nom']}** ?", f"Which category does the **{f['nom']}** belong to?"),
                       good, [v for v in cats.values() if v != good]))
        else:
            spec = eng.STRATS[sid]
            legs = eng.legs_with_prices(sid, spec["strikes"], 100.0, 0.30, 0.25, 0.5)
            _, l, _, _, _ = eng.profile(legs, 100.0, 0.30, 0.25, 0.5)
            lim, illim = t("Limitée", "Limited"), t("Illimitée", "Unlimited")
            good = illim if l is None else lim
            qs.append((t(f"La perte maximale du **{f['nom']}** est-elle limitée ou illimitée ?",
                         f"Is the maximum loss of the **{f['nom']}** limited or unlimited?"),
                       good, [illim if good == lim else lim]))
    return [(q, good, rng.sample([good] + wrong, len(wrong) + 1)) for q, good, wrong in qs]


with tab_quiz:
    new = st.button(t("🎲 Nouveau quiz", "🎲 New quiz"), type="primary", key="strat_new_quiz")
    quiz = st.session_state.get("strat_quiz")
    if new or quiz is None or quiz.get("lang") != c.LANG:
        quiz = {"qs": make_quiz(random.Random()), "done": None, "nonce": random.randint(0, 10 ** 9), "lang": c.LANG}
        st.session_state["strat_quiz"] = quiz
    with st.form(f"strat_quiz_{quiz['nonce']}"):
        answers = [st.radio(f"**{i + 1}.** {q}", options, index=None, key=f"sq_{quiz['nonce']}_{i}")
                   for i, (q, good, options) in enumerate(quiz["qs"])]
        if st.form_submit_button(t("📝 Valider", "📝 Submit")) and quiz["done"] is None:
            details = {f"strat-{i}": a == q[1] for i, (q, a) in enumerate(zip(quiz["qs"], answers))}
            data = prog.load()
            prog.record_quiz(data, "strategies", sum(details.values()), len(details), details)
            prog.save(data)
            quiz["done"] = (sum(details.values()), answers)
    if quiz["done"]:
        score, answers = quiz["done"]
        st.subheader(f"Score : {score} / {len(quiz['qs'])}")
        for (q, good, _), a in zip(quiz["qs"], answers):
            st.markdown(f"{'✅' if a == good else '❌'} {q} → **{good}**")
