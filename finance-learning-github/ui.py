"""Outils d'interface partagés par toutes les pages."""
import math

import pandas as pd
import streamlit as st

import formules
from contenu import get_module, modules
from i18n import lang, t
from navigation_pages import nom_court


def module_picker(label="Module"):
    """Un bouton par module, en haut de la page ; le choix est conservé d'une page à l'autre."""
    ids = [m["id"] for m in modules()]
    current = st.session_state.get("module_id", "options")
    choice = st.pills(t(f"**{label}** — clique pour changer", f"**{label}** — click to switch"), ids, default=current,
                      format_func=nom_court)
    if choice is None:  # clic sur le module déjà choisi : on le garde
        choice = current
    if choice != current:
        st.session_state["module_id"] = choice
        st.rerun()
    st.session_state["module_id"] = choice
    return get_module(choice)


def widget_black_scholes():
    st.markdown(t("#### 🧪 À toi de jouer : calculateur Black-Scholes", "#### 🧪 Your turn: Black-Scholes calculator"))
    c1, c2, c3 = st.columns(3)
    S = c1.number_input("Spot S", value=100.0, min_value=1.0, step=1.0)
    K = c1.number_input("Strike K", value=100.0, min_value=1.0, step=1.0)
    T = c2.slider(t("Maturité T (années)", "Maturity T (years)"), 0.02, 3.0, 1.0, 0.01)
    r = c2.slider(t("Taux r (%)", "Rate r (%)"), -1.0, 8.0, 0.0, 0.25) / 100
    sigma = c3.slider(t("Volatilité σ (%)", "Volatility σ (%)"), 5.0, 80.0, 20.0, 1.0) / 100
    q = c3.slider(t("Dividende q (%)", "Dividend yield q (%)"), 0.0, 6.0, 0.0, 0.25) / 100

    call = formules.black_scholes(S, K, T, r, sigma, q, "call")
    put = formules.black_scholes(S, K, T, r, sigma, q, "put")
    m1, m2, m3 = st.columns(3)
    m1.metric(t("Prix du call", "Call price"), f"{call:.3f}")
    m2.metric(t("Prix du put", "Put price"), f"{put:.3f}")
    m3.metric(t("Approx. ATM 0,4·S·σ·√T", "ATM approx. 0.4·S·σ·√T"), f"{0.4 * S * sigma * T ** 0.5:.3f}")
    st.caption(t("Vérification de la parité : ", "Put-call parity check: ") + f"C − P = {call - put:.3f} " + t("et", "and") +
               f" S·e^(−qT) − K·e^(−rT) = {S * math.exp(-q * T) - K * math.exp(-r * T):.3f}")

    g_call = formules.greeks(S, K, T, r, sigma, q, "call")
    g_put = formules.greeks(S, K, T, r, sigma, q, "put")
    table = pd.DataFrame({"Call": g_call, "Put": g_put}).rename(index={
        "delta": "Delta", "gamma": "Gamma", "vega": t("Vega (pour +1 pt de vol)", "Vega (per +1 vol point)"),
        "theta": t("Theta (par jour)", "Theta (per day)"), "rho": t("Rho (pour +1 % de taux)", "Rho (per +1% rate)")})
    st.dataframe(table.style.format("{:.4f}"), width="stretch")

    spots = [K * (0.5 + i / 100) for i in range(101)]
    curve = pd.DataFrame({
        "Spot": spots,
        t("Call (prix)", "Call (price)"): [formules.black_scholes(s, K, T, r, sigma, q, "call") for s in spots],
        t("Call (payoff à maturité)", "Call (payoff at maturity)"): [max(s - K, 0) for s in spots],
    }).set_index("Spot")
    st.line_chart(curve)
    st.caption(t("L'écart entre les deux courbes est la valeur temps : maximale près du strike.", "The gap between the two curves is the time value: largest near the strike."))


def widget_binomial():
    st.markdown(t("#### 🧪 À toi de jouer : arbre binomial à une période", "#### 🧪 Your turn: one-period binomial tree"))
    c1, c2, c3 = st.columns(3)
    S = c1.number_input("S₀", value=100.0, min_value=1.0, key="bin_S")
    K = c1.number_input("Strike K", value=100.0, min_value=0.0, key="bin_K")
    u = c2.number_input(t("u (hausse)", "u (up)"), value=1.2, min_value=1.0001, step=0.05, key="bin_u")
    d = c2.number_input(t("d (baisse)", "d (down)"), value=0.8, min_value=0.01, max_value=0.9999, step=0.05, key="bin_d")
    r = c3.number_input(t("r (% par période)", "r (% per period)"), value=0.0, step=0.5, key="bin_r") / 100
    kind = c3.radio("Type", ["call", "put"], horizontal=True, key="bin_kind")
    growth = math.exp(r)
    if not d < growth < u:
        st.error(t("Il faut d < e^r < u, sinon il existe un arbitrage (l'action domine ou est dominée par le placement sans risque).", "You need d < e^r < u, otherwise there is an arbitrage (the stock dominates or is dominated by the risk-free investment)."))
        return
    price, p, delta = formules.binomial_one_step(S, u, d, r, 1.0, K, kind)
    m1, m2, m3 = st.columns(3)
    m1.metric(t("Probabilité risque-neutre p", "Risk-neutral probability p"), f"{p:.4f}")
    m2.metric(t("Prix de l'option", "Option price"), f"{price:.4f}")
    m3.metric(t("Delta de réplication", "Replicating delta"), f"{delta:.4f}")


def widget_var():
    st.markdown(t("#### 🧪 À toi de jouer : VaR et Expected Shortfall gaussiennes", "#### 🧪 Your turn: Gaussian VaR and Expected Shortfall"))
    c1, c2, c3 = st.columns(3)
    value = c1.number_input(t("Valeur de la position (€)", "Position value (€)"), value=1_000_000.0, min_value=0.0, step=100_000.0)
    sigma = c2.slider(t("Volatilité journalière (%)", "Daily volatility (%)"), 0.2, 5.0, 1.5, 0.1) / 100
    conf = c3.select_slider(t("Niveau de confiance", "Confidence level"), [0.90, 0.95, 0.975, 0.99, 0.995],
                            value=0.99, format_func=lambda x: f"{x:.1%}")
    days = c1.slider(t("Horizon (jours)", "Horizon (days)"), 1, 20, 1)
    var = formules.var_normal(value, sigma, conf, days)
    es = formules.es_normal(value, sigma, conf, days)
    m1, m2, m3 = st.columns(3)
    m1.metric("z", f"{formules.z_score(conf):.3f}")
    m2.metric("VaR", money(var))
    m3.metric("Expected Shortfall", money(es))
    st.caption(t(f"Volatilité annualisée équivalente : {sigma * math.sqrt(252):.1%}. "
                 "L'ES est toujours au-dessus de la VaR : c'est la perte moyenne quand on dépasse la VaR.",
                 f"Equivalent annualised volatility: {sigma * math.sqrt(252):.1%}. "
                 "ES is always above VaR: it is the average loss when the VaR is exceeded."))


