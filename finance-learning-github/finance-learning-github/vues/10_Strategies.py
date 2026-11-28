import random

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


st.title(t("♟️ Stratégies de trading", "♟️ Trading strategies"))
st.caption(t("30 stratégies d'options classées par vue de marché, avec fiche, exemple chiffré et simulateur.",
             "30 option strategies grouped by market view, each with a sheet, a worked example and a simulator."))
with st.expander(t("ℹ️ Comment lire les fiches (et tableau des primes des exemples)",
                   "ℹ️ How to read the sheets (and premium table for the examples)")):
    st.markdown(c.INTRO)

data = prog.load()
maitrisees = set(data["chapitres_lus"].get("strategies", []))
st.progress(len(maitrisees) / len(IDS), text=t(f"Stratégies maîtrisées : {len(maitrisees)} / {len(IDS)}",
                                               f"Strategies mastered: {len(maitrisees)} / {len(IDS)}"))

tab_fiche, tab_recap, tab_quiz = st.tabs([t("📋 Fiches", "📋 Sheets"), t("📊 Tableau récapitulatif", "📊 Summary table"),
                                          "✅ Quiz"])

# ======================================================================== Fiches + simulateur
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

    # ---------------- Simulateur
    with st.container(border=True):
        st.markdown(t("#### 🧪 Simulateur : P&L de la stratégie", "#### 🧪 Simulator: strategy P&L"))
        spec = eng.STRATS[sid]
        calendar = any(leg[3] == "T2" for leg in spec["jambes"])
        c1, c2, c3 = st.columns(3)
        sigma = c1.slider(t("Volatilité implicite (%)", "Implied volatility (%)"), 5, 80, 30, 1, key="strat_vol") / 100
        months = c1.slider(t("Échéance (mois)", "Expiry (months)"), 1, 12, 3, 1, key="strat_T") / 12
        t2 = 2 * months
        if calendar:
            c1.caption(t(f"Options longues : échéance {round(t2 * 12)} mois.", f"Long-dated options: {round(t2 * 12)}-month expiry."))
        keys = sorted(spec["strikes"])
        strikes = {}
        for i, k in enumerate(keys):
            col = c2 if i % 2 == 0 else c3
            strikes[k] = col.number_input(f"{k}", 50, 200, spec["strikes"][k], 5, key=f"strat_{sid}_{k}")
        if any(strikes[keys[i]] >= strikes[keys[i + 1]] for i in range(len(keys) - 1)):
            st.error(t("Les strikes doivent être croissants : " + " < ".join(keys) + ".",
                       "Strikes must be increasing: " + " < ".join(keys) + "."))
        else:
            spot = 100.0
            legs = eng.legs_with_prices(sid, strikes, spot, sigma, months, t2)
            rows = []
            for leg in legs:
                sens = t("Achat", "Buy") if leg["qte"] > 0 else t("Vente", "Sell")
                ech = "—" if leg["type"] == "stock" else (t("courte", "short") if leg["echeance"] == "T1" else t("longue", "long"))
                rows.append({t("Sens", "Side"): sens, t("Quantité", "Quantity"): abs(leg["qte"]),
                             "Instrument": LABELS[leg["type"]], "Strike": leg["K"] if leg["K"] else "—",
                             t("Échéance", "Expiry"): ech, t("Prix unitaire", "Unit price"): round(leg["prime"], 2)})
            st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
            net = eng.net_premium(legs)
            st.markdown(t(f"**Prime nette des options** : {'payée' if net > 0 else 'encaissée'} {num(abs(net))} "
                          "(prix Black-Scholes, spot 100, taux nuls).",
                          f"**Net option premium**: {'paid' if net > 0 else 'received'} {num(abs(net))} "
                          "(Black-Scholes prices, spot 100, zero rates)."))
            g, l, be, _, _ = eng.profile(legs, spot, sigma, months, t2)
            xs = [50 + i * 0.5 for i in range(201)]
            label_exp = t("P&L à l'échéance", "P&L at expiry") if not calendar else t("P&L à l'échéance courte", "P&L at short expiry")
            label_now = t("P&L aujourd'hui", "P&L today")
            chart = pd.DataFrame({
                "Spot": xs,
                label_exp: [eng.pnl(legs, x, spot, sigma, months, t2) for x in xs],
                label_now: [eng.pnl(legs, x, spot, sigma, months, t2, horizon=0.0) for x in xs],
            }).set_index("Spot")
            st.line_chart(chart, x_label=t("Spot du sous-jacent", "Underlying spot"), y_label="P&L")
            m1, m2, m3 = st.columns(3)
            m1.metric(t("Gain maximal", "Maximum gain"), t("illimité", "unlimited") if g is None else num(g))
            m2.metric(t("Perte maximale", "Maximum loss"), t("illimitée", "unlimited") if l is None else num(l))
            m3.metric(t("Point(s) mort(s)", "Breakeven(s)"), " · ".join(num(x, 1) for x in be) or t("aucun", "none"))
            st.caption(t("Modifie la volatilité, l'échéance et les strikes pour voir le profil se déformer. "
                         "La courbe « aujourd'hui » montre la valeur avant l'échéance (la valeur temps adoucit le profil).",
                         "Change the volatility, expiry and strikes to see the profile change. "
                         "The \"today\" curve shows the value before expiry (time value smooths the profile)."))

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
