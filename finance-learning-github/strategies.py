"""Moteur des 30 stratégies d'options de l'onglet « Stratégies de trading ».

Chaque stratégie = une liste de jambes (type, strike, quantité, échéance) :
- type : "call", "put" ou "stock" ;
- strike : "K1" à "K4" (valeurs par défaut dans `strikes`) ;
- quantité : + achat, − vente ;
- échéance : "T1" (courte) ou "T2" (longue, seulement pour les spreads calendaires).
Le P&L est calculé à l'échéance T1 : les options T1 valent leur payoff, les options T2 sont revalorisées
avec Black-Scholes pour le temps qui leur reste.
"""
import formules

HAUSSE, BAISSE, NEUTRE = "haussiere", "baissiere", "neutre"
CATEGORIES = [HAUSSE, BAISSE, NEUTRE]


def _s(cat, legs, **strikes):
    return {"categorie": cat, "jambes": legs, "strikes": strikes}


C, P, S = "call", "put", "stock"

STRATS = {
    # ---------------------------------------------------------------- haussières
    "long_call": _s(HAUSSE, [(C, "K1", 1, "T1")], K1=100),
    "short_put": _s(HAUSSE, [(P, "K1", -1, "T1")], K1=95),
    "long_synthetic": _s(HAUSSE, [(C, "K1", 1, "T1"), (P, "K1", -1, "T1")], K1=100),
    "call_backspread": _s(HAUSSE, [(C, "K1", -1, "T1"), (C, "K2", 2, "T1")], K1=100, K2=110),
    "call_bull_spread": _s(HAUSSE, [(C, "K1", 1, "T1"), (C, "K2", -1, "T1")], K1=100, K2=110),
    "put_bull_spread": _s(HAUSSE, [(P, "K1", 1, "T1"), (P, "K2", -1, "T1")], K1=90, K2=100),
    "covered_call": _s(HAUSSE, [(S, None, 1, "T1"), (C, "K1", -1, "T1")], K1=110),
    "protective_put": _s(HAUSSE, [(S, None, 1, "T1"), (P, "K1", 1, "T1")], K1=90),
    "collar": _s(HAUSSE, [(S, None, 1, "T1"), (P, "K1", 1, "T1"), (C, "K2", -1, "T1")], K1=90, K2=110),
    # ---------------------------------------------------------------- baissières
    "short_call": _s(BAISSE, [(C, "K1", -1, "T1")], K1=105),
    "long_put": _s(BAISSE, [(P, "K1", 1, "T1")], K1=100),
    "short_synthetic": _s(BAISSE, [(C, "K1", -1, "T1"), (P, "K1", 1, "T1")], K1=100),
    "put_backspread": _s(BAISSE, [(P, "K2", -1, "T1"), (P, "K1", 2, "T1")], K1=90, K2=100),
    "call_bear_spread": _s(BAISSE, [(C, "K1", -1, "T1"), (C, "K2", 1, "T1")], K1=100, K2=110),
    "put_bear_spread": _s(BAISSE, [(P, "K2", 1, "T1"), (P, "K1", -1, "T1")], K1=90, K2=100),
    # ---------------------------------------------------------------- neutres
    "iron_condor": _s(NEUTRE, [(P, "K1", 1, "T1"), (P, "K2", -1, "T1"), (C, "K3", -1, "T1"), (C, "K4", 1, "T1")],
                      K1=80, K2=90, K3=110, K4=120),
    "long_straddle": _s(NEUTRE, [(C, "K1", 1, "T1"), (P, "K1", 1, "T1")], K1=100),
    "short_straddle": _s(NEUTRE, [(C, "K1", -1, "T1"), (P, "K1", -1, "T1")], K1=100),
    "long_strangle": _s(NEUTRE, [(P, "K1", 1, "T1"), (C, "K2", 1, "T1")], K1=90, K2=110),
    "short_strangle": _s(NEUTRE, [(P, "K1", -1, "T1"), (C, "K2", -1, "T1")], K1=90, K2=110),
    "long_guts": _s(NEUTRE, [(C, "K1", 1, "T1"), (P, "K2", 1, "T1")], K1=90, K2=110),
    "short_guts": _s(NEUTRE, [(C, "K1", -1, "T1"), (P, "K2", -1, "T1")], K1=90, K2=110),
    "call_time_spread": _s(NEUTRE, [(C, "K1", -1, "T1"), (C, "K1", 1, "T2")], K1=100),
    "put_time_spread": _s(NEUTRE, [(P, "K1", -1, "T1"), (P, "K1", 1, "T2")], K1=100),
    "call_ratio_spread": _s(NEUTRE, [(C, "K1", 1, "T1"), (C, "K2", -2, "T1")], K1=100, K2=110),
    "put_ratio_spread": _s(NEUTRE, [(P, "K2", 1, "T1"), (P, "K1", -2, "T1")], K1=90, K2=100),
    "long_call_butterfly": _s(NEUTRE, [(C, "K1", 1, "T1"), (C, "K2", -2, "T1"), (C, "K3", 1, "T1")], K1=90, K2=100, K3=110),
    "short_call_butterfly": _s(NEUTRE, [(C, "K1", -1, "T1"), (C, "K2", 2, "T1"), (C, "K3", -1, "T1")], K1=90, K2=100, K3=110),
    "long_put_butterfly": _s(NEUTRE, [(P, "K1", 1, "T1"), (P, "K2", -2, "T1"), (P, "K3", 1, "T1")], K1=90, K2=100, K3=110),
    "double_calendar": _s(NEUTRE, [(P, "K1", -1, "T1"), (P, "K1", 1, "T2"), (C, "K2", -1, "T1"), (C, "K2", 1, "T2")],
                          K1=95, K2=105),
}