def widget_capital_garanti():
    st.markdown(t("#### 🧪 À toi de jouer : fabriquer un capital garanti", "#### 🧪 Your turn: build a capital-guaranteed note"))
    c1, c2, c3 = st.columns(3)
    years = c1.slider(t("Maturité (années)", "Maturity (years)"), 1, 10, 5)
    rate = c2.slider(t("Taux zéro-coupon (% par an)", "Zero-coupon rate (% per year)"), 0.0, 6.0, 3.0, 0.25) / 100
    sigma = c3.slider(t("Volatilité de l'indice (%)", "Index volatility (%)"), 5.0, 40.0, 18.0, 1.0) / 100
    margin = c1.slider(t("Marge émetteur (%)", "Issuer margin (%)"), 0.0, 4.0, 1.0, 0.25)
    q = c2.slider(t("Dividendes de l'indice (%)", "Index dividend yield (%)"), 0.0, 5.0, 0.0, 0.25) / 100
    zc, budget, call, part = formules.capital_garanti(years, rate, sigma, margin, q)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric(t("Zéro-coupon", "Zero-coupon"), f"{zc:.2f} %")
    m2.metric(t("Budget options", "Option budget"), f"{budget:.2f} %")
    m3.metric("Call ATM", f"{call:.2f} %")
    m4.metric("Participation", f"{part:.0%}" if budget > 0 else t("impossible", "not feasible"))
    if budget <= 0:
        st.error(t("Le zéro-coupon et la marge consomment tout le capital : produit infaisable.", "The zero-coupon and the margin use up all the capital: the product cannot be built."))
    st.caption(t("Teste les sensibilités : monte les taux (participation ↑), monte la vol (participation ↓).", "Test the sensitivities: raise rates (participation ↑), raise vol (participation ↓)."))


AUTOCALL_SCENARIOS = {
    "hausse": [105, 110, 115, 120, 125, 130, 135, 140],
    "tardif": [90, 85, 95, 102, 105, 108, 110, 112],
    "chahute": [90, 75, 65, 98, 101, 100, 100, 100],
    "stagnation": [80, 82, 78, 80, 81, 79, 80, 80],
    "krach": [90, 75, 60, 55, 50, 52, 48, 50],
}


def scenario_names():
    return {"hausse": t("Hausse rapide", "Quick rally"), "tardif": t("Rappel tardif", "Late autocall"),
            "chahute": t("Chahuté", "Choppy"), "stagnation": t("Stagnation à 80 %", "Flat at 80%"),
            "krach": t("Baisse puis krach", "Decline then crash")}


def autocall_types():
    return {"athena": "Athena", "phoenix": "Phoenix", "phoenix_memoire": t("Phoenix mémoire", "Phoenix memory")}


def widget_autocall():
    st.markdown(t("#### 🧪 Simulateur d'autocall : choisis un produit et un scénario", "#### 🧪 Autocall simulator: pick a product and a scenario"))
    c1, c2, c3 = st.columns(3)
    types = autocall_types()
    kind = c1.radio(t("Produit", "Product"), list(types), format_func=types.get, key="ac_kind")
    coupon = c1.slider(t("Coupon annuel (%)", "Annual coupon (%)"), 2.0, 12.0, 8.0 if kind == "athena" else 6.0, 0.5, key=f"ac_cp_{kind}") / 100
    autocall = c2.slider(t("Seuil de rappel (%)", "Autocall trigger (%)"), 80, 110, 100, 5, key="ac_rappel") / 100
    step = c2.slider(t("Step-down par an (points)", "Step-down per year (points)"), 0, 5, 0, 1, key="ac_step") / 100
    barrier_c = c3.slider(t("Barrière de coupon (%)", "Coupon barrier (%)"), 50, 100, 70, 5, key="ac_bc",
                          disabled=kind == "athena") / 100
    protection = c3.slider(t("Barrière de protection (%)", "Protection barrier (%)"), 40, 80, 60, 5, key="ac_prot") / 100

    scen = st.selectbox(t("Scénario de marché (niveau de l'indice à chaque date annuelle, en % du niveau initial)", "Market scenario (index level on each annual date, in % of the initial level)"),
                        list(AUTOCALL_SCENARIOS), format_func=scenario_names().get, key="ac_scen")
    cols = st.columns(8)
    levels = [cols[i].number_input(t(f"An {i + 1}", f"Year {i + 1}"), 0, 300, AUTOCALL_SCENARIOS[scen][i], 5,
                                   key=f"ac_{scen}_{i}") / 100 for i in range(8)]

    flows = formules.autocall_flows(levels, kind, coupon, autocall, barrier_c, protection, step, lang=lang())
    total = sum(f["flux"] for f in flows)
    years = len(flows)
    m1, m2, m3 = st.columns(3)
    m1.metric(t("Total reçu pour 100 investis", "Total received per 100 invested"), f"{total:.1f}")
    m2.metric(t("Durée de vie", "Lifetime"), t(f"{years} an{'s' if years > 1 else ''}", f"{years} year{'s' if years > 1 else ''}"))
    m3.metric(t("Gain ou perte", "Gain or loss"), f"{total - 100:+.1f}")
    table = pd.DataFrame([{t("Année", "Year"): f["periode"], t("Indice", "Index"): f"{100 * f['niveau']:.0f} %",
                           t("Seuil de rappel", "Autocall trigger"): f"{100 * f['seuil']:.0f} %",
                           t("Flux reçu", "Cash flow"): round(f["flux"], 2),
                           t("Ce qui se passe", "What happens"): f["evenement"]} for f in flows])
    st.dataframe(table, hide_index=True, width="stretch")
    chart = pd.DataFrame({t("Indice", "Index"): [100 * x for x in levels],
                          t("Seuil de rappel", "Autocall trigger"): [100 * (autocall - step * i) for i in range(8)],
                          t("Barrière de protection", "Protection barrier"): [100 * protection] * 8},
                         index=range(1, 9))
    if kind != "athena":
        chart[t("Barrière de coupon", "Coupon barrier")] = 100 * barrier_c
    st.line_chart(chart, x_label=t("Année", "Year"), y_label=t("% du niveau initial", "% of initial level"))
    st.caption(t("Modifie les niveaux année par année pour inventer tes propres scénarios. ", "Change the levels year by year to create your own scenarios. ") +
               t("Après un rappel, les années suivantes ne comptent plus.", "After an autocall, the following years no longer count."))


