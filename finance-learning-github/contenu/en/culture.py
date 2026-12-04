"""General knowledge for interviews: market caps, central banks, indices, institutions.

⚠️ This data changes: market caps (every day), leaders (with each appointment).
Keep it in line with contenu/culture.py (same figures, same order) and update DATE_MAJ.
Market caps in billions of dollars ($bn), rounded, taken from companiesmarketcap.com.
"""

LANG = "en"
DATE_MAJ = "25 November 2026"
UE = "European Union"  # excluded from the quiz (it is not a country)

SOURCES = [
    ("Market capitalisations", "https://companiesmarketcap.com/"),
    ("Fed: Kevin Warsh chair since 22 May 2026", "https://www.cbsnews.com/news/kevin-warsh-sworn-in-federal-reserve-chair/"),
    ("ECB: Christine Lagarde to step down early on 7 February 2027", "https://www.cnbc.com/2026/10/29/lagarde-ecb-stand-down.html"),
    ("Banque de France: Emmanuel Moulin governor since 2 June 2026",
     "https://www.banque-france.fr/fr/communiques-de-presse/emmanuel-moulin-est-nomme-gouverneur-de-la-banque-de-france"),
    ("Bank of Korea: Hyun Song Shin governor since 21 April 2026", "https://www.bis.org/press/p260416a.htm"),
    ("Bank Indonesia: Destry Damayanti governor since September 2026",
     "https://www.thejakartapost.com/business/2026/09/01/legislature-confirms-destry-as-new-central-bank-chief"),
    ("Central bank governors (BIS chairs, May 2026)", "https://www.bis.org/press/p260512.htm"),
]

# ------------------------------------------------------------------ Market capitalisations
# (rank, company, country, market cap in $bn, sector)
MONDE = [
    (1, "Apple", "United States", 5029, "Technology"),
    (2, "Microsoft", "United States", 3553, "Technology"),
    (3, "Nvidia", "United States", 3440, "Semiconductors"),
    (4, "Alphabet (Google)", "United States", 3227, "Technology"),
    (5, "Amazon", "United States", 2560, "E-commerce, cloud"),
    (6, "Saudi Aramco", "Saudi Arabia", 1693, "Oil"),
    (7, "TSMC", "Taiwan", 1688, "Semiconductors"),
    (8, "SpaceX", "United States", 1580, "Space (unlisted)"),
    (9, "Meta Platforms", "United States", 1471, "Social media"),
    (10, "Tesla", "United States", 1435, "Automotive"),
    (11, "Broadcom", "United States", 1349, "Semiconductors"),
    (12, "Berkshire Hathaway", "United States", 1227, "Holding company, insurance"),
    (13, "Eli Lilly", "United States", 1226, "Pharmaceuticals"),
    (14, "Anthropic", "United States", 1059, "AI (unlisted)"),
    (15, "Walmart", "United States", 1046, "Retail"),
]

# By region: list of (country, [(company, $bn), ...]) – top 5 for each country
PAR_ZONE = {
    "North America": [
        ("United States", [("Apple", 5029), ("Microsoft", 3553), ("Nvidia", 3440), ("Alphabet", 3227), ("Amazon", 2560)]),
        ("Canada", [("Royal Bank of Canada", 258), ("Toronto-Dominion Bank", 187), ("Shopify", 161),
                    ("Bank of Montreal", 109), ("Enbridge", 104)]),
    ],
    "Europe": [
        ("European Union", [("ASML (Netherlands)", 478), ("L'Oréal (France)", 258), ("SAP (Germany)", 240),
                            ("LVMH (France)", 211), ("Siemens (Germany)", 207)]),
        ("France", [("L'Oréal", 258), ("LVMH", 211), ("TotalEnergies", 187), ("Hermès", 143), ("Schneider Electric", 139)]),
        ("Germany", [("SAP", 240), ("Siemens", 208), ("Allianz", 186), ("Deutsche Telekom", 141), ("Siemens Energy", 104)]),
        ("United Kingdom", [("AstraZeneca", 284), ("HSBC", 272), ("Shell", 264), ("Linde", 239), ("Arm Holdings", 158)]),
        ("Switzerland", [("Roche", 395), ("Novartis", 291), ("Nestlé", 270), ("Chubb", 146), ("ABB", 138)]),
        ("Netherlands", [("ASML", 478), ("Airbus", 165), ("Prosus", 140), ("ING", 82), ("Argenx", 60)]),
    ],
    "Asia": [
        ("China", [("China Construction Bank", 494), ("Agricultural Bank of China", 418), ("Tencent", 378),
                   ("Bank of China", 363), ("CXMT", 357)]),
        ("Japan", [("Toyota", 249), ("Mitsubishi UFJ Financial", 215), ("Fast Retailing", 166), ("Sony", 164), ("Recruit", 148)]),
        ("Taiwan", [("TSMC", 1691), ("MediaTek", 175), ("Foxconn", 87), ("Delta Electronics", 82), ("ASE Group", 60)]),
        ("South Korea", [("Samsung", 826), ("SK Hynix", 539), ("SK Square", 62), ("LG Energy Solution", 54), ("Hyundai", 53)]),
        ("India", [("Reliance Industries", 202), ("HDFC Bank", 145), ("Bharti Airtel", 143), ("Jio Platforms", 140), ("ICICI Bank", 130)]),
        ("Hong Kong", [("AIA", 96), ("Bank of China (Hong Kong)", 61), ("HKEX", 56), ("Swire Pacific", 49), ("Jardine Matheson", 43)]),
    ],
    "Middle East": [
        ("Saudi Arabia", [("Saudi Aramco", 1693), ("Al Rajhi Bank", 97), ("Saudi National Bank", 58), ("Ma'aden", 57),
                          ("Saudi Telecom", 54)]),
        ("Israel", [("Teva", 46), ("Bank Leumi", 31), ("Elbit Systems", 30), ("Bank Hapoalim", 27), ("Check Point", 16)]),
    ],
    "Latin America": [
        ("Brazil", [("Petrobras", 103), ("Itaú Unibanco", 74), ("Nu Holdings", 57), ("Ambev", 42), ("Vale", 41)]),
        ("Mexico", [("Grupo México", 75), ("América Movil", 74), ("Walmex", 47), ("FEMSA", 45), ("Banorte", 28)]),
    ],
    "Africa": [
        ("South Africa", [("AngloGold Ashanti", 37), ("Capitec Bank", 30), ("Gold Fields", 28), ("FirstRand", 28),
                          ("Standard Bank", 27)]),
    ],
    "Oceania": [
        ("Australia", [("Commonwealth Bank", 187), ("BHP", 172), ("Westpac", 80), ("ANZ", 77), ("National Australia Bank", 75)]),
    ],
}

