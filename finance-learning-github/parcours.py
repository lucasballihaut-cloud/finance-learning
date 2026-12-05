"""Parcours sur mesure : selon le poste visé, on garde seulement les cours utiles et on les met dans le bon ordre.

Chaque profil liste des étapes :
- ("cours", module_id, [chapitres clés]) : un cours, limité aux chapitres utiles pour ce poste ;
- ("page", chemin, (titre FR, titre EN), (pourquoi FR, pourquoi EN)) : une page d'entraînement.
Les textes sont des couples (français, anglais) traduits à l'affichage avec tr().
"""
import re

from i18n import t


def tr(paire):
    return t(*paire)


STRATEGIES = "vues/10_Strategies.py"
RISQUES = "vues/11_Risques.py"
ENTRETIENS = "vues/4_Entretiens.py"
BRAIN = "vues/5_Brainteasers.py"
CALCUL = "vues/6_Calcul_mental.py"
CULTURE = "vues/9_Culture_generale.py"

_P_BRAIN = ("page", BRAIN, ("Brainteasers", "Brainteasers"),
            ("Les entretiens quant et trading testent presque toujours ta logique et tes probabilités.",
             "Quant and trading interviews almost always test your logic and probability skills."))
_P_CALCUL = ("page", CALCUL, ("Calcul mental", "Mental maths"),
             ("Une série par jour : la rapidité de calcul est testée en direct.",
              "One set a day: calculation speed is tested live."))
_P_STRAT = ("page", STRATEGIES, ("Stratégies de trading", "Trading strategies"),
            ("Savoir construire et commenter un payoff (call spread, straddle…) est un classique.",
             "Being able to build and comment on a payoff (call spread, straddle…) is a classic."))
_P_CULTURE = ("page", CULTURE, ("Culture générale", "General knowledge"),
              ("On te demandera ce que tu penses des marchés en ce moment.",
               "You will be asked what you think of the markets right now."))
_P_RISQUES = ("page", RISQUES, ("Risques : calculateurs", "Risk: calculators"),
              ("Les calculs de VaR, de perte attendue et de ratios reviennent souvent en entretien risque.",
               "VaR, expected loss and capital ratio calculations come up often in risk interviews."))
_P_ENTRETIENS = ("page", ENTRETIENS, ("Questions d'entretien", "Interview questions"),
                 ("Entraîne-toi à voix haute sur les questions de ton métier (déjà filtrées pour toi).",
                  "Practise out loud on the questions for your role (already filtered for you)."))