def widget_barrieres():
    st.markdown(t("#### 🧪 Remboursement à maturité selon la performance finale", "#### 🧪 Redemption at maturity depending on final performance"))
    c1, c2 = st.columns(2)
    product = c1.radio(t("Produit", "Product"), ["twin_win", "bonus", "shark"], horizontal=True, key="bar_prod",
                       format_func={"twin_win": "Twin Win", "bonus": "Bonus", "shark": "Shark"}.get)
    if product == "shark":
        barrier = c2.slider(t("Barrière haute (%)", "Upper barrier (%)"), 110, 180, 130, 5, key="bar_up") / 100
        part = c2.slider("Participation (%)", 50, 150, 100, 10, key="bar_part") / 100
        rebate = c2.slider(t("Rebate si barrière touchée (%)", "Rebate if barrier hit (%)"), 0, 15, 5, 1, key="bar_reb") / 100
        kw = {"participation": part, "rebate": rebate}
    else:
        barrier = c2.slider(t("Barrière basse (%)", "Lower barrier (%)"), 40, 90, 60 if product == "twin_win" else 70, 5,
                            key=f"bar_down_{product}") / 100
        bonus = c2.slider(t("Niveau du bonus (%)", "Bonus level (%)"), 100, 150, 120, 5, key="bar_bonus",
                          disabled=product != "bonus") / 100
        kw = {"bonus": bonus}
    xs = [0.3 + i * 0.01 for i in range(141)]
    perf = t("Performance finale (%)", "Final performance (%)")
    rows = []
    for x in xs:
        # La barrière basse est forcément touchée si l'on finit en dessous ; idem pour la barrière haute.
        ok = (x < barrier) if product == "shark" else (x > barrier)
        rows.append({perf: round(100 * x),
                     t("Barrière jamais touchée", "Barrier never hit"): formules.barrier_payoff(product, x, False, barrier, **kw) if ok else None,
                     t("Barrière touchée", "Barrier hit"): formules.barrier_payoff(product, x, True, barrier, **kw),
                     t("Action seule", "Stock alone"): 100 * x})
    st.line_chart(pd.DataFrame(rows).set_index(perf), y_label=t("Remboursement pour 100", "Redemption per 100"))
    x_test = st.slider(t("Teste une performance finale (%)", "Try a final performance (%)"), 30, 170, 80, 5, key="bar_x") / 100
    a, b = st.columns(2)
    possible = (x_test < barrier) if product == "shark" else (x_test > barrier)
    a.metric(t("Si la barrière n'a jamais été touchée", "If the barrier was never hit"),
             f"{formules.barrier_payoff(product, x_test, False, barrier, **kw):.1f}" if possible else t("impossible", "not possible"))
    b.metric(t("Si la barrière a été touchée", "If the barrier was hit"), f"{formules.barrier_payoff(product, x_test, True, barrier, **kw):.1f}")


def widget_strategies():
    st.markdown(t("#### 🧪 Simulateur de stratégies : P&L à maturité", "#### 🧪 Strategy simulator: P&L at maturity"))
    c1, c2, c3 = st.columns(3)
    name = c1.selectbox(t("Stratégie", "Strategy"), list(formules.STRATEGIES), key="strat_name")
    sigma = c2.slider(t("Volatilité implicite (%)", "Implied volatility (%)"), 5, 60, 20, 1, key="strat_vol") / 100
    T = c2.slider(t("Maturité (mois)", "Maturity (months)"), 1, 24, 6, 1, key="strat_T") / 12
    k1 = c3.number_input(t("K1 (strike bas)", "K1 (low strike)"), 50, 150, 90, 5, key="strat_k1")
    k2 = c3.number_input(t("K2 (strike central)", "K2 (middle strike)"), 50, 150, 100, 5, key="strat_k2")
    k3 = c3.number_input(t("K3 (strike haut)", "K3 (high strike)"), 50, 150, 110, 5, key="strat_k3")
    if not k1 < k2 < k3:
        st.error(t("Il faut K1 < K2 < K3.", "You need K1 < K2 < K3."))
        return
    spot = 100.0
    strikes = {"K1": k1, "K2": k2, "K3": k3}
    premiums = {(kind, k): formules.black_scholes(spot, k, T, 0.0, sigma, kind=kind)
                for k in (k1, k2, k3) for kind in ("call", "put")}
    legs = []
    for kind, key, qty in formules.STRATEGIES[name]:
        if kind == "stock":
            legs.append(t(f"{'achat' if qty > 0 else 'vente'} de l'action à 100",
                          f"{'buy' if qty > 0 else 'sell'} the stock at 100"))
        else:
            k = strikes[key]
            legs.append(t(f"{'achat' if qty > 0 else 'vente'} de {abs(qty)} {kind} {k} (prime {premiums[(kind, k)]:.2f})",
                          f"{'buy' if qty > 0 else 'sell'} {abs(qty)} {kind} {k} (premium {premiums[(kind, k)]:.2f})"))
    st.markdown(t("**Composition** : ", "**Legs**: ") + " ; ".join(legs))

    grid = [spot * i / 200 for i in range(401)]  # spot final de 0 à 200
    pnl = [formules.strategy_pnl(name, x, strikes, premiums, spot) for x in grid]
    shown = [(x, p) for x, p in zip(grid, pnl) if 40 <= x <= 160]
    spot_t = t("Spot à maturité", "Spot at maturity")
    st.line_chart(pd.DataFrame(shown, columns=[spot_t, "P&L"]).set_index(spot_t))

    # Au-delà de 200, le P&L continue avec la même pente : si elle n'est pas nulle, le gain ou la perte est illimité.
    slope = pnl[-1] - pnl[-2]
    max_gain = t("illimité", "unlimited") if slope > 1e-9 else f"{max(pnl):.2f}"
    max_loss = t("illimitée", "unlimited") if slope < -1e-9 else f"{min(pnl):.2f}"
    breakevens = [round((grid[i] + grid[i + 1]) / 2, 1) for i in range(len(grid) - 1)
                  if (pnl[i] < 0) != (pnl[i + 1] < 0)]
    m1, m2, m3 = st.columns(3)
    m1.metric(t("Gain maximal", "Maximum gain"), max_gain)
    m2.metric(t("Perte maximale", "Maximum loss"), max_loss)
    m3.metric(t("Point(s) mort(s)", "Breakeven(s)"), ", ".join(str(b) for b in breakevens) or t("aucun", "none"))
    st.caption(t("Primes calculées avec Black-Scholes (spot 100, taux nuls). Change la vol : les stratégies ", "Premiums computed with Black-Scholes (spot 100, zero rates). Change the vol: option-buying ") +
               t("acheteuses d'options coûtent plus cher, les vendeuses rapportent plus.", "strategies cost more, option-selling ones bring in more."))