# ------------------------------------------------------------------ Central banks
# (continent, country/area, institution, head, title, since, inflation target, worth knowing)
BANQUES_CENTRALES = [
    ("North America", "United States", "Federal Reserve (Fed)", "Kevin Warsh", "Chair", "May 2026", "2%",
     "Dual mandate: employment and price stability. Decisions taken by the FOMC (8 meetings a year). Succeeded Jerome Powell."),
    ("North America", "Canada", "Bank of Canada", "Tiff Macklem", "Governor", "2020", "2% (1-3% range)",
     "Policy rate at 2.25% in September 2026."),
    ("North America", "Mexico", "Banco de México (Banxico)", "Victoria Rodríguez Ceja", "Governor", "2022", "3% (± 1 point)",
     "First woman to head Banxico."),
    ("Europe", "Euro area", "European Central Bank (ECB)", "Christine Lagarde", "President", "2019", "2% (symmetric)",
     "Early departure announced for 7 February 2027; names mentioned: Pablo Hernández de Cos and Klaas Knot. Based in Frankfurt."),
    ("Europe", "France", "Banque de France", "Emmanuel Moulin", "Governor", "June 2026", "— (member of the Eurosystem)",
     "Succeeded François Villeroy de Galhau. Sits on the ECB Governing Council."),
    ("Europe", "United Kingdom", "Bank of England (BoE)", "Andrew Bailey", "Governor", "2020", "2%",
     "Term until March 2028. Decisions taken by the Monetary Policy Committee (MPC)."),
    ("Europe", "Switzerland", "Swiss National Bank (SNB)", "Martin Schlegel", "Chairman of the Governing Board", "October 2024",
     "Below 2%", "Intervenes in FX markets to limit the franc's appreciation."),
    ("Europe", "Russia", "Bank of Russia", "Elvira Nabiullina", "Governor", "2013", "4%",
     "Term until June 2027."),
    ("Europe", "Turkey", "Central Bank of the Republic of Türkiye", "Fatih Karahan", "Governor", "February 2024", "5% (official target)",
     "Inflation still very high: about 31% at the end of 2025."),
    ("Asia", "China", "People's Bank of China (PBoC)", "Pan Gongsheng", "Governor", "2023", "— (annual government target)",
     "Policy described as \"moderately accommodative\"."),
    ("Asia", "Japan", "Bank of Japan (BoJ)", "Kazuo Ueda", "Governor", "2023", "2%",
     "Ended negative rates and yield curve control."),
    ("Asia", "India", "Reserve Bank of India (RBI)", "Sanjay Malhotra", "Governor", "December 2024", "4% (± 2 points)",
     "Succeeded Shaktikanta Das."),
    ("Asia", "South Korea", "Bank of Korea", "Hyun Song Shin", "Governor", "April 2026", "2%",
     "Former economic adviser at the BIS; term until 2030."),
    ("Asia", "Indonesia", "Bank Indonesia", "Destry Damayanti", "Governor", "September 2026", "2.5% (± 1 point)",
     "Succeeded Perry Warjiyo, who resigned in July 2026."),
    ("Latin America", "Brazil", "Banco Central do Brasil", "Gabriel Galípolo", "Governor", "2025", "3%",
     "Policy rate: the Selic."),
    ("Africa", "South Africa", "South African Reserve Bank (SARB)", "Lesetja Kganyago", "Governor", "2014", "3%",
     "The longest-serving governor among the major emerging markets."),
    ("Africa", "Nigeria", "Central Bank of Nigeria", "Olayemi Cardoso", "Governor", "2023", "—",
     "Unified the naira's exchange rates."),
    ("Africa", "Egypt", "Central Bank of Egypt", "Hassan Abdalla", "Governor", "2022", "—", ""),
    ("Africa", "Morocco", "Bank Al-Maghrib", "Abdellatif Jouahri", "Wali (governor)", "2003", "—",
     "More than 20 years at the head of the central bank."),
    ("Oceania", "Australia", "Reserve Bank of Australia (RBA)", "Michele Bullock", "Governor", "2023", "2-3%",
     "First woman to head the RBA."),
    ("Oceania", "New Zealand", "Reserve Bank of New Zealand", "Anna Breman", "Governor", "December 2025", "1-3% (midpoint: 2%)",
     "Former First Deputy Governor of the Riksbank (Sweden)."),
]