def premium(kind, K, T, spot, sigma, r=0.0):
    return formules.black_scholes(spot, K, T, r, sigma, 0.0, kind) if T > 0 else max(
        (spot - K) if kind == "call" else (K - spot), 0.0)


def legs_with_prices(sid, strikes, spot, sigma, t1, t2, r=0.0):
    """Jambes avec strike et prime (positive = payée). Le sous-jacent est acheté au spot."""
    out = []
    for kind, key, qty, mat in STRATS[sid]["jambes"]:
        if kind == "stock":
            out.append({"type": kind, "K": None, "qte": qty, "echeance": mat, "prime": spot})
            continue
        T = t1 if mat == "T1" else t2
        out.append({"type": kind, "K": strikes[key], "qte": qty, "echeance": mat,
                    "prime": premium(kind, strikes[key], T, spot, sigma, r)})
    return out


def pnl(legs, s, spot, sigma, t1, t2, r=0.0, horizon=None):
    """P&L de la stratégie si le sous-jacent vaut s à la date `horizon` (par défaut l'échéance courte T1)."""
    h = t1 if horizon is None else horizon
    total = 0.0
    for leg in legs:
        if leg["type"] == "stock":
            total += leg["qte"] * (s - spot)
            continue
        remaining = (t1 if leg["echeance"] == "T1" else t2) - h
        value = premium(leg["type"], leg["K"], max(remaining, 0.0), s, sigma, r)
        total += leg["qte"] * (value - leg["prime"])
    return total


def profile(legs, spot, sigma, t1, t2, r=0.0, s_max=300.0, n=1201):
    """Gain max, perte max (None = illimité) et points morts, calculés sur une grille de 0 à s_max."""
    grid = [max(s_max * i / (n - 1), 0.01) for i in range(n)]  # 0,01 : Black-Scholes exige un spot > 0
    values = [pnl(legs, x, spot, sigma, t1, t2, r) for x in grid]
    slope = values[-1] - values[-2]
    max_gain = None if slope > 1e-6 else max(values)
    max_loss = None if slope < -1e-6 else min(values)
    breakevens = []
    for i in range(n - 1):
        a, b = values[i], values[i + 1]
        if (a < 0 <= b) or (a >= 0 > b):
            x = grid[i] + (grid[i + 1] - grid[i]) * (0 - a) / (b - a) if b != a else grid[i]
            breakevens.append(round(x, 1))
    return max_gain, max_loss, breakevens, grid, values


def net_premium(legs):
    """Coût net des options à l'ouverture (> 0 : on paie, < 0 : on encaisse), hors sous-jacent."""
    return sum(l["qte"] * l["prime"] for l in legs if l["type"] != "stock")


# ---------------------------------------------------------------- graphiques fixes des fiches
# Paramètres communs à toutes les fiches : spot 100, volatilité 30 %, échéance 3 mois, taux nuls
# (les calendars ont des options longues à 6 mois). Les graphiques montrent le payoff à l'échéance
# et le P&L théorique à 30 jours de l'échéance, puis les grecques à 30 jours et à 3 jours.
SPOT, VOL, T1, T2 = 100.0, 0.30, 0.25, 0.5
JOUR = 1 / 365


def default_legs(sid):
    return legs_with_prices(sid, STRATS[sid]["strikes"], SPOT, VOL, T1, T2)


def value(legs, s, sigma, h):
    """Valeur de marché de la position (hors coût d'entrée) quand le spot vaut s, au temps h après l'ouverture."""
    total = 0.0
    for leg in legs:
        if leg["type"] == "stock":
            total += leg["qte"] * s
            continue
        remaining = (T1 if leg["echeance"] == "T1" else T2) - h
        total += leg["qte"] * premium(leg["type"], leg["K"], max(remaining, 0.0), max(s, 0.01), sigma)
    return total


def greeks_curve(legs, xs, days_left):
    """Delta, gamma, vega (par point de vol) et theta (par jour) de la position, avec `days_left` jours avant T1."""
    h = T1 - days_left * JOUR
    ds = 0.5
    out = {"delta": [], "gamma": [], "vega": [], "theta": []}
    for x in xs:
        up, mid, down = value(legs, x + ds, VOL, h), value(legs, x, VOL, h), value(legs, x - ds, VOL, h)
        out["delta"].append((up - down) / (2 * ds))
        out["gamma"].append((up - 2 * mid + down) / ds ** 2)
        out["vega"].append((value(legs, x, VOL + 0.005, h) - value(legs, x, VOL - 0.005, h)))
        out["theta"].append(value(legs, x, VOL, h + JOUR) - mid)
    return out


def chart_data(sid, lo=70.0, hi=130.0, n=121):
    """Données des graphiques fixes d'une fiche (payoff, P&L à 30 jours, grecques à 30 et 3 jours)."""
    legs = default_legs(sid)
    xs = [lo + (hi - lo) * i / (n - 1) for i in range(n)]
    return {
        "legs": legs,
        "x": xs,
        "payoff": [pnl(legs, x, SPOT, VOL, T1, T2) for x in xs],
        "pnl30": [pnl(legs, x, SPOT, VOL, T1, T2, horizon=T1 - 30 * JOUR) for x in xs],
        "g30": greeks_curve(legs, xs, 30),
        "g3": greeks_curve(legs, xs, 3),
    }