def widget_dcf():
    st.markdown(t("#### 🧪 Calculateur DCF", "#### 🧪 DCF calculator"))
    c1, c2, c3 = st.columns(3)
    fcf0 = c1.number_input(t("FCF de l'année écoulée (M€)", "Last year's FCF (€m)"), value=100.0, min_value=0.0, step=10.0, key="dcf_fcf")
    growth = c1.slider(t("Croissance des FCF sur l'horizon (%)", "FCF growth over the horizon (%)"), -5.0, 25.0, 5.0, 0.5, key="dcf_gr") / 100
    years = c1.slider(t("Horizon explicite (années)", "Explicit horizon (years)"), 3, 10, 5, key="dcf_years")
    ke = c2.slider(t("Coût des fonds propres kₑ (%)", "Cost of equity kₑ (%)"), 4.0, 15.0, 9.0, 0.25, key="dcf_ke") / 100
    kd = c2.slider(t("Coût de la dette k_d (%)", "Cost of debt k_d (%)"), 1.0, 10.0, 5.0, 0.25, key="dcf_kd") / 100
    weight_d = c2.slider(t("Part de la dette D/(D+E) (%)", "Debt weight D/(D+E) (%)"), 0, 70, 30, 5, key="dcf_wd") / 100
    tax = c2.slider(t("Taux d'impôt (%)", "Tax rate (%)"), 0, 40, 25, 1, key="dcf_tax") / 100
    g = c3.slider(t("Croissance perpétuelle g (%)", "Perpetual growth g (%)"), 0.0, 4.0, 2.0, 0.25, key="dcf_g") / 100
    net_debt = c3.number_input(t("Dette nette (M€)", "Net debt (€m)"), value=500.0, step=50.0, key="dcf_nd")
    shares = c3.number_input(t("Nombre d'actions (millions)", "Number of shares (millions)"), value=100.0, min_value=0.1, step=10.0, key="dcf_sh")
    w = formules.wacc(1 - weight_d, weight_d, ke, kd, tax)
    if w <= g:
        st.error(t(f"Le WACC ({w:.2%}) doit être supérieur à g : sinon la valeur terminale est infinie.",
                   f"WACC ({w:.2%}) must be above g, otherwise the terminal value is infinite."))
        return
    r = formules.dcf(fcf0, growth, years, w, g, net_debt, shares)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("WACC", f"{w:.2%}")
    m2.metric(t("VE (M€)", "EV (€m)"), f"{r['ve']:,.0f}".replace(",", " "))
    m3.metric(t("Par action (€)", "Per share (€)"), f"{r['par_action']:.2f}")
    m4.metric(t("Poids de la VT", "TV weight"), f"{r['va_vt'] / r['ve']:.0%}")
    st.caption(t(f"VA des flux explicites : {r['va_flux']:,.0f} M€ · valeur terminale actualisée : {r['va_vt']:,.0f} M€ · "
                 f"fonds propres : {r['fonds_propres']:,.0f} M€.".replace(",", " "),
                 f"PV of explicit cash flows: €{r['va_flux']:,.0f}m · discounted terminal value: €{r['va_vt']:,.0f}m · "
                 f"equity value: €{r['fonds_propres']:,.0f}m."))
    st.markdown(t("**Table de sensibilité : valeur par action (€)** — WACC en ligne, g en colonne",
                  "**Sensitivity table: value per share (€)** — WACC in rows, g in columns"))
    rows = {}
    for dw in (-0.01, -0.005, 0, 0.005, 0.01):
        ww = w + dw
        rows[f"WACC {ww:.2%}"] = {f"g {gg:.2%}": (round(formules.dcf(fcf0, growth, years, ww, gg, net_debt, shares)["par_action"], 2)
                                                   if ww > gg else None)
                                  for gg in (g - 0.005, g, g + 0.005)}
    st.dataframe(pd.DataFrame(rows).T, width="stretch")


def widget_courbe_commodity():
    st.markdown(t("#### 🧪 Courbe à terme et coût de roulement", "#### 🧪 Forward curve and roll cost"))
    c1, c2 = st.columns(2)
    spot = c1.number_input(t("Prix spot", "Spot price"), value=80.0, min_value=1.0, step=1.0, key="cc_spot")
    r = c1.slider(t("Taux de financement r (%)", "Funding rate r (%)"), 0.0, 8.0, 4.0, 0.25, key="cc_r") / 100
    u = c2.slider(t("Coût de stockage u (% par an)", "Storage cost u (% per year)"), 0.0, 15.0, 2.0, 0.5, key="cc_u") / 100
    y = c2.slider(t("Convenience yield y (% par an)", "Convenience yield y (% per year)"), 0.0, 30.0, 1.0, 0.5, key="cc_y") / 100
    months = list(range(0, 25))
    mat = t("Échéance (mois)", "Maturity (months)")
    curve = pd.DataFrame({mat: months,
                          t("Prix à terme", "Forward price"): [formules.commodity_forward(spot, r, u, y, m / 12) for m in months]})
    st.line_chart(curve.set_index(mat))
    carry = r + u - y
    f1 = formules.commodity_forward(spot, r, u, y, 1 / 12)
    m1, m2, m3 = st.columns(3)
    m1.metric(t("Forme de la courbe", "Curve shape"), "Contango" if carry > 0 else ("Backwardation" if carry < 0 else t("Plate", "Flat")))
    m2.metric(t("Future 1 mois", "1-month future"), f"{f1:.2f}")
    m3.metric(t("Roll yield annuel (spot stable)", "Annual roll yield (flat spot)"), f"{-carry:+.1%}")
    st.caption(t(f"Roll yield d'un investisseur long qui roule chaque mois, si le spot ne bouge pas : négatif en contango, "
                 f"positif en backwardation. Il s'y ajoute le rendement du collatéral placé au taux r ({r:+.1%}), soit au total "
                 f"{-(u - y):+.1%} par an. Monte le convenience yield pour simuler un marché tendu.",
                 f"Roll yield of a long investor rolling every month, if the spot does not move: negative in contango, "
                 f"positive in backwardation. Add the return on collateral invested at rate r ({r:+.1%}), for a total of "
                 f"{-(u - y):+.1%} per year. Raise the convenience yield to simulate a tight market."))


