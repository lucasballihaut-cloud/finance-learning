"""Fiches des 30 stratégies d'options (onglet « Stratégies de trading »).

Les jambes et le calcul du P&L sont dans strategies.py (même identifiants).
Les exemples utilisent toujours le même tableau de primes (spot 100, échéance 3 mois, taux nuls) :
cohérent avec la parité call-put, C − P = S − K.
"""

LANG = "fr"
CATEGORIES = {"haussiere": "📈 Haussières", "baissiere": "📉 Baissières", "neutre": "↔️ Neutres"}

INTRO = r"""
Les 30 stratégies classiques sur options, rangées selon la **vue de marché** : haussière, baissière ou neutre
(pari sur le calme ou, au contraire, sur un grand mouvement). Pour chacune : construction, gain maximal, perte
maximale, points morts, grecques, un exemple chiffré, le graphique du payoff et ceux des grecques.

**Tableau de primes utilisé dans tous les exemples** (spot $100$, échéance 3 mois, taux nuls) :

| Strike | 80 | 90 | 95 | 100 | 105 | 110 | 120 |
|---|---|---|---|---|---|---|---|
| Call | 20,6 | 12 | 9 | 6 | 4 | 2,5 | 0,8 |
| Put | 0,6 | 2 | 4 | 6 | 9 | 12,5 | 20,8 |

Pour les spreads calendaires : call et put 100 à 6 mois à $8{,}5$ ; put 95 et call 105 à 6 mois à $6$.

Ces primes correspondent (à quelques centimes près) aux prix Black-Scholes avec une volatilité de 30 % : ce sont ces prix exacts qu'utilisent les tableaux et les graphiques des fiches.
"""


def _f(nom, vue, quand, construction, gain, perte, pm, grecques, exemple, retenir):
    return {"nom": nom, "vue": vue, "quand": quand, "construction": construction, "gain_max": gain,
            "perte_max": perte, "point_mort": pm, "grecques": grecques, "exemple": exemple, "a_retenir": retenir}


