"""Les grands types d'établissements de la finance, présentés sur la page d'accueil (FR / EN)."""

# (nom FR, nom EN, texte FR, texte EN) : texte = ce que c'est, comment ils gagnent de l'argent, postes juniors, exemples
ACTEURS = [
    ("Banque d'investissement (BFI / CIB)", "Investment bank (CIB)",
     """**Ce que c'est** : la branche d'une banque qui sert les grandes entreprises, les États et les investisseurs
institutionnels. C'est le cœur du **sell side** : elle vend des services et des produits.

**Ses métiers** :
- *Banque d'affaires* : conseil en fusions-acquisitions (M&A), introductions en bourse (ECM), émissions d'obligations (DCM) ;
- *Marchés* (salle des marchés) : sales, trading, structuration, recherche ;
- *Financements* : prêts aux entreprises, financements de projets, d'acquisitions (LBO).

**Comment elle gagne de l'argent** : commissions de conseil, marges sur les produits vendus, écart achat-vente (spread)
sur les marchés, intérêts des prêts.

**Exemples** : JP Morgan, Goldman Sachs, Morgan Stanley, BNP Paribas CIB, Société Générale CIB, Natixis CIB, CA-CIB.""",
     """**What it is**: the part of a bank that serves large companies, governments and institutional investors. It is the
heart of the **sell side**: it sells services and products.

**Its businesses**:
- *Investment banking*: M&A advisory, IPOs and equity issues (ECM), bond issues (DCM);
- *Markets* (trading floor): sales, trading, structuring, research;
- *Financing*: corporate loans, project finance, acquisition finance (LBO).

**How it makes money**: advisory fees, margins on products sold, bid-ask spreads in markets, interest on loans.

**Examples**: JP Morgan, Goldman Sachs, Morgan Stanley, BNP Paribas CIB, Société Générale CIB, Natixis CIB, CA-CIB."""),

    ("Boutique de conseil M&A", "M&A advisory boutique",
     """**Ce que c'est** : une banque d'affaires spécialisée dans le **conseil** (fusions, acquisitions, restructurations),
sans activité de marchés ni de prêts.

**Comment elle gagne de l'argent** : des honoraires, surtout une commission de succès quand l'opération se conclut.

**Postes juniors** : analyste M&A (modèles de valorisation, présentations aux clients).

**Exemples** : Rothschild & Co, Lazard, Perella Weinberg, Evercore, Centerview.""",
     """**What it is**: an investment bank focused on **advisory** (mergers, acquisitions, restructurings), with no
trading or lending business.

**How it makes money**: fees, mostly a success fee when the deal closes.

**Junior roles**: M&A analyst (valuation models, client presentations).

**Examples**: Rothschild & Co, Lazard, Perella Weinberg, Evercore, Centerview."""),

    ("Société de gestion (asset manager)", "Asset manager",
     """**Ce que c'est** : elle gère l'argent **des autres** (fonds de pension, assureurs, particuliers) via des fonds
(OPCVM, ETF, mandats). C'est le **buy side** : elle achète des titres pour ses clients.

**Deux grands styles** : la gestion *active* (choisir les titres pour battre un indice) et la gestion *passive*
(répliquer un indice, par exemple avec un ETF, à faible coût).

**Comment elle gagne de l'argent** : des frais de gestion, en pourcentage des encours (par exemple 0,1 % par an pour
un ETF, souvent plus de 1 % pour un fonds actif).

**Postes juniors** : analyste/assistant gérant, analyste ESG, risque, quant, sales (« distribution »).

**Exemples** : BlackRock, Vanguard, Amundi, AXA IM, Natixis IM, Carmignac.""",
     """**What it is**: it manages **other people's** money (pension funds, insurers, individuals) through funds
(mutual funds, ETFs, mandates). This is the **buy side**: it buys securities for its clients.

**Two main styles**: *active* management (picking securities to beat an index) and *passive* management (tracking an
index, e.g. with an ETF, at low cost).

**How it makes money**: management fees, as a percentage of assets (e.g. 0.1% a year for an ETF, often over 1% for an
active fund).

**Junior roles**: analyst/assistant portfolio manager, ESG analyst, risk, quant, sales ("distribution").

**Examples**: BlackRock, Vanguard, Amundi, AXA IM, Natixis IM, Carmignac."""),

    ("Hedge fund", "Hedge fund",
     """**Ce que c'est** : un fonds d'investissement réservé aux investisseurs professionnels ou fortunés, beaucoup
plus libre qu'un fonds classique : il peut **vendre à découvert**, utiliser **l'effet de levier** et des dérivés.
Son but est de gagner de l'argent quelle que soit la direction du marché (« rendement absolu »).

**Stratégies courantes** : long/short actions, global macro (paris sur les taux, devises, matières premières),
arbitrage (de convertibles, de fusions, de valeur relative), stratégies quantitatives et systématiques.

**Comment il gagne de l'argent** : des frais de gestion et une **commission de performance** (le modèle historique
« 2 and 20 » : 2 % des encours et 20 % des gains).

**Postes juniors** : analyste, quant researcher, développeur, risque.

**Exemples** : Citadel, Millennium, Bridgewater, Point72, Man Group, CFM (Paris).""",
     """**What it is**: an investment fund for professional or wealthy investors, far less constrained than a regular
fund: it can **short sell**, use **leverage** and derivatives. Its goal is to make money whichever way the market goes
("absolute return").

**Common strategies**: long/short equity, global macro (bets on rates, currencies, commodities), arbitrage (convertible,
merger, relative value), quantitative and systematic strategies.

**How it makes money**: management fees plus a **performance fee** (the historical "2 and 20" model: 2% of assets and
20% of gains).

**Junior roles**: analyst, quant researcher, developer, risk.

**Examples**: Citadel, Millennium, Bridgewater, Point72, Man Group, CFM (Paris)."""),

    ("Prop trading / market maker", "Prop trading firm / market maker",
     """**Ce que c'est** : une société qui trade **uniquement son propre argent**, sans clients. La plupart font du
**market making** : elles affichent en permanence un prix d'achat et un prix de vente sur des milliers de produits
(actions, ETF, options, futures) et gagnent l'écart entre les deux, sur d'énormes volumes. C'est très technologique et
souvent automatisé.

**Comment elles gagnent de l'argent** : le spread achat-vente et la bonne gestion de leurs risques, pas des frais.

**Postes juniors** : trader, quant researcher, développeur. Les entretiens testent le calcul mental, les probabilités
et les paris.

**Exemples** : Jane Street, Optiver, IMC, Flow Traders, Hudson River Trading, Jump Trading, Citadel Securities.

*Attention* : rien à voir avec les « prop firms » en ligne qui vendent des « challenges » payants aux particuliers.""",
     """**What it is**: a firm that trades **only its own money**, with no clients. Most do **market making**: they
constantly quote a buy price and a sell price on thousands of products (stocks, ETFs, options, futures) and earn the
gap between them, on huge volumes. It is highly technological and often automated.

**How they make money**: the bid-ask spread and good risk management, not fees.

**Junior roles**: trader, quant researcher, developer. Interviews test mental maths, probability and betting games.

**Examples**: Jane Street, Optiver, IMC, Flow Traders, Hudson River Trading, Jump Trading, Citadel Securities.

*Note*: nothing to do with online "prop firms" that sell paid "challenges" to retail traders."""),

    ("Private equity (capital-investissement)", "Private equity",
     """**Ce que c'est** : un fonds qui **rachète des entreprises non cotées** (ou les retire de la bourse), souvent
avec beaucoup de dette (un **LBO**), les améliore pendant 4 à 7 ans puis les revend. Le *venture capital* fait la même
chose avec des startups, en prenant des participations minoritaires.

**Comment il gagne de l'argent** : des frais de gestion et surtout le **carried interest**, une part des plus-values
à la revente. L'argent vient d'investisseurs (les *LPs*) : fonds de pension, assureurs, fonds souverains.

**Postes juniors** : analyste/associate en investissement (analyse des sociétés, modèles LBO, due diligence).

**Exemples** : Ardian, Eurazeo, PAI Partners, Tikehau, KKR, Blackstone.""",
     """**What it is**: a fund that **buys private companies** (or takes listed ones private), often with a lot of debt
(an **LBO**), improves them over 4 to 7 years and then sells them. *Venture capital* does the same with start-ups,
taking minority stakes.

**How it makes money**: management fees and above all **carried interest**, a share of the gains on exit. The money
comes from investors (*LPs*): pension funds, insurers, sovereign funds.

**Junior roles**: investment analyst/associate (company analysis, LBO models, due diligence).

**Examples**: Ardian, Eurazeo, PAI Partners, Tikehau, KKR, Blackstone."""),

    ("Investisseurs institutionnels", "Institutional investors",
     """**Ce que c'est** : les grands détenteurs d'argent à long terme : **assureurs**, **fonds de pension**,
**fonds souverains** (Norvège, Singapour…). Ils investissent eux-mêmes ou confient leur argent aux sociétés de gestion,
hedge funds et fonds de private equity : ce sont les clients des autres acteurs.

**Exemples** : AXA, Allianz, CDC (Caisse des dépôts), Norges Bank Investment Management, GIC, CalPERS.""",
     """**What they are**: the large long-term holders of money: **insurers**, **pension funds**, **sovereign wealth
funds** (Norway, Singapore…). They invest directly or hand their money to asset managers, hedge funds and private
equity funds: they are the other players' clients.

**Examples**: AXA, Allianz, CDC (Caisse des dépôts), Norges Bank Investment Management, GIC, CalPERS."""),

    ("Infrastructures et régulateurs", "Market infrastructure and regulators",
     """**Infrastructures** : les **bourses** (Euronext, LSEG, CME) où s'échangent les titres, les **chambres de
compensation** (LCH, Eurex Clearing) qui garantissent les transactions, et les **dépositaires** qui conservent les titres.

**Régulateurs et superviseurs** : les **banques centrales** (BCE, Fed) fixent les taux et supervisent les banques ;
en France l'**AMF** surveille les marchés et l'**ACPR** les banques et assureurs.""",
     """**Infrastructure**: **exchanges** (Euronext, LSEG, CME) where securities trade, **clearing houses** (LCH, Eurex
Clearing) that guarantee trades, and **custodians** that hold securities.

**Regulators and supervisors**: **central banks** (ECB, Fed) set rates and supervise banks; in France the **AMF**
oversees markets and the **ACPR** banks and insurers."""),
]