def widget_surapprentissage():
    """Surapprentissage : ajuster des polynômes de degré croissant sur des données bruitées."""
    import numpy as np
    st.markdown(t("#### 🧪 À toi de jouer : voir le surapprentissage", "#### 🧪 Your turn: see overfitting"))
    c1, c2, c3 = st.columns(3)
    degree = c1.slider(t("Degré du polynôme (complexité)", "Polynomial degree (complexity)"), 1, 15, 3, key="ml_deg")
    n_train = c2.slider(t("Points d'entraînement", "Training points"), 10, 100, 20, 5, key="ml_n")
    noise = c3.slider(t("Bruit", "Noise"), 0.0, 1.0, 0.3, 0.05, key="ml_noise")
    rng = np.random.default_rng(7)

    def truth(x):
        return np.sin(2 * np.pi * x)

    x_tr = np.sort(rng.uniform(0, 1, n_train))
    y_tr = truth(x_tr) + rng.normal(0, noise, n_train)
    x_te = rng.uniform(0, 1, 300)
    y_te = truth(x_te) + rng.normal(0, noise, 300)

    def mse_for(d):
        poly = np.polynomial.Polynomial.fit(x_tr, y_tr, d)
        return float(np.mean((poly(x_tr) - y_tr) ** 2)), float(np.mean((poly(x_te) - y_te) ** 2)), poly

    mse_tr, mse_te, poly = mse_for(degree)
    m1, m2, m3 = st.columns(3)
    m1.metric(t("Erreur d'entraînement (MSE)", "Training error (MSE)"), f"{mse_tr:.3f}")
    m2.metric(t("Erreur de test (MSE)", "Test error (MSE)"), f"{mse_te:.3f}")
    m3.metric(t("Bruit irréductible", "Irreducible noise"), f"{noise ** 2:.3f}")

    import altair as alt
    grid = np.linspace(0, 1, 200)
    fit_name, truth_name, pts_name = t("Modèle ajusté", "Fitted model"), t("Vraie relation", "True relationship"), \
        t("Points d'entraînement", "Training points")
    lines = pd.DataFrame({"x": np.concatenate([grid, grid]),
                          "y": np.concatenate([np.clip(poly(grid), -2.5, 2.5), truth(grid)]),
                          "s": [fit_name] * len(grid) + [truth_name] * len(grid)})
    colors = alt.Scale(domain=[fit_name, truth_name, pts_name], range=["#C0504D", "#4472C4", "#333333"])
    chart = (alt.Chart(lines).mark_line(strokeWidth=2.5).encode(
                 x=alt.X("x:Q", title="x"), y=alt.Y("y:Q", title="y", scale=alt.Scale(domain=[-2.5, 2.5])),
                 color=alt.Color("s:N", scale=colors, legend=alt.Legend(orient="bottom", title=None)))
             + alt.Chart(pd.DataFrame({"x": x_tr, "y": y_tr, "s": pts_name})).mark_circle(size=45).encode(
                 x="x:Q", y="y:Q", color=alt.Color("s:N", scale=colors)))
    st.altair_chart(chart.properties(height=320), width="stretch")

    errs = [mse_for(d)[:2] for d in range(1, 16)]
    st.markdown(t("**Erreur selon la complexité**", "**Error versus complexity**"))
    tr_name, te_name = t("Entraînement", "Training"), "Test"
    err_df = pd.DataFrame({"deg": list(range(1, 16)) * 2,
                           "mse": [e[0] for e in errs] + [e[1] for e in errs],
                           "s": [tr_name] * 15 + [te_name] * 15})
    err_chart = alt.Chart(err_df).mark_line(point=True, strokeWidth=2.5).encode(
        x=alt.X("deg:Q", title=t("Degré du polynôme", "Polynomial degree"), scale=alt.Scale(domain=[1, 15])),
        y=alt.Y("mse:Q", title=t("Erreur (MSE, échelle log)", "Error (MSE, log scale)"), scale=alt.Scale(type="log")),
        color=alt.Color("s:N", scale=alt.Scale(domain=[tr_name, te_name], range=["#4472C4", "#C0504D"]),
                        legend=alt.Legend(orient="bottom", title=None)))
    st.altair_chart(err_chart.properties(height=280), width="stretch")
    best = 1 + min(range(15), key=lambda i: errs[i][1])
    st.caption(t(f"Meilleur degré en test : {best}. Au-delà, le modèle apprend le bruit : l'erreur d'entraînement baisse "
                 "mais l'erreur de test remonte. Avec plus de points ou moins de bruit, on peut se permettre un modèle plus complexe.",
                 f"Best degree on the test set: {best}. Beyond that, the model learns the noise: training error falls but "
                 "test error rises. With more points or less noise, a more complex model becomes affordable."))


def widget_perte_attendue():
    st.markdown(t("#### 🧪 À toi de jouer : perte attendue d'un crédit", "#### 🧪 Your turn: expected loss on a loan"))
    c1, c2, c3 = st.columns(3)
    drawn = c1.number_input(t("Montant tiré (€)", "Drawn amount (€)"), value=600_000.0, min_value=0.0, step=50_000.0, key="el_drawn")
    undrawn = c1.number_input(t("Montant non tiré (€)", "Undrawn amount (€)"), value=400_000.0, min_value=0.0, step=50_000.0, key="el_undrawn")
    ccf = c2.slider(t("Facteur de conversion CCF (%)", "Credit conversion factor CCF (%)"), 0, 100, 50, 5, key="el_ccf") / 100
    pd_ = c2.slider("PD (%)", 0.03, 20.0, 2.0, 0.01, key="el_pd") / 100
    lgd = c3.slider("LGD (%)", 0, 100, 45, 5, key="el_lgd") / 100
    ead = formules.ead_credit_line(drawn, undrawn, ccf)
    el = formules.expected_loss(pd_, lgd, ead)
    m1, m2, m3 = st.columns(3)
    m1.metric("EAD", money(ead))
    m2.metric(t("Perte attendue", "Expected loss"), money(el))
    m3.metric(t("En % de l'EAD", "As % of EAD"), f"{el / ead:.2%}" if ead else "—")
    st.caption(t("C'est le coût moyen du risque : la marge du prêt doit au moins le couvrir, en plus du coût du capital.",
                 "This is the average cost of risk: the loan's margin must at least cover it, on top of the cost of capital."))


def widget_capital_irb():
    st.markdown(t("#### 🧪 À toi de jouer : capital réglementaire (formule IRB de Bâle)",
                  "#### 🧪 Your turn: regulatory capital (Basel IRB formula)"))
    c1, c2, c3 = st.columns(3)
    pd_ = c1.slider("PD (%)", 0.03, 20.0, 1.0, 0.01, key="irb_pd") / 100
    lgd = c2.slider("LGD (%)", 5, 100, 45, 5, key="irb_lgd") / 100
    mat = c3.slider(t("Maturité (années)", "Maturity (years)"), 1.0, 5.0, 2.5, 0.5, key="irb_m")
    ead = c1.number_input(t("Exposition EAD (M€)", "Exposure EAD (€m)"), value=10.0, min_value=0.1, step=1.0, key="irb_ead")
    k, rw, r = formules.irb_capital(pd_, lgd, mat)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric(t("Corrélation R", "Correlation R"), f"{r:.1%}")
    m2.metric(t("Capital K (par € exposé)", "Capital K (per € exposed)"), f"{k:.2%}")
    m3.metric(t("Pondération RWA", "Risk weight"), f"{rw:.0%}")
    m4.metric(t("RWA (M€)", "RWA (€m)"), f"{rw * ead:.2f}")
    pds = [0.0005, 0.001, 0.0025, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2]
    col = t("Pondération (%)", "Risk weight (%)")
    st.bar_chart(pd.DataFrame({"PD": [f"{x:.2%}" for x in pds],
                               col: [100 * formules.irb_capital(x, lgd, mat)[1] for x in pds]}).set_index("PD"),
                 y_label=col)
    st.caption(t("La pondération augmente avec la PD, puis ralentit : la perte attendue (provisionnée) prend une part croissante "
                 "et la corrélation réglementaire baisse. Contrôle : PD 1 %, LGD 45 %, 2,5 ans donne 92 %, la valeur publiée par Bâle.",
                 "The risk weight rises with PD, then slows down: the (provisioned) expected loss takes a growing share and the "
                 "regulatory correlation falls. Check: PD 1%, LGD 45%, 2.5 years gives 92%, the value published by Basel."))


def widget_lcr():
    st.markdown(t("#### 🧪 À toi de jouer : ratio de liquidité LCR", "#### 🧪 Your turn: the LCR liquidity ratio"))
    c1, c2, c3 = st.columns(3)
    hqla = c1.number_input(t("Actifs liquides HQLA (Md€)", "Liquid assets HQLA (€bn)"), value=120.0, min_value=0.0, step=5.0, key="lcr_h")
    out = c2.number_input(t("Sorties à 30 jours (Md€)", "30-day outflows (€bn)"), value=150.0, min_value=0.1, step=5.0, key="lcr_o")
    inf = c3.number_input(t("Entrées à 30 jours (Md€)", "30-day inflows (€bn)"), value=60.0, min_value=0.0, step=5.0, key="lcr_i")
    ratio = formules.lcr(hqla, out, inf)
    m1, m2, m3 = st.columns(3)
    m1.metric(t("Entrées retenues", "Inflows counted"), f"{min(inf, 0.75 * out):.1f}")
    m2.metric(t("Sorties nettes", "Net outflows"), f"{out - min(inf, 0.75 * out):.1f}")
    m3.metric("LCR", f"{ratio:.0%}", delta=t("conforme", "compliant") if ratio >= 1 else t("sous 100 %", "below 100%"),
              delta_color="normal" if ratio >= 1 else "inverse")
    st.caption(t("Les entrées sont plafonnées à 75 % des sorties : une banque doit toujours détenir des actifs liquides "
                 "couvrant au moins un quart de ses sorties.",
                 "Inflows are capped at 75% of outflows: a bank must always hold liquid assets covering at least a quarter of its outflows."))