# Index dans contenu.entretiens.METIERS : 0 Tous, 1 Sales, 2 Trading, 3 Structuration, 4 Quant, 5 Asset management
# Index dans contenu.entretiens.THEMES : 0 Comportemental, 1 Dérivés, 2 Options, 3 Stratégies d'options,
# 4 Volatilité et grecques, 5 Taux, 6 Produits structurés, 7 Marchés et macro, 8 Risque, 9 Gestion d'actifs, 10 Quant
PROFILS = {
    "quant": {
        "nom": ("Recherche quantitative (quant)", "Quantitative research (quant)"),
        "resume": ("Modèles de pricing, calcul stochastique, statistiques et code. On laisse de côté le descriptif "
                   "des marchés pour aller droit aux modèles.",
                   "Pricing models, stochastic calculus, statistics and coding. We skip the descriptive market "
                   "material and go straight to the models."),
        "etapes": [
            ("cours", "quant", ["qt-c1", "qt-c2", "qt-c3", "qt-c4", "qt-c5", "qt-c6", "qt-c7"]),
            ("cours", "options", ["opt-c2", "opt-c3", "opt-c4", "opt-c5", "opt-c6"]),
            _P_BRAIN,
            ("cours", "derives", ["der-c2"]),
            ("cours", "taux", ["taux-c3", "taux-c4", "taux-c6"]),
            ("cours", "structures", ["str-c5"]),
            ("cours", "risque", ["risk-c1", "risk-c2", "risk-c3", "risk-c4"]),
            ("cours", "ml", ["ml-c2", "ml-c3", "ml-c4", "ml-c5", "ml-c6", "ml-c7"]),
            _P_CALCUL, _P_ENTRETIENS,
        ],
        "metier": 4, "themes": [10, 2, 4, 1],
    },
    "sales_structures": {
        "nom": ("Sales produits structurés", "Structured products sales"),
        "resume": ("Comprendre, présenter et vendre des produits structurés : autocalls, capital garanti, "
                   "reverse convertibles, et les options qui les composent.",
                   "Understanding, presenting and selling structured products: autocalls, capital protected "
                   "notes, reverse convertibles, and the options inside them."),
        "etapes": [
            ("cours", "options", ["opt-c1", "opt-c2", "opt-c4", "opt-c5", "opt-c6"]),
            ("cours", "structures", ["str-c1", "str-c2", "str-c3", "str-c4", "str-c6", "str-c5", "str-c7"]),
            ("cours", "taux", ["taux-c1", "taux-c2", "taux-c4", "taux-c7"]),
            _P_STRAT,
            ("cours", "macro", ["mac-c2", "mac-c3", "mac-c5"]),
            ("cours", "marches", ["mar-c1", "mar-c2"]),
            _P_CULTURE, _P_ENTRETIENS,
        ],
        "metier": 1, "themes": [6, 2, 4, 7, 0],
    },
    "structuration": {
        "nom": ("Structuration", "Structuring"),
        "resume": ("Concevoir des produits structurés et les pricer : options, exotiques, volatilité, "
                   "taux et un peu de modélisation.",
                   "Designing and pricing structured products: options, exotics, volatility, rates and some "
                   "modelling."),
        "etapes": [
            ("cours", "options", ["opt-c1", "opt-c2", "opt-c3", "opt-c4", "opt-c5", "opt-c6", "opt-c8", "opt-c9"]),
            ("cours", "structures", ["str-c1", "str-c2", "str-c3", "str-c4", "str-c6", "str-c5", "str-c7"]),
            ("cours", "taux", ["taux-c4", "taux-c6", "taux-c7"]),
            ("cours", "quant", ["qt-c2", "qt-c4", "qt-c5"]),
            _P_STRAT, _P_BRAIN, _P_ENTRETIENS,
        ],
        "metier": 3, "themes": [6, 2, 4, 10, 3],
    },
    "trading": {
        "nom": ("Trading (dérivés et volatilité)", "Trading (derivatives and volatility)"),
        "resume": ("Options, grecques, couverture et volatilité, avec ce qu'il faut de macro pour réagir "
                   "aux annonces.",
                   "Options, Greeks, hedging and volatility, with enough macro to react to announcements."),
        "etapes": [
            ("cours", "options", ["opt-c1", "opt-c2", "opt-c3", "opt-c4", "opt-c5", "opt-c6", "opt-c7", "opt-c8", "opt-c9"]),
            _P_STRAT,
            ("cours", "derives", ["der-c1", "der-c2", "der-c3", "der-c4"]),
            ("cours", "risque", ["risk-c1", "risk-c2", "risk-c4"]),
            ("cours", "macro", ["mac-c3", "mac-c5"]),
            ("cours", "taux", ["taux-c3", "taux-c6"]),
            ("cours", "quant", ["qt-c2", "qt-c7"]),
            _P_BRAIN, _P_CALCUL, _P_ENTRETIENS,
        ],
        "metier": 2, "themes": [2, 3, 4, 1, 7],
    },
    "market_making": {
        "nom": ("Market making / trading pour compte propre", "Market making / proprietary trading"),
        "resume": ("Calcul mental rapide, probabilités, paris et options : ce que testent les market makers "
                   "(Jane Street, Optiver, IMC…).",
                   "Fast mental maths, probability, betting games and options: what market makers test "
                   "(Jane Street, Optiver, IMC…)."),
        "etapes": [
            _P_CALCUL, _P_BRAIN,
            ("cours", "quant", ["qt-c1"]),
            ("cours", "options", ["opt-c1", "opt-c2", "opt-c4", "opt-c5", "opt-c6", "opt-c9"]),
            _P_STRAT,
            ("cours", "derives", ["der-c2", "der-c3"]),
            _P_ENTRETIENS,
        ],
        "metier": 2, "themes": [10, 2, 3, 4],
    },
    "sales": {
        "nom": ("Sales (actions, taux, change)", "Sales (equities, rates, FX)"),
        "resume": ("Connaître les produits, suivre l'actualité, pitcher une idée à un client.",
                   "Knowing the products, following the news, pitching an idea to a client."),
        "etapes": [
            ("cours", "marches", ["mar-c1", "mar-c2", "mar-c3", "mar-c4", "mar-c5", "mar-c6"]),
            ("cours", "macro", ["mac-c1", "mac-c2", "mac-c3", "mac-c4", "mac-c5"]),
            ("cours", "taux", ["taux-c1", "taux-c2", "taux-c3", "taux-c4", "taux-c5"]),
            ("cours", "actions", ["eq-c1", "eq-c3", "eq-c7", "eq-c8", "eq-c9"]),
            ("cours", "options", ["opt-c1", "opt-c6"]),
            _P_CULTURE, _P_ENTRETIENS,
        ],
        "metier": 1, "themes": [7, 0, 5, 1],
    },
    "asset_management": {
        "nom": ("Gestion d'actifs", "Asset management"),
        "resume": ("Valoriser des actions, construire un portefeuille, lire la macro et mesurer la performance.",
                   "Valuing equities, building a portfolio, reading macro and measuring performance."),
        "etapes": [
            ("cours", "actions", ["eq-c1", "eq-c2", "eq-c3", "eq-c4", "eq-c5", "eq-c6", "eq-c7", "eq-c9"]),
            ("cours", "macro", ["mac-c1", "mac-c2", "mac-c3", "mac-c6", "mac-c7"]),
            ("cours", "taux", ["taux-c1", "taux-c2", "taux-c3", "taux-c4", "taux-c7"]),
            ("cours", "risque", ["risk-c1", "risk-c2", "risk-c3", "risk-c7"]),
            ("cours", "ml", ["ml-c1", "ml-c5"]),
            _P_CULTURE, _P_ENTRETIENS,
        ],
        "metier": 5, "themes": [9, 7, 5, 0],
    },
    "risque": {
        "nom": ("Risques (marché, crédit, réglementation)", "Risk (market, credit, regulation)"),
        "resume": ("VaR, risque de crédit, liquidité, capital réglementaire et modèles de volatilité.",
                   "VaR, credit risk, liquidity, regulatory capital and volatility models."),
        "etapes": [
            ("cours", "gestion_risques", ["gr-c1", "gr-c2", "gr-c3", "gr-c4", "gr-c5", "gr-c6", "gr-c7", "gr-c8"]),
            ("cours", "risque", ["risk-c1", "risk-c2", "risk-c3", "risk-c4", "risk-c5", "risk-c6"]),
            _P_RISQUES,
            ("cours", "taux", ["taux-c3", "taux-c7"]),
            ("cours", "derives", ["der-c6"]),
            ("cours", "options", ["opt-c5"]),
            ("cours", "quant", ["qt-c6", "qt-c7"]),
            _P_ENTRETIENS,
        ],
        "metier": 0, "themes": [8, 5, 4, 0],
    },
    "ib": {
        "nom": ("Banque d'affaires (M&A, ECM, DCM)", "Investment banking (M&A, ECM, DCM)"),
        "resume": ("Lire des comptes, valoriser une entreprise (multiples, DCF) et suivre les deals. "
                   "L'app ne couvre pas encore la modélisation LBO.",
                   "Reading accounts, valuing a company (multiples, DCF) and following deals. "
                   "The app does not cover LBO modelling yet."),
        "etapes": [
            ("cours", "actions", ["eq-c1", "eq-c2", "eq-c3", "eq-c4", "eq-c9"]),
            ("cours", "taux", ["taux-c1", "taux-c2", "taux-c7"]),
            ("cours", "macro", ["mac-c1", "mac-c2", "mac-c7"]),
            ("cours", "marches", ["mar-c1"]),
            _P_CULTURE, _P_CALCUL, _P_ENTRETIENS,
        ],
        "metier": 0, "themes": [0, 7],
    },
    "commodities": {
        "nom": ("Matières premières", "Commodities"),
        "resume": ("Courbes de futures, spreads, couverture et ce qui fait bouger les prix de l'énergie et des métaux.",
                   "Futures curves, spreads, hedging and what moves energy and metals prices."),
        "etapes": [
            ("cours", "commodities", ["com-c1", "com-c2", "com-c3", "com-c4", "com-c5", "com-c6", "com-c7"]),
            ("cours", "derives", ["der-c1", "der-c2", "der-c3"]),
            ("cours", "options", ["opt-c1", "opt-c4", "opt-c5"]),
            ("cours", "macro", ["mac-c1", "mac-c4", "mac-c6"]),
            _P_CULTURE, _P_ENTRETIENS,
        ],
        "metier": 2, "themes": [1, 7, 2],
    },
}