FICHES = {
    # ================================================================ HAUSSIÈRES
    "long_call": _f(
        "Long call (achat de call)", "Fortement haussière",
        "Vous anticipez une hausse nette et voulez limiter votre perte au montant investi, avec un effet de levier.",
        r"Achat d'un call de strike $K$.",
        "Illimité.", "La prime payée.", r"$K + \text{prime}$.",
        "Δ + · Γ + · Vega + · Θ −",
        r"Achat du call 100 à $6$. Si l'action finit à $115$ : $15 - 6 = +9$. Sous $100$ : $-6$. Point mort $106$.",
        "La stratégie la plus simple pour jouer la hausse ; le temps joue contre vous (theta)."),
    "short_put": _f(
        "Short put (vente de put)", "Modérément haussière ou stable",
        "Vous pensez que l'action ne baissera pas sous le strike, ou vous seriez prêt à l'acheter à ce prix.",
        r"Vente d'un put de strike $K$.",
        "La prime encaissée.", r"$K - \text{prime}$ (si l'action tombe à zéro).", r"$K - \text{prime}$.",
        "Δ + · Γ − · Vega − · Θ +",
        r"Vente du put 95 à $4$. Action à $100$ ou plus à l'échéance : $+4$. À $85$ : $-(95 - 85) + 4 = -6$. Point mort $91$.",
        "Revient à être payé pour accepter d'acheter l'action au strike ; perte importante en cas de krach."),
    "long_synthetic": _f(
        "Long synthetic (action synthétique)", "Haussière",
        "Vous voulez l'exposition d'une action détenue sans immobiliser le capital.",
        r"Achat d'un call et vente d'un put, même strike $K$ et même échéance.",
        "Illimité.", r"Jusqu'à $K$ + coût net (si l'action tombe à zéro).", r"$K$ + coût net (≈ le forward).",
        "Δ ≈ +1 · Γ ≈ 0 · Vega ≈ 0 · Θ ≈ 0",
        r"Call 100 acheté $6$, put 100 vendu $6$ : coût nul. À $110$ : $+10$ ; à $90$ : $-10$, comme l'action.",
        "Par la parité call-put, call − put = action − strike actualisé : c'est une action « fabriquée » avec des options."),
    "call_backspread": _f(
        "Call backspread", "Très haussière (grosse hausse attendue)",
        "Vous attendez une forte hausse, sans vouloir perdre grand-chose si le marché baisse.",
        r"Vente d'un call $K_1$ et achat de deux calls $K_2 > K_1$ (souvent pour un crédit ou un coût faible).",
        "Illimité à la hausse ; à la baisse, le crédit encaissé.",
        r"$(K_2 - K_1) - \text{crédit}$, atteinte si l'action finit exactement à $K_2$.",
        r"$K_1 + \text{crédit}$ et $K_2 + (K_2 - K_1) - \text{crédit}$.",
        "Δ + (à la hausse) · Γ + · Vega + · Θ −",
        r"Vente du call 100 ($+6$), achat de 2 calls 110 ($-5$) : crédit $1$. Sous $100$ : $+1$. À $110$ : $-9$ (pire cas). "
        r"À $130$ : $-30 + 40 + 1 = +11$. Points morts $101$ et $119$.",
        "La zone dangereuse est une hausse modérée qui s'arrête près du strike des calls achetés."),
    "call_bull_spread": _f(
        "Call bull spread (bull call spread)", "Modérément haussière",
        "Vous attendez une hausse jusqu'à un niveau précis et voulez réduire le coût d'un call.",
        r"Achat d'un call $K_1$ et vente d'un call $K_2 > K_1$.",
        r"$(K_2 - K_1) - \text{coût net}$.", "Le coût net.", r"$K_1 + \text{coût net}$.",
        "Δ + · Γ faible · Vega faible · Θ faible",
        r"Call 100 acheté $6$, call 110 vendu $2{,}5$ : coût $3{,}5$. Gain max $6{,}5$ au-dessus de $110$, point mort $103{,}5$.",
        "On renonce à la hausse au-delà de $K_2$ pour payer moins cher."),
    "put_bull_spread": _f(
        "Put bull spread (bull put spread)", "Modérément haussière",
        "Même vue que le call bull spread, mais en encaissant une prime dès le départ.",
        r"Achat d'un put $K_1$ et vente d'un put $K_2 > K_1$ (crédit).",
        "Le crédit encaissé.", r"$(K_2 - K_1) - \text{crédit}$.", r"$K_2 - \text{crédit}$.",
        "Δ + · Γ − (près de K₂) · Vega − · Θ +",
        r"Put 90 acheté $2$, put 100 vendu $6$ : crédit $4$. Au-dessus de $100$ : $+4$. Sous $90$ : $-6$. Point mort $96$.",
        "Version « crédit » du bull spread : on gagne si l'action ne baisse pas, même sans hausse."),
    "covered_call": _f(
        "Covered call (achat couvert)", "Stable ou légèrement haussière",
        "Vous détenez l'action et voulez un revenu supplémentaire, en acceptant de la vendre au strike.",
        r"Détention de l'action et vente d'un call $K$ (souvent hors de la monnaie).",
        r"$(K - S_0) + \text{prime}$.", r"$S_0 - \text{prime}$ (si l'action tombe à zéro).", r"$S_0 - \text{prime}$.",
        "Δ + · Γ − · Vega − · Θ +",
        r"Action à $100$, call 110 vendu $2{,}5$ : gain max $12{,}5$ au-dessus de $110$, point mort $97{,}5$.",
        "La prime amortit un peu la baisse, mais la forte hausse est abandonnée."),
    "protective_put": _f(
        "Protective put (put de protection)", "Haussière, avec assurance",
        "Vous détenez l'action, restez optimiste, mais voulez vous protéger d'une forte baisse.",
        r"Détention de l'action et achat d'un put $K$.",
        "Illimité.", r"$(S_0 - K) + \text{prime}$.", r"$S_0 + \text{prime}$.",
        "Δ + · Γ + · Vega + · Θ −",
        r"Action à $100$ + put 90 à $2$ : perte max $12$, point mort $102$, hausse conservée.",
        "C'est une assurance : la prime est le prix de la tranquillité."),
    "collar": _f(
        "Collar", "Légèrement haussière, avec protection",
        "Vous détenez l'action et voulez une protection peu coûteuse, en acceptant de plafonner le gain.",
        r"Détention de l'action, achat d'un put $K_1$ et vente d'un call $K_2 > K_1$.",
        r"$(K_2 - S_0)$ + crédit net (ou − coût net).", r"$(S_0 - K_1)$ − crédit net (ou + coût net).",
        r"$S_0$ − crédit net (ou + coût net).",
        "Δ + · Γ faible · Vega faible · Θ faible",
        r"Action à $100$, put 90 acheté $2$, call 110 vendu $2{,}5$ : crédit $0{,}5$. Résultat compris entre $-9{,}5$ et "
        r"$+10{,}5$, point mort $99{,}5$.",
        "Un « zero-cost collar » choisit les strikes pour que les deux primes se compensent."),

    # ================================================================ BAISSIÈRES
    "short_call": _f(
        "Short call (vente de call)", "Baissière ou stable",
        "Vous pensez que l'action ne dépassera pas le strike d'ici l'échéance.",
        r"Vente d'un call de strike $K$ (sans détenir l'action : « à nu »).",
        "La prime encaissée.", "Illimitée.", r"$K + \text{prime}$.",
        "Δ − · Γ − · Vega − · Θ +",
        r"Vente du call 105 à $4$. Sous $105$ : $+4$. À $120$ : $-15 + 4 = -11$. Point mort $109$.",
        "Gain limité, perte illimitée : à réserver aux traders qui gèrent activement leur risque."),
    "long_put": _f(
        "Long put (achat de put)", "Fortement baissière",
        "Vous anticipez une baisse nette et voulez limiter votre perte à la prime.",
        r"Achat d'un put de strike $K$.",
        r"$K - \text{prime}$ (si l'action tombe à zéro).", "La prime payée.", r"$K - \text{prime}$.",
        "Δ − · Γ + · Vega + · Θ −",
        r"Achat du put 100 à $6$. À $85$ : $15 - 6 = +9$. Au-dessus de $100$ : $-6$. Point mort $94$.",
        "Alternative à la vente à découvert, avec une perte limitée."),
    "short_synthetic": _f(
        "Short synthetic (vente synthétique)", "Baissière",
        "Vous voulez l'équivalent d'une vente à découvert de l'action, avec des options.",
        r"Vente d'un call et achat d'un put, même strike $K$ et même échéance.",
        r"Jusqu'à $K$ − coût net (si l'action tombe à zéro).", "Illimitée.", r"$K$ − coût net.",
        "Δ ≈ −1 · Γ ≈ 0 · Vega ≈ 0 · Θ ≈ 0",
        r"Call 100 vendu $6$, put 100 acheté $6$ : coût nul. À $90$ : $+10$ ; à $110$ : $-10$.",
        "Miroir du long synthetic : position « short action » sans emprunter de titres."),
    "put_backspread": _f(
        "Put backspread", "Très baissière (grosse baisse attendue)",
        "Vous attendez une forte baisse, sans vouloir perdre grand-chose si le marché monte.",
        r"Vente d'un put $K_2$ et achat de deux puts $K_1 < K_2$.",
        r"$2K_1 - K_2$ + crédit (si l'action tombe à zéro) ; à la hausse, le crédit encaissé.",
        r"$(K_2 - K_1) - \text{crédit}$, atteinte si l'action finit exactement à $K_1$.",
        r"$K_2 - \text{crédit}$ et $K_1 - (K_2 - K_1) + \text{crédit}$.",
        "Δ − (à la baisse) · Γ + · Vega + · Θ −",
        r"Vente du put 100 ($+6$), achat de 2 puts 90 ($-4$) : crédit $2$. Au-dessus de $100$ : $+2$. À $90$ : $-8$. "
        r"À $70$ : $-30 + 40 + 2 = +12$. Points morts $98$ et $82$.",
        "Profil d'un pari sur un krach : gagne beaucoup si la baisse est forte."),
    "call_bear_spread": _f(
        "Call bear spread (bear call spread)", "Modérément baissière",
        "Vous pensez que l'action ne montera pas au-delà d'un certain niveau, et voulez encaisser une prime.",
        r"Vente d'un call $K_1$ et achat d'un call $K_2 > K_1$ (crédit).",
        "Le crédit encaissé.", r"$(K_2 - K_1) - \text{crédit}$.", r"$K_1 + \text{crédit}$.",
        "Δ − · Γ − (près de K₁) · Vega − · Θ +",
        r"Call 100 vendu $6$, call 110 acheté $2{,}5$ : crédit $3{,}5$. Sous $100$ : $+3{,}5$. Au-dessus de $110$ : $-6{,}5$. "
        r"Point mort $103{,}5$.",
        "Le call acheté transforme une perte illimitée (short call) en perte limitée."),
    "put_bear_spread": _f(
        "Put bear spread (bear put spread)", "Modérément baissière",
        "Vous attendez une baisse jusqu'à un niveau précis et voulez réduire le coût d'un put.",
        r"Achat d'un put $K_2$ et vente d'un put $K_1 < K_2$.",
        r"$(K_2 - K_1) - \text{coût net}$.", "Le coût net.", r"$K_2 - \text{coût net}$.",
        "Δ − · Γ faible · Vega faible · Θ faible",
        r"Put 100 acheté $6$, put 90 vendu $2$ : coût $4$. Gain max $6$ sous $90$, point mort $96$.",
        "Moins cher qu'un put seul, mais le gain s'arrête sous $K_1$."),

    # ================================================================ NEUTRES
    "iron_condor": _f(
        "Iron condor", "Neutre (marché dans une fourchette)",
        "Vous pensez que l'action restera entre deux niveaux jusqu'à l'échéance.",
        r"Achat d'un put $K_1$, vente d'un put $K_2$, vente d'un call $K_3$, achat d'un call $K_4$ "
        r"($K_1 < K_2 < K_3 < K_4$) : un short strangle protégé par un long strangle plus large.",
        r"Le crédit net, si l'action finit entre $K_2$ et $K_3$.", r"Écart entre deux strikes d'une même aile − crédit.",
        r"$K_2 - \text{crédit}$ et $K_3 + \text{crédit}$.",
        "Δ ≈ 0 · Γ − · Vega − · Θ +",
        r"Put 80 ($-0{,}6$), put 90 ($+2$), call 110 ($+2{,}5$), call 120 ($-0{,}8$) : crédit $3{,}1$. Gain max $3{,}1$ "
        r"entre $90$ et $110$, perte max $6{,}9$, points morts $86{,}9$ et $113{,}1$.",
        "Vente de volatilité à risque limité : très populaire, mais la perte max dépasse souvent le gain max."),
    "long_straddle": _f(
        "Long straddle", "Neutre, gros mouvement attendu (dans un sens ou l'autre)",
        "Vous attendez un grand mouvement (résultats, annonce) sans savoir dans quel sens.",
        r"Achat d'un call et d'un put de même strike $K$ (souvent à la monnaie).",
        "Illimité à la hausse, important à la baisse.", "La somme des deux primes.", r"$K \pm$ (somme des primes).",
        "Δ ≈ 0 · Γ + · Vega + · Θ −",
        r"Call et put 100 à $6$ chacun : coût $12$. Points morts $88$ et $112$ ; perte max $12$ si l'action finit à $100$.",
        "Achat de volatilité : on gagne si la volatilité réalisée dépasse la volatilité implicite payée."),
    "short_straddle": _f(
        "Short straddle", "Neutre, marché calme",
        "Vous pensez que l'action bougera très peu et que la volatilité implicite est trop chère.",
        r"Vente d'un call et d'un put de même strike $K$.",
        "La somme des deux primes (si l'action finit au strike).", "Illimitée.", r"$K \pm$ (somme des primes).",
        "Δ ≈ 0 · Γ − · Vega − · Θ +",
        r"Vente du call et du put 100 : crédit $12$. Points morts $88$ et $112$. À $125$ : $-25 + 12 = -13$.",
        "Vente de volatilité : gains réguliers, pertes potentiellement très lourdes."),
    "long_strangle": _f(
        "Long strangle", "Neutre, très gros mouvement attendu",
        "Comme le straddle, mais moins cher : il faut un mouvement plus fort.",
        r"Achat d'un put $K_1$ et d'un call $K_2 > K_1$, tous deux hors de la monnaie.",
        "Illimité à la hausse, important à la baisse.", "La somme des deux primes.",
        r"$K_1 - \text{primes}$ et $K_2 + \text{primes}$.",
        "Δ ≈ 0 · Γ + · Vega + · Θ −",
        r"Put 90 ($2$) + call 110 ($2{,}5$) : coût $4{,}5$. Points morts $85{,}5$ et $114{,}5$.",
        "Moins cher que le straddle, mais perd tout si l'action reste entre les deux strikes."),
    "short_strangle": _f(
        "Short strangle", "Neutre, marché calme",
        "Vous pensez que l'action restera dans une fourchette large.",
        r"Vente d'un put $K_1$ et d'un call $K_2 > K_1$, hors de la monnaie.",
        "La somme des deux primes.", "Illimitée.", r"$K_1 - \text{primes}$ et $K_2 + \text{primes}$.",
        "Δ ≈ 0 · Γ − · Vega − · Θ +",
        r"Vente du put 90 et du call 110 : crédit $4{,}5$, gagné en entier entre $90$ et $110$. Points morts $85{,}5$ et $114{,}5$.",
        "Fourchette plus large que le short straddle, mais crédit plus faible."),
    "long_guts": _f(
        "Long guts", "Neutre, gros mouvement attendu",
        "Variante du strangle avec des options dans la monnaie.",
        r"Achat d'un call $K_1$ et d'un put $K_2 > K_1$, tous deux dans la monnaie.",
        "Illimité à la hausse, important à la baisse.", r"Coût net − $(K_2 - K_1)$.",
        r"$K_1$ − (coût net − $(K_2 - K_1)$) et $K_2$ + (coût net − $(K_2 - K_1)$).",
        "Δ ≈ 0 · Γ + · Vega + · Θ −",
        r"Call 90 ($12$) + put 110 ($12{,}5$) : coût $24{,}5$, mais le payoff vaut au moins $20$. Perte max $4{,}5$, "
        r"points morts $85{,}5$ et $114{,}5$.",
        "Même profil que le long strangle 90/110 (parité call-put), pour une mise de départ bien plus élevée."),
    "short_guts": _f(
        "Short guts", "Neutre, marché calme",
        "Variante du short strangle avec des options dans la monnaie.",
        r"Vente d'un call $K_1$ et d'un put $K_2 > K_1$, dans la monnaie.",
        r"Crédit net − $(K_2 - K_1)$.", "Illimitée.", r"Les mêmes que le long guts.",
        "Δ ≈ 0 · Γ − · Vega − · Θ +",
        r"Vente du call 90 et du put 110 : crédit $24{,}5$, dont $20$ seront presque sûrement rendus. Gain max $4{,}5$.",
        "Profil d'un short strangle, avec des options plus liquides parfois, mais un risque d'exercice anticipé."),
    "call_time_spread": _f(
        "Call time spread (calendar spread en calls)", "Neutre, spot stable près du strike",
        "Vous pensez que l'action restera proche du strike à court terme, et que la volatilité ne baissera pas.",
        r"Vente d'un call à échéance courte et achat d'un call de même strike à échéance plus longue.",
        "Atteint si l'action est au strike à l'échéance courte (dépend de la volatilité à ce moment).",
        "Environ le coût net (si l'action s'éloigne beaucoup du strike).",
        "Deux points morts autour du strike, qui dépendent de la volatilité (voir le graphique).",
        "Δ ≈ 0 · Γ − · Vega + · Θ +",
        r"Call 100 à 3 mois vendu $6$, call 100 à 6 mois acheté $8{,}5$ : coût $2{,}5$. Si l'action est à $100$ dans 3 mois, "
        r"le call long vaut encore environ $6$ : gain d'environ $3{,}5$.",
        "On profite de l'érosion plus rapide de l'option courte ; long vega, short gamma."),
    "put_time_spread": _f(
        "Put time spread (calendar spread en puts)", "Neutre, spot stable près du strike",
        "Même idée que le call time spread, avec des puts.",
        r"Vente d'un put à échéance courte et achat d'un put de même strike à échéance plus longue.",
        "Atteint si l'action est au strike à l'échéance courte.",
        "Environ le coût net.", "Deux points morts autour du strike, selon la volatilité.",
        "Δ ≈ 0 · Γ − · Vega + · Θ +",
        r"Put 100 à 3 mois vendu $6$, put 100 à 6 mois acheté $8{,}5$ : coût $2{,}5$ ; même profil que la version en calls.",
        "Avec des taux nuls et sans dividende, versions call et put ont le même profil (parité call-put)."),
    "call_ratio_spread": _f(
        "Call ratio vertical spread", "Neutre à légèrement haussière",
        "Vous attendez une hausse modérée jusqu'à un niveau, mais pas au-delà.",
        r"Achat d'un call $K_1$ et vente de deux calls $K_2 > K_1$.",
        r"$(K_2 - K_1)$ − coût net, si l'action finit à $K_2$.", "Illimitée à la hausse.",
        r"$K_1$ + coût net, et $K_2 + (K_2 - K_1)$ − coût net.",
        "Δ ≈ 0 à + · Γ − · Vega − · Θ +",
        r"Call 100 acheté $6$, 2 calls 110 vendus $5$ : coût $1$. Gain max $9$ à $110$, points morts $101$ et $119$, "
        r"perte au-delà de $119$.",
        "Un call vendu n'est pas couvert : attention aux fortes hausses."),
    "put_ratio_spread": _f(
        "Put ratio vertical spread", "Neutre à légèrement baissière",
        "Vous attendez une baisse modérée jusqu'à un niveau, mais pas au-delà.",
        r"Achat d'un put $K_2$ et vente de deux puts $K_1 < K_2$.",
        r"$(K_2 - K_1)$ − coût net, si l'action finit à $K_1$.",
        r"Importante à la baisse (jusqu'à $2K_1 - K_2$ + coût net si l'action tombe à zéro).",
        r"$K_2$ − coût net, et $K_1 - (K_2 - K_1)$ + coût net.",
        "Δ ≈ 0 à − · Γ − · Vega − · Θ +",
        r"Put 100 acheté $6$, 2 puts 90 vendus $4$ : coût $2$. Gain max $8$ à $90$, points morts $98$ et $82$, "
        r"perte sous $82$.",
        "Un put vendu n'est pas couvert : risque en cas de krach."),
    "long_call_butterfly": _f(
        "Long call butterfly", "Neutre, spot au centre à l'échéance",
        "Vous pensez que l'action finira près d'un niveau précis, avec une perte limitée.",
        r"Achat d'un call $K_1$, vente de deux calls $K_2$, achat d'un call $K_3$ (strikes équidistants).",
        r"$(K_2 - K_1)$ − coût net, si l'action finit à $K_2$.", "Le coût net.",
        r"$K_1$ + coût net et $K_3$ − coût net.",
        "Δ ≈ 0 · Γ − (au centre) · Vega − · Θ + (au centre)",
        r"Call 90 ($12$), 2 calls 100 ($-12$), call 110 ($2{,}5$) : coût $2{,}5$. Gain max $7{,}5$ à $100$, points morts "
        r"$92{,}5$ et $107{,}5$.",
        "Pari bon marché sur un marché calme, avec perte limitée."),
    "short_call_butterfly": _f(
        "Short call butterfly", "Neutre, mouvement attendu",
        "Vous attendez que l'action s'éloigne du centre, avec un risque limité.",
        r"Vente d'un call $K_1$, achat de deux calls $K_2$, vente d'un call $K_3$.",
        "Le crédit net (si l'action finit hors de l'intervalle).", r"$(K_2 - K_1)$ − crédit, si l'action finit à $K_2$.",
        r"$K_1$ + crédit et $K_3$ − crédit.",
        "Δ ≈ 0 · Γ + (au centre) · Vega + · Θ − (au centre)",
        r"Crédit $2{,}5$ ; perte max $7{,}5$ à $100$ ; points morts $92{,}5$ et $107{,}5$.",
        "Version à risque limité d'un pari sur la volatilité, mais au gain très plafonné."),
    "long_put_butterfly": _f(
        "Long put butterfly", "Neutre, spot au centre à l'échéance",
        "Même vue que le long call butterfly, construite avec des puts.",
        r"Achat d'un put $K_1$, vente de deux puts $K_2$, achat d'un put $K_3$.",
        r"$(K_2 - K_1)$ − coût net, si l'action finit à $K_2$.", "Le coût net.",
        r"$K_1$ + coût net et $K_3$ − coût net.",
        "Δ ≈ 0 · Γ − (au centre) · Vega − · Θ + (au centre)",
        r"Put 90 ($2$), 2 puts 100 ($-12$), put 110 ($12{,}5$) : coût $2{,}5$, exactement comme la version en calls.",
        "Calls ou puts : même payoff ; le choix dépend de la liquidité et des prix cotés."),
    "double_calendar": _f(
        "Double calendar spread", "Neutre, fourchette autour du spot",
        "Vous pensez que l'action restera entre deux niveaux à court terme, avec une volatilité stable ou en hausse.",
        r"Un put time spread sur $K_1$ et un call time spread sur $K_2 > K_1$ : vente des options courtes, achat des "
        r"options longues de mêmes strikes.",
        r"Atteint si l'action est près de $K_1$ ou de $K_2$ à l'échéance courte.",
        "Environ le coût net (si l'action s'éloigne beaucoup).",
        "Deux points morts de part et d'autre de la fourchette, selon la volatilité.",
        "Δ ≈ 0 · Γ − · Vega + · Θ +",
        r"Put 95 et call 105 à 3 mois vendus ($4$ chacun), mêmes options à 6 mois achetées ($6$ chacune) : coût $4$. "
        r"Profit si l'action reste entre environ $90$ et $112$ dans 3 mois (volatilité inchangée).",
        "Élargit la zone de gain d'un calendar simple ; reste long vega."),
}