def widget_duration_gap():
    st.markdown(t("#### 🧪 À toi de jouer : choc de taux sur le bilan d'une banque",
                  "#### 🧪 Your turn: a rate shock on a bank's balance sheet"))
    c1, c2, c3 = st.columns(3)
    a = c1.number_input(t("Actifs (Md€)", "Assets (€bn)"), value=100.0, min_value=1.0, step=5.0, key="dg_a")
    da = c1.slider(t("Duration des actifs", "Asset duration"), 0.0, 10.0, 5.0, 0.25, key="dg_da")
    l = c2.number_input(t("Passifs (Md€)", "Liabilities (€bn)"), value=90.0, min_value=0.0, step=5.0, key="dg_l")
    dl = c2.slider(t("Duration des passifs", "Liability duration"), 0.0, 10.0, 2.0, 0.25, key="dg_dl")
    shock = c3.slider(t("Choc de taux (points de base)", "Rate shock (basis points)"), -300, 300, 100, 25, key="dg_dy") / 10_000
    if l >= a:
        st.error(t("Les passifs doivent être inférieurs aux actifs (fonds propres positifs).",
                   "Liabilities must be smaller than assets (positive equity)."))
        return
    gap, d_eq = formules.duration_gap(a, da, l, dl, shock)
    equity = a - l
    m1, m2, m3 = st.columns(3)
    m1.metric(t("Gap de duration", "Duration gap"), f"{gap:.2f}")
    m2.metric(t("Δ valeur des fonds propres (Md€)", "Δ equity value (€bn)"), f"{d_eq:+.2f}")
    m3.metric(t("En % des fonds propres", "As % of equity"), f"{d_eq / equity:+.1%}")
    st.caption(t("Un gap positif (actifs plus longs que les passifs) fait perdre de la valeur quand les taux montent : "
                 "c'est ce qui est arrivé à Silicon Valley Bank en 2022-2023.",
                 "A positive gap (assets longer than liabilities) loses value when rates rise: this is what happened to "
                 "Silicon Valley Bank in 2022-2023."))


def widget_ratios_capital():
    st.markdown(t("#### 🧪 À toi de jouer : ratios de solvabilité de Bâle III", "#### 🧪 Your turn: Basel III solvency ratios"))
    c1, c2, c3 = st.columns(3)
    cet1 = c1.number_input("CET1 (Md€)", value=12.0, min_value=0.0, step=0.5, key="cap_cet1")
    at1 = c1.number_input(t("Additional Tier 1 (Md€)", "Additional Tier 1 (€bn)"), value=1.5, min_value=0.0, step=0.5, key="cap_at1")
    t2 = c1.number_input(t("Tier 2 (Md€)", "Tier 2 (€bn)"), value=2.0, min_value=0.0, step=0.5, key="cap_t2")
    rwa_c = c2.number_input(t("RWA crédit (Md€)", "Credit RWA (€bn)"), value=80.0, min_value=0.0, step=5.0, key="cap_rc")
    rwa_m = c2.number_input(t("RWA marché (Md€)", "Market RWA (€bn)"), value=8.0, min_value=0.0, step=1.0, key="cap_rm")
    rwa_o = c2.number_input(t("RWA opérationnel (Md€)", "Operational RWA (€bn)"), value=12.0, min_value=0.0, step=1.0, key="cap_ro")
    expo = c3.number_input(t("Exposition de levier (Md€)", "Leverage exposure (€bn)"), value=350.0, min_value=1.0, step=10.0, key="cap_exp")
    ccyb = c3.slider(t("Coussin contracyclique (%)", "Countercyclical buffer (%)"), 0.0, 2.5, 1.0, 0.25, key="cap_ccyb") / 100
    gsib = c3.slider(t("Coussin systémique (%)", "Systemic buffer (%)"), 0.0, 3.5, 1.0, 0.5, key="cap_gsib") / 100
    rwa = rwa_c + rwa_m + rwa_o
    if rwa <= 0:
        st.error(t("Les RWA doivent être positifs.", "RWA must be positive."))
        return
    req_cet1 = 0.045 + 0.025 + ccyb + gsib
    rows = [
        ("CET1", cet1 / rwa, req_cet1),
        ("Tier 1", (cet1 + at1) / rwa, 0.06 + 0.025 + ccyb + gsib),
        (t("Total des fonds propres", "Total capital"), (cet1 + at1 + t2) / rwa, 0.08 + 0.025 + ccyb + gsib),
        (t("Levier (Tier 1 / exposition)", "Leverage (Tier 1 / exposure)"), (cet1 + at1) / expo, 0.03),
    ]
    col_r, col_m, col_s = t("Ratio", "Ratio"), t("Exigence (coussins inclus)", "Requirement (buffers included)"), t("Statut", "Status")
    st.table(pd.DataFrame([{"": n, col_r: f"{v:.2%}", col_m: f"{m:.2%}", col_s: "✅" if v >= m else "❌"} for n, v, m in rows])
             .set_index(""))
    st.caption(t(f"RWA totaux : {rwa:.1f} Md€. Le pilier 2 (exigence propre à chaque banque, fixée par le superviseur) "
                 "s'ajoute en pratique à ces minimums.",
                 f"Total RWA: €{rwa:.1f}bn. In practice, Pillar 2 (a bank-specific requirement set by the supervisor) comes on "
                 "top of these minimums."))