# Mots-clés pour reconnaître le poste dans la phrase de l'utilisateur, du plus précis au plus général
_DETECTION = [
    ("sales_structures", [r"(sales|vente|vendeur|commercial).*(structur|exoti|autocall)",
                          r"(structur|exoti|autocall).*(sales|vente|vendeur|commercial)"]),
    ("structuration", [r"structur", r"exotique", r"autocall"]),
    ("market_making", [r"market.?mak", r"prop(rietary)?\b", r"compte propre", r"jane street", r"optiver", r"\bimc\b",
                       r"flow traders", r"citadel securities", r"\bsig\b", r"susquehanna", r"\bhrt\b", r"hudson river"]),
    ("quant", [r"\bquant", r"quantitati", r"mod[ée]li", r"stochasti", r"pricing model", r"strat[ée]giste quant"]),
    ("risque", [r"risk", r"risque", r"r[ée]glementa", r"\balm\b", r"validation de mod"]),
    ("commodities", [r"commodit", r"mati[èe]res? premi[èe]res?", r"[ée]nergie", r"energy", r"p[ée]trole", r"\boil\b"]),
    ("ib", [r"\bm&a\b", r"\bm ?and ?a\b", r"fusion", r"acquisition", r"corporate finance", r"banque d'affaires",
            r"investment banking", r"\bibd?\b", r"\becm\b", r"\bdcm\b", r"\blbo\b", r"private equity", r"capital.investissement",
            r"conseil (m&a|en fusions|financier)"]),
    ("asset_management", [r"asset management", r"gestion d'actifs", r"gestion de portefeuille", r"portfolio",
                          r"g[ée]rant", r"\bam\b", r"buy.?side", r"fund manag", r"analyste actions", r"equity research"]),
    ("trading", [r"trad", r"d[ée]riv[ée]", r"volatilit", r"\bvol\b", r"options?"]),
    ("sales", [r"sales", r"vente", r"vendeur", r"commercial"]),
]