# ------------------------------------------------------------------ International institutions
INSTITUTIONS = [
    ("IMF (International Monetary Fund)", "Washington", "Kristalina Georgieva",
     "Lends to countries with balance-of-payments problems, monitors the world economy."),
    ("World Bank", "Washington", "Ajay Banga", "Finances development in emerging and developing countries."),
    ("BIS (Bank for International Settlements)", "Basel", "Pablo Hernández de Cos (General Manager)",
     "\"The central banks' bank\"; hosts the Basel Committee (prudential rules for banks)."),
]

# ------------------------------------------------------------------ Stock indices (stable facts)
INDICES = [
    ("United States", "S&P 500", "500 large US companies, market-cap weighted"),
    ("United States", "Dow Jones Industrial Average", "30 stocks, price-weighted (historical method)"),
    ("United States", "Nasdaq-100", "100 largest non-financial Nasdaq stocks, very tech-heavy"),
    ("United States", "VIX", "30-day implied volatility index of the S&P 500"),
    ("Euro area", "Euro Stoxx 50", "50 large euro area stocks"),
    ("France", "CAC 40", "40 stocks, Euronext Paris"),
    ("Germany", "DAX", "40 stocks (30 before 2021), Frankfurt; a total return index (dividends reinvested)"),
    ("United Kingdom", "FTSE 100", "100 largest companies on the London Stock Exchange"),
    ("Switzerland", "SMI", "20 largest Swiss stocks"),
    ("Spain", "IBEX 35", "35 stocks, Madrid"),
    ("Italy", "FTSE MIB", "40 stocks, Milan"),
    ("Japan", "Nikkei 225", "225 stocks, price-weighted"),
    ("Japan", "TOPIX", "Broad Japanese market, market-cap weighted"),
    ("China", "CSI 300", "300 large stocks from Shanghai and Shenzhen"),
    ("Hong Kong", "Hang Seng", "Main stocks listed in Hong Kong"),
    ("India", "Nifty 50 / Sensex", "50 stocks (NSE) / 30 stocks (BSE)"),
    ("South Korea", "KOSPI", "All stocks on the Korean main board"),
    ("Australia", "S&P/ASX 200", "200 largest Australian stocks"),
    ("Canada", "S&P/TSX Composite", "Toronto's main index"),
    ("Brazil", "Ibovespa", "São Paulo's main index (B3)"),
    ("South Africa", "JSE Top 40", "40 largest stocks in Johannesburg"),
]

# ------------------------------------------------------------------ Currencies
DEVISES = [
    ("United States", "US dollar", "USD"), ("Euro area", "Euro", "EUR"), ("United Kingdom", "Pound sterling", "GBP"),
    ("Japan", "Yen", "JPY"), ("Switzerland", "Swiss franc", "CHF"), ("China", "Yuan (renminbi)", "CNY"),
    ("Canada", "Canadian dollar", "CAD"), ("Australia", "Australian dollar", "AUD"), ("New Zealand", "New Zealand dollar", "NZD"),
    ("India", "Indian rupee", "INR"), ("South Korea", "Won", "KRW"), ("Brazil", "Real", "BRL"), ("Mexico", "Mexican peso", "MXN"),
    ("South Africa", "Rand", "ZAR"), ("Turkey", "Turkish lira", "TRY"), ("Russia", "Rouble", "RUB"), ("Sweden", "Swedish krona", "SEK"),
    ("Norway", "Norwegian krone", "NOK"), ("Saudi Arabia", "Riyal", "SAR"), ("Morocco", "Dirham", "MAD"),
]