def widget_brownien():
    """Trajectoires browniennes, enveloppe ±2√t et vérification du principe de réflexion."""
    import altair as alt
    import numpy as np
    st.markdown(t("#### 🧪 À toi de jouer : simuler des mouvements browniens", "#### 🧪 Your turn: simulate Brownian motions"))
    c1, c2, c3 = st.columns(3)
    n_show = c1.slider(t("Trajectoires affichées", "Paths shown"), 1, 40, 12, key="bm_n")
    steps = c2.select_slider(t("Pas de temps", "Time steps"), [50, 100, 250, 500, 1000], value=250, key="bm_steps")
    a = c3.slider(t("Barrière a (principe de réflexion)", "Barrier a (reflection principle)"), 0.25, 2.5, 1.0, 0.25, key="bm_a")
    seed = c1.number_input(t("Graine aléatoire", "Random seed"), 0, 9999, 42, key="bm_seed")
    rng = np.random.default_rng(int(seed))
    n_stats, T = 4000, 1.0
    dt = T / steps
    incr = rng.normal(0.0, np.sqrt(dt), size=(n_stats, steps))
    paths = np.concatenate([np.zeros((n_stats, 1)), np.cumsum(incr, axis=1)], axis=1)
    times = np.linspace(0, T, steps + 1)
    rows = [{"t": float(times[j]), "W": float(paths[i, j]), "id": i} for i in range(n_show) for j in range(0, steps + 1, max(1, steps // 200))]
    env = pd.DataFrame({"t": times, "haut": 2 * np.sqrt(times), "bas": -2 * np.sqrt(times)})
    band = alt.Chart(env).mark_area(opacity=0.12, color="#4472C4").encode(x="t:Q", y="bas:Q", y2="haut:Q")
    lines = alt.Chart(pd.DataFrame(rows)).mark_line(strokeWidth=1.2, opacity=0.8).encode(
        x=alt.X("t:Q", title=t("Temps", "Time")), y=alt.Y("W:Q", title="W(t)"), color=alt.Color("id:N", legend=None))
    barrier = alt.Chart(pd.DataFrame({"y": [a]})).mark_rule(color="#C0504D", strokeDash=[6, 4]).encode(y="y:Q")
    st.altair_chart((band + lines + barrier).properties(height=330), width="stretch")
    var_emp = float(np.var(paths[:, -1]))
    hit_emp = float(np.mean(paths.max(axis=1) >= a))
    hit_th = 2 * (1 - formules.norm_cdf(a / np.sqrt(T)))
    m1, m2, m3 = st.columns(3)
    m1.metric(t("Variance de W(1), simulée", "Variance of W(1), simulated"), f"{var_emp:.3f}", help=t("Théorie : 1", "Theory: 1"))
    m2.metric(t("P(max ≥ a), simulée", "P(max ≥ a), simulated"), f"{hit_emp:.1%}")
    m3.metric(t("P(max ≥ a), théorie 2(1 − N(a))", "P(max ≥ a), theory 2(1 − N(a))"), f"{hit_th:.1%}")
    st.caption(t("Zone bleue : ±2√t, où restent environ 95 % des trajectoires à chaque instant. Avec peu de pas de temps, la "
                 "probabilité simulée de toucher la barrière est un peu sous-estimée : on rate les franchissements entre deux dates.",
                 "Blue zone: ±2√t, where about 95% of paths lie at each moment. With few time steps, the simulated probability of "
                 "hitting the barrier is slightly underestimated: crossings between two dates are missed."))


def widget_monte_carlo():
    """Prix d'un call par Monte-Carlo comparé à Black-Scholes, avec intervalle de confiance."""
    import altair as alt
    import numpy as np
    st.markdown(t("#### 🧪 À toi de jouer : pricer un call par Monte-Carlo", "#### 🧪 Your turn: price a call by Monte Carlo"))
    c1, c2, c3 = st.columns(3)
    S = c1.number_input("Spot S₀", value=100.0, min_value=1.0, step=1.0, key="mc_S")
    K = c1.number_input("Strike K", value=100.0, min_value=1.0, step=1.0, key="mc_K")
    sigma = c2.slider(t("Volatilité σ (%)", "Volatility σ (%)"), 5, 80, 20, 1, key="mc_vol") / 100
    T = c2.slider(t("Maturité (années)", "Maturity (years)"), 0.1, 5.0, 1.0, 0.1, key="mc_T")
    r = c3.slider(t("Taux r (%)", "Rate r (%)"), 0.0, 8.0, 3.0, 0.25, key="mc_r") / 100
    n = c3.select_slider(t("Nombre de simulations", "Number of simulations"), [100, 1_000, 10_000, 100_000, 1_000_000],
                         value=10_000, key="mc_n")
    anti = c1.toggle(t("Variables antithétiques", "Antithetic variables"), value=False, key="mc_anti")
    rng = np.random.default_rng(2024)
    z = rng.standard_normal(n // 2 if anti else n)
    if anti:
        z = np.concatenate([z, -z])
    st_ = S * np.exp((r - 0.5 * sigma ** 2) * T + sigma * np.sqrt(T) * z)
    disc = np.exp(-r * T) * np.maximum(st_ - K, 0.0)
    if anti:
        pairs = 0.5 * (disc[: n // 2] + disc[n // 2:])
        est, se = float(pairs.mean()), float(pairs.std(ddof=1) / np.sqrt(len(pairs)))
    else:
        est, se = float(disc.mean()), float(disc.std(ddof=1) / np.sqrt(n))
    bs = formules.black_scholes(S, K, T, r, sigma, 0.0, "call")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Monte-Carlo", f"{est:.4f}")
    m2.metric(t("Erreur standard", "Standard error"), f"{se:.4f}")
    m3.metric(t("IC 95 %", "95% CI"), f"[{est - 1.96 * se:.3f} ; {est + 1.96 * se:.3f}]")
    m4.metric("Black-Scholes", f"{bs:.4f}", delta=f"{est - bs:+.4f}", delta_color="off")
    k = np.unique(np.logspace(1, np.log10(len(disc)), 120).astype(int))
    running = np.cumsum(disc)[k - 1] / k
    conv = pd.DataFrame({"N": k, "MC": running})
    ch = (alt.Chart(conv).mark_line(color="#4472C4").encode(
              x=alt.X("N:Q", scale=alt.Scale(type="log"), title=t("Nombre de simulations (échelle log)", "Number of simulations (log scale)")),
              y=alt.Y("MC:Q", title=t("Estimation", "Estimate"), scale=alt.Scale(zero=False)))
          + alt.Chart(pd.DataFrame({"y": [bs]})).mark_rule(color="#C0504D", strokeDash=[6, 4]).encode(y="y:Q"))
    st.altair_chart(ch.properties(height=260), width="stretch")
    st.caption(t("La ligne rouge est le prix exact de Black-Scholes. L'estimation converge en 1/√N : multiplier N par 100 divise "
                 "l'erreur par 10. Les variables antithétiques réduisent l'erreur pour le même nombre de tirages.",
                 "The red line is the exact Black-Scholes price. The estimate converges as 1/√N: multiplying N by 100 divides the "
                 "error by 10. Antithetic variables reduce the error for the same number of draws."))


def widget_garch():
    """Simulation d'un GARCH(1,1) et prévision de la volatilité."""
    import altair as alt
    import numpy as np
    st.markdown(t("#### 🧪 À toi de jouer : simuler et prévoir avec un GARCH(1,1)", "#### 🧪 Your turn: simulate and forecast with a GARCH(1,1)"))
    c1, c2, c3 = st.columns(3)
    vol_lt = c1.slider(t("Volatilité annuelle de long terme (%)", "Long-run annual volatility (%)"), 5, 60, 20, 1, key="g_vlt") / 100
    alpha = c2.slider("α (" + t("réaction aux chocs", "reaction to shocks") + ")", 0.0, 0.30, 0.08, 0.01, key="g_a")
    beta = c3.slider("β (" + t("persistance", "persistence") + ")", 0.0, 0.99, 0.90, 0.01, key="g_b")
    seed = c1.number_input(t("Graine aléatoire", "Random seed"), 0, 9999, 7, key="g_seed")
    if alpha + beta >= 1:
        st.error(t("Il faut α + β < 1 pour que la variance revienne vers un niveau de long terme.",
                   "You need α + β < 1 for the variance to revert to a long-run level."))
        return
    var_lt = vol_lt ** 2 / 252
    omega = var_lt * (1 - alpha - beta)
    rng = np.random.default_rng(int(seed))
    n = 750
    sig2 = np.empty(n)
    ret = np.empty(n)
    sig2[0] = var_lt
    for i in range(n):
        if i:
            sig2[i] = omega + alpha * ret[i - 1] ** 2 + beta * sig2[i - 1]
        ret[i] = np.sqrt(sig2[i]) * rng.standard_normal()
    vol_ann = np.sqrt(sig2 * 252) * 100
    days = np.arange(n)
    df = pd.DataFrame({"jour": days, "ret": ret * 100, "vol": vol_ann})
    x_axis = alt.X("jour:Q", title=t("Jour", "Day"), scale=alt.Scale(domain=[0, n - 1], nice=False))
    r_ch = alt.Chart(df).mark_line(color="#7F7F7F", strokeWidth=0.8).encode(
        x=x_axis, y=alt.Y("ret:Q", title=t("Rendement (%)", "Return (%)")))
    v_ch = alt.Chart(df).mark_line(color="#C0504D", strokeWidth=1.8).encode(
        x=x_axis, y=alt.Y("vol:Q", title=t("Volatilité annualisée (%)", "Annualised volatility (%)"), scale=alt.Scale(zero=False)))
    st.markdown(t("**Rendements simulés : les grappes de volatilité**", "**Simulated returns: volatility clustering**"))
    st.altair_chart(r_ch.properties(height=200), width="stretch")
    st.markdown(t("**Volatilité conditionnelle σₜ (annualisée)**", "**Conditional volatility σₜ (annualised)**"))
    st.altair_chart(v_ch.properties(height=200), width="stretch")
    persist = alpha + beta
    st.markdown(t("**Prévision depuis le dernier jour : retour vers la volatilité de long terme**",
                  "**Forecast from the last day: reversion to long-run volatility**"))
    h = np.arange(0, 121)
    fc = np.sqrt((var_lt + persist ** h * (sig2[-1] - var_lt)) * 252) * 100
    st.altair_chart(alt.Chart(pd.DataFrame({"h": h, "v": fc})).mark_line(color="#4472C4").encode(
        x=alt.X("h:Q", title=t("Horizon (jours)", "Horizon (days)")),
        y=alt.Y("v:Q", title=t("Volatilité prévue (%)", "Forecast volatility (%)"), scale=alt.Scale(zero=False)))
        .properties(height=200), width="stretch")
    m1, m2, m3 = st.columns(3)
    m1.metric("ω", f"{omega:.2e}")
    m2.metric(t("Persistance α + β", "Persistence α + β"), f"{persist:.2f}")
    m3.metric(t("Demi-vie d'un choc (jours)", "Half-life of a shock (days)"),
              f"{np.log(0.5) / np.log(persist):.1f}" if persist > 0 else "—")
    st.caption(t("Monte α : la volatilité réagit plus fort aux chocs (pics). Monte β : elle reste élevée plus longtemps. Avec α + β "
                 "proche de 1, les chocs mettent des mois à se dissiper.",
                 "Raise α: volatility reacts more strongly to shocks (spikes). Raise β: it stays high for longer. With α + β close "
                 "to 1, shocks take months to fade."))


WIDGETS = {"brownien": widget_brownien, "monte_carlo": widget_monte_carlo, "garch": widget_garch, "perte_attendue": widget_perte_attendue, "capital_irb": widget_capital_irb, "lcr": widget_lcr, "duration_gap": widget_duration_gap, "ratios_capital": widget_ratios_capital, "surapprentissage": widget_surapprentissage, "courbe_commodity": widget_courbe_commodity, "dcf": widget_dcf, "strategies": widget_strategies, "black_scholes": widget_black_scholes, "binomial": widget_binomial,
           "var": widget_var, "capital_garanti": widget_capital_garanti,
           "autocall": widget_autocall, "barrieres": widget_barrieres}


def money(x):
    """Montant en euros : « 23 263 € » en français, « €23,263 » en anglais."""
    return f"€{x:,.0f}" if lang() == "en" else f"{x:,.0f} €".replace(",", " ")


def render_course(module, key_prefix=""):
    """Affiche un module de cours : chapitre choisi, contenu, calculateur, points clés, navigation."""
    import progression as prog
    data = prog.load()
    chapitres = module["chapitres"]
    ids = {c["id"] for c in chapitres}
    lus = [c for c in data["chapitres_lus"].get(module["id"], []) if c in ids]

    st.title(module["titre"])
    st.caption(module["resume"])
    st.progress(len(lus) / len(chapitres), text=t(f"Chapitres lus : {len(lus)} / {len(chapitres)}",
                                                  f"Chapters read: {len(lus)} / {len(chapitres)}"))

    # Index du chapitre affiché, mémorisé par module
    key = f"{key_prefix}chap_{module['id']}"
    idx = min(st.session_state.get(key, 0), len(chapitres) - 1)
    labels = [("✅ " if c["id"] in lus else "⬜ ") + c["titre"] for c in chapitres]
    idx = st.selectbox(t("Chapitre", "Chapter"), range(len(chapitres)), index=idx, format_func=lambda i: labels[i])
    st.session_state[key] = idx
    chap = chapitres[idx]

    st.header(chap["titre"])
    st.markdown(chap["contenu"])

    if chap.get("widget") in WIDGETS:
        with st.container(border=True):
            WIDGETS[chap["widget"]]()

    st.info(t("**Points clés à retenir**", "**Key takeaways**") + "\n\n" + "\n".join(f"- {p}" for p in chap["points_cles"]))

    col1, col2, col3 = st.columns([2, 1, 1])
    deja_lu = chap["id"] in lus
    if col1.button(t("↩️ Marquer comme non lu", "↩️ Mark as unread") if deja_lu
                   else t("✅ J'ai lu et compris ce chapitre", "✅ I have read and understood this chapter"),
                   type="secondary" if deja_lu else "primary"):
        prog.mark_chapter(data, module["id"], chap["id"], read=not deja_lu)
        prog.save(data)
        st.rerun()
    if col2.button(t("⬅️ Précédent", "⬅️ Previous"), disabled=idx == 0):
        st.session_state[key] = idx - 1
        st.rerun()
    if col3.button(t("Suivant ➡️", "Next ➡️"), disabled=idx == len(chapitres) - 1):
        st.session_state[key] = idx + 1
        st.rerun()

    if idx == len(chapitres) - 1:
        st.success(t("Fin du module : teste-toi maintenant avec le quiz !", "End of the module: now test yourself with the quiz!"))
        if st.button(t("✅ Passer le quiz de ce module", "✅ Take this module's quiz"), key=f"{key}_quiz"):
            st.session_state["module_id"] = module["id"]
            st.switch_page("vues/2_Quiz.py")


def score_color(pct):
    return "🟢" if pct >= 0.8 else ("🟠" if pct >= 0.5 else "🔴")