# Conseils propres à quelques employeurs connus (motif, (conseil FR, conseil EN))
ENTREPRISES = [
    ("JP Morgan", r"j\.?\s?p\.?\s?morgan|jpm|chase",
     ("Plus grande banque américaine. Pour un poste quant, attends-toi à des probabilités, du calcul stochastique "
      "et du code (Python, parfois C++). En markets, prépare un avis argumenté sur l'actualité.",
      "Largest US bank. For a quant role, expect probability, stochastic calculus and coding questions "
      "(Python, sometimes C++). For markets roles, prepare a well-argued view on current news.")),
    ("Société Générale", r"soci[ée]t[ée] g[ée]n[ée]rale|\bsocgen\b|\bsg\b|sg cib",
     ("Reconnue de longue date sur les dérivés actions et les produits structurés : maîtrise autocalls, reverse "
      "convertibles, et la façon dont la banque couvre ces produits (grecques, sensibilité à la volatilité et aux "
      "dividendes).",
      "Long-standing leader in equity derivatives and structured products: master autocalls, reverse convertibles, "
      "and how the bank hedges them (Greeks, sensitivity to volatility and dividends).")),
    ("BNP Paribas", r"bnp",
     ("Première banque de la zone euro, très présente sur les dérivés actions, le change et les taux. "
      "Prépare des questions sur les grecques et l'actualité macro européenne.",
      "Largest euro-area bank, strong in equity derivatives, FX and rates. Prepare questions on Greeks and "
      "European macro news.")),
    ("Natixis", r"natixis",
     ("Reconnue sur les dérivés actions et les produits structurés : révise les autocalls et les options exotiques.",
      "Known for equity derivatives and structured products: revise autocalls and exotic options.")),
    ("Crédit Agricole CIB", r"cr[ée]dit agricole|ca.?cib",
     ("Points forts : financements, taux, crédit et marchés de dette. Révise bien la courbe des taux et le risque de crédit.",
      "Strengths: financing, rates, credit and debt markets. Revise the yield curve and credit risk well.")),
    ("Goldman Sachs", r"goldman",
     ("Entretiens techniques exigeants et nombreux tours : sois précis sur les bases et suis l'actualité des marchés.",
      "Demanding technical interviews with many rounds: be precise on the basics and follow market news.")),
    ("Morgan Stanley", r"morgan stanley",
     ("Entretiens techniques et questions de marché ; prépare aussi des exemples comportementaux structurés.",
      "Technical and market questions; also prepare structured behavioural examples.")),
    ("Market makers", r"jane street|optiver|\bimc\b|flow traders|citadel securities|susquehanna|\bsig\b",
     ("Tests en ligne chronométrés de calcul mental, puis probabilités, jeux de paris et estimations à voix haute.",
      "Timed online mental maths tests, then probability, betting games and estimation out loud.")),
    ("Amundi", r"amundi",
     ("Premier gestionnaire d'actifs européen : prépare une vision des marchés et une idée d'investissement argumentée.",
      "Europe's largest asset manager: prepare a market view and a well-argued investment idea.")),
    ("BlackRock", r"blackrock",
     ("Plus grand gestionnaire d'actifs au monde, très présent sur les ETF (iShares) : connais leur fonctionnement.",
      "World's largest asset manager, big in ETFs (iShares): know how they work.")),
    ("Conseil M&A", r"rothschild|lazard|perella|evercore|centerview",
     ("Banques conseil M&A : questions de valorisation (multiples, DCF) et sur des opérations récentes qu'elles ont conseillées.",
      "M&A advisory banks: valuation questions (multiples, DCF) and on recent deals they advised.")),
]


def detecter(texte):
    """Renvoie l'identifiant du profil reconnu dans la phrase (ou None)."""
    texte = (texte or "").lower()
    for profil, motifs in _DETECTION:
        if any(re.search(m, texte) for m in motifs):
            return profil
    return None


def entreprise(texte):
    """Renvoie (nom, conseil) de l'employeur cité dans la phrase, ou None."""
    texte = (texte or "").lower()
    for nom, motif, conseil in ENTREPRISES:
        if re.search(motif, texte):
            return nom, conseil
    return None


def actif(data):
    """Le parcours enregistré dans la progression (ou None)."""
    p = data.get("parcours")
    return p if p and p.get("profil") in PROFILS else None


def chapitres_cles(profil_id):
    """module_id -> chapitres utiles pour ce profil."""
    return {e[1]: e[2] for e in PROFILS[profil_id]["etapes"] if e[0] == "cours"}


def pages(profil_id):
    """Pages d'entraînement du profil."""
    return [e[1] for e in PROFILS[profil_id]["etapes"] if e[0] == "page"]
