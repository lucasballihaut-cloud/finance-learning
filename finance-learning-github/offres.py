"""Offres de stage, d'alternance, de VIE et de graduate programs en finance.

Les offres sont lues sur les **interfaces publiques** des sites carrières des employeurs (Workday, Greenhouse,
Oracle, Beesite), puis filtrées et classées ici. Aucun site n'est « aspiré » : on interroge les mêmes adresses
que la page carrières elle-même. Les employeurs sans interface publique sont proposés en liens directs.
"""
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone

import requests

TIMEOUT = 15
HEADERS = {"Accept": "application/json", "User-Agent": "Mozilla/5.0 (finance-learning job board)"}

BANQUE, GESTION, TRADING, PE = "banque", "gestion", "trading", "pe"

# (nom affiché, catégorie, type d'interface, paramètres)
SOURCES = [
    ("JP Morgan", BANQUE, "oracle", ("jpmc", "CX_1001")),
    ("Deutsche Bank", BANQUE, "beesite", ("deutschebank",)),
    ("Barclays", BANQUE, "workday", ("barclays", "wd3", "External_Career_Site_Barclays")),
    ("Santander", BANQUE, "workday", ("santander", "wd3", "SantanderCareers")),
    ("ING", BANQUE, "workday", ("ing", "wd3", "ICSGBLCOR")),
    ("LSEG", BANQUE, "workday", ("lseg", "wd3", "Careers")),
    ("BlackRock", GESTION, "workday", ("blackrock", "wd1", "BlackRock_Professional")),
    ("State Street", GESTION, "workday", ("statestreet", "wd1", "Global")),
    ("Invesco", GESTION, "workday", ("invesco", "wd1", "IVZ")),
    ("Point72", GESTION, "greenhouse", ("point72",)),
    ("Schonfeld", GESTION, "greenhouse", ("schonfeld",)),
    ("Capital Fund Management", GESTION, "greenhouse", ("cfm",)),
    ("Jane Street", TRADING, "greenhouse", ("janestreet",)),
    ("IMC Trading", TRADING, "greenhouse", ("imc",)),
    ("Squarepoint", TRADING, "greenhouse", ("squarepointcapital",)),
    ("DRW", TRADING, "greenhouse", ("drweng",)),
    ("Jump Trading", TRADING, "greenhouse", ("jumptrading",)),
    ("Akuna Capital", TRADING, "greenhouse", ("akunacapital",)),
    ("Flow Traders", TRADING, "greenhouse", ("flowtraders",)),
    ("Tower Research Capital", TRADING, "greenhouse", ("towerresearchcapital",)),
]

# Employeurs sans interface publique exploitable : liens directs vers leurs offres étudiantes
LIENS_DIRECTS = [
    ("BNP Paribas", BANQUE, "https://group.bnpparibas/emploi-carriere/toutes-offres-emploi"),
    ("Société Générale", BANQUE, "https://careers.societegenerale.com/"),
    ("Crédit Agricole CIB", BANQUE, "https://www.ca-cib.fr/carrieres"),
    ("Natixis / BPCE", BANQUE, "https://recrutement.groupebpce.com/"),
    ("Morgan Stanley", BANQUE, "https://www.morganstanley.com/people-opportunities/students-graduates"),
    ("Goldman Sachs", BANQUE, "https://www.goldmansachs.com/careers/students/programs-and-internships"),
    ("Citi", BANQUE, "https://jobs.citi.com/students"),
    ("HSBC", BANQUE, "https://www.hsbc.com/careers/students-and-graduates"),
    ("UBS", BANQUE, "https://www.ubs.com/global/en/careers/early-careers.html"),
    ("Rothschild & Co", BANQUE, "https://www.rothschildandco.com/en/careers/"),
    ("Lazard", BANQUE, "https://www.lazard.com/careers/"),
    ("Amundi", GESTION, "https://jobs.amundi.com/"),
    ("AXA Investment Managers", GESTION, "https://www.axa-im.com/careers"),
    ("Natixis Investment Managers", GESTION, "https://www.im.natixis.com/en-intl/careers"),
    ("Carmignac", GESTION, "https://www.carmignac.com/en/careers"),
    ("Citadel", TRADING, "https://www.citadel.com/careers/open-opportunities/students/"),
    ("Optiver", TRADING, "https://optiver.com/working-at-optiver/career-opportunities/"),
    ("Hudson River Trading", TRADING, "https://www.hudsonrivertrading.com/careers/"),
    ("Ardian", PE, "https://www.ardian.com/join-us"),
    ("Eurazeo", PE, "https://www.eurazeo.com/en/careers"),
    ("Tikehau Capital", PE, "https://www.tikehaucapital.com/en/careers"),
    ("PAI Partners", PE, "https://www.paipartners.com/careers/"),
]

# ---------------------------------------------------------------- classification
CONTRATS = ["stage", "alternance", "vie", "graduate"]
_MOTS = {
    "alternance": [r"alternan", r"apprenti", r"apprenticeship", r"\bwork[- ]study\b", r"contrat de professionnalisation",
                   r"\bdual stud", r"ausbildung"],
    "vie": [r"\bv\.?i\.?e\.?\b", r"volontariat international"],
    "stage": [r"\bintern\b", r"\binterns\b", r"internship", r"\bstage\b", r"stagiaire", r"summer analyst", r"summer associate",
              r"off[- ]cycle", r"\bplacement\b", r"praktik", r"working student", r"werkstudent", r"\bco-?op\b",
              r"summer (program|programme|intern)", r"spring (week|insight)", r"insight (week|program|programme)"],
    "graduate": [r"graduate", r"new grad", r"analyst (development )?program", r"analyst programme", r"campus",
                 r"early careers?", r"entry[- ]level", r"trainee", r"junior analyst"],
}
_EXCLURE = [r"\bvice president\b", r"\bvp\b", r"\bdirector\b", r"\bmanaging director\b", r"\bsenior\b", r"\bhead of\b",
            r"\bexperienced\b", r"\bpostgraduate degree\b"]

METIERS = ["sales_trading", "quant", "ib", "gestion", "risque", "tech", "autre"]
_METIERS = [
    ("quant", [r"\bquant", r"research", r"data scien", r"machine learning", r"\bstrateg(ist|y)\b", r"\bmodel"]),
    ("sales_trading", [r"\btrad(er|ing)\b", r"\bsales\b", r"markets?\b", r"structur", r"derivative", r"\bfixed income\b",
                       r"equities", r"\bfx\b", r"commodit"]),
    ("ib", [r"investment banking", r"\bm&a\b", r"mergers", r"corporate finance", r"capital markets", r"\becm\b", r"\bdcm\b",
            r"leveraged finance", r"coverage", r"advisory", r"private equity"]),
    ("gestion", [r"asset management", r"portfolio", r"investment", r"wealth", r"fund", r"\bbuy[- ]side"]),
    ("risque", [r"\brisk", r"compliance", r"audit", r"control", r"valuation", r"credit"]),
    ("tech", [r"software", r"engineer", r"developer", r"\bit\b", r"technology", r"cyber", r"\bdata\b", r"infrastructure"]),
]


def contrat(titre):
    """Type de contrat déduit du titre (None si ce n'est pas une offre junior)."""
    t = titre.lower()
    if any(re.search(p, t) for p in _EXCLURE) and not re.search(r"intern|stage|apprenti|alternan|summer", t):
        return None
    for c in ("alternance", "vie", "stage", "graduate"):
        if any(re.search(p, t) for p in _MOTS[c]):
            return c
    return None


def metier(titre):
    t = titre.lower()
    for m, pats in _METIERS:
        if any(re.search(p, t) for p in pats):
            return m
    return "autre"


ZONES = ["france", "royaume_uni", "europe", "ameriques", "asie", "moyen_orient_afrique"]
_ZONES = [
    ("france", ["france", "paris", "lyon", "marseille", "lille", "nantes", "toulouse", "bordeaux", "la défense", "la defense"]),
    ("royaume_uni", ["united kingdom", "uk", "london", "londres", "manchester", "glasgow", "edinburgh", "birmingham",
                     "knutsford", "northampton", "belfast", "leeds", "england", "scotland", "wales"]),
    ("europe", ["germany", "deutschland", "frankfurt", "berlin", "munich", "münchen", "hamburg", "wuppertal", "amsterdam",
                "netherlands", "nederland", "brussels", "belgium", "dublin", "ireland", "luxembourg", "geneva", "genève",
                "zurich", "zürich", "switzerland", "madrid", "spain", "españa", "milan", "italy", "lisbon", "portugal",
                "warsaw", "poland", "prague", "budapest", "bucharest", "vienna", "austria", "stockholm", "copenhagen",
                "oslo", "helsinki", "athens", "europe", "emea", "deutschland", "spanien", "polen", "cluj", "romania", "sofia"]),
    ("ameriques", ["united states", "usa", "new york", "chicago", "boston", "san francisco", "los angeles", "miami",
                   "houston", "austin", "dallas", "charlotte", "seattle", "philadelphia", "wilmington", "jersey city",
                   "columbus", "tampa", "plano", "canada", "toronto", "montreal", "vancouver", "mexico", "brazil",
                   "brasil", "são paulo", "sao paulo", "buenos aires", "santiago", "bogota", ", ny", ", il", ", ca",
                   ", tx", ", ma", ", fl", ", nj", "americas", "brasilien"]),
    ("asie", ["hong kong", "singapore", "singapur", "tokyo", "japan", "sydney", "melbourne", "australia", "mumbai",
              "bangalore", "bengaluru", "pune", "hyderabad", "chennai", "gurgaon", "gift city", "india", "indien",
              "shanghai", "beijing", "china", "seoul", "korea", "taipei", "manila", "philippines", "kuala lumpur",
              "jakarta", "bangkok", "apac", "asia"]),
    ("moyen_orient_afrique", ["dubai", "abu dhabi", "riyadh", "doha", "qatar", "saudi", "israel", "tel aviv",
                              "johannesburg", "south africa", "cairo", "lagos", "nairobi", "casablanca", "uae"]),
]


def zone(lieu):
    l = f" {lieu.lower()} "
    for z, mots in _ZONES:
        if any(m in l for m in mots):
            return z
    return "autre"


def offre(entreprise, categorie, titre, lieu, url, date):
    c = contrat(titre)
    if c is None:
        return None
    return {"entreprise": entreprise, "categorie": categorie, "titre": titre.strip(), "lieu": (lieu or "").strip(),
            "url": url, "date": date, "contrat": c, "metier": metier(titre), "zone": zone(lieu or "")}


def date_iso(texte):
    """Date ISO (AAAA-MM-JJ) à partir d'une date ISO complète ou d'un texte Workday (« Posted 3 Days Ago »)."""
    if not texte:
        return None
    m = re.match(r"(\d{4}-\d{2}-\d{2})", texte)
    if m:
        return m.group(1)
    t = texte.lower()
    today = datetime.now(timezone.utc).date()
    if "today" in t:
        return today.isoformat()
    if "yesterday" in t:
        return (today - timedelta(days=1)).isoformat()
    m = re.search(r"(\d+)\+? days? ago", t)
    if m:
        return (today - timedelta(days=int(m.group(1)))).isoformat()
    return None


# ---------------------------------------------------------------- lecteurs par interface
def _greenhouse(nom, cat, board):
    r = requests.get(f"https://boards-api.greenhouse.io/v1/boards/{board}/jobs", headers=HEADERS, timeout=TIMEOUT)
    r.raise_for_status()
    return [offre(nom, cat, j["title"], (j.get("location") or {}).get("name"), j["absolute_url"], date_iso(j.get("updated_at")))
            for j in r.json().get("jobs", [])]


def _workday(nom, cat, tenant, wd, site):
    base = f"https://{tenant}.{wd}.myworkdayjobs.com"
    api = f"{base}/wday/cxs/{tenant}/{site}/jobs"
    out, seen = [], set()
    # La recherche Workday porte aussi sur la description : on lit plusieurs pages par mot-clé
    for texte, max_pages in (("intern", 15), ("apprentice", 4), ("graduate", 5)):
        for page in range(max_pages):
            time.sleep(0.5)  # rester poli : Workday bloque les rafales de requêtes (erreur 429)
            r = requests.post(api, json={"appliedFacets": {}, "limit": 20, "offset": 20 * page, "searchText": texte},
                              headers=HEADERS, timeout=TIMEOUT)
            if r.status_code == 429:
                if out:
                    return out
                raise RuntimeError("trop de requêtes (429), réessayer plus tard")
            if r.status_code != 200:
                break
            postings = r.json().get("jobPostings", [])
            nouvelles = 0
            for j in postings:
                path = j.get("externalPath", "")
                if path in seen:
                    continue
                seen.add(path)
                o = offre(nom, cat, j.get("title", ""), j.get("locationsText"), f"{base}/en-US/{site}{path}", date_iso(j.get("postedOn")))
                if o:
                    out.append(o)
                    nouvelles += 1
            if len(postings) < 20:
                break
    return out


def _oracle(nom, cat, host, site):
    out, seen = [], set()
    for mot in ("intern", "summer analyst", "graduate", "apprentice", "analyst program", "off-cycle"):
        for offset in range(0, 200, 25):
            url = (f"https://{host}.fa.oraclecloud.com/hcmRestApi/resources/latest/recruitingCEJobRequisitions"
                   f"?onlyData=true&expand=requisitionList&finder=findReqs;siteNumber={site},keyword={mot},"
                   f"limit=25,offset={offset},sortBy=RELEVANCY")
            time.sleep(0.2)
            r = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
            if r.status_code != 200:
                break
            reqs = (r.json().get("items") or [{}])[0].get("requisitionList", [])
            nouvelles = 0
            for j in reqs:
                if j["Id"] in seen:
                    continue
                seen.add(j["Id"])
                o = offre(nom, cat, j.get("Title", ""), j.get("PrimaryLocation"),
                          f"https://{host}.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/{site}/job/{j['Id']}",
                          date_iso(j.get("PostedDate")))
                if o:
                    out.append(o)
                    nouvelles += 1
            if len(reqs) < 25 or nouvelles == 0:
                break
    return out


def _beesite(nom, cat, client):
    import json as _json
    out, seen = [], set()
    for mot in ("intern", "graduate", "apprentice", "praktikum", "stage"):
        data = {"LanguageCode": "en",
                "SearchParameters": {"FirstItem": 1, "CountItem": 200,
                                     "MatchedObjectDescriptor": ["PositionTitle", "PositionURI", "PositionLocation.CityName",
                                                                 "PositionLocation.CountryName", "PublicationStartDate"]},
                "SearchCriteria": [{"CriterionName": "PositionFormattedDescription.Content", "CriterionValue": mot}]}
        r = requests.get(f"https://api-{client}.beesite.de/search/", params={"data": _json.dumps(data)},
                         headers=HEADERS, timeout=TIMEOUT)
        if r.status_code != 200:
            continue
        for item in r.json().get("SearchResult", {}).get("SearchResultItems", []):
            d = item["MatchedObjectDescriptor"]
            if item["MatchedObjectId"] in seen:
                continue
            seen.add(item["MatchedObjectId"])
            loc = ", ".join(filter(None, [(d.get("PositionLocation") or [{}])[0].get("CityName"),
                                          (d.get("PositionLocation") or [{}])[0].get("CountryName")]))
            url = f"https://careers.db.com/professionals/search-roles/#/professional/job/{item['MatchedObjectId']}"
            out.append(offre(nom, cat, d.get("PositionTitle", ""), loc, url, date_iso(d.get("PublicationStartDate"))))
    return out


LECTEURS = {"greenhouse": _greenhouse, "workday": _workday, "oracle": _oracle, "beesite": _beesite}


def toutes_les_offres(workers=12):
    """Interroge toutes les sources en parallèle. Renvoie (offres, erreurs par employeur)."""
    offres, erreurs = [], {}
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = {ex.submit(LECTEURS[kind], nom, cat, *params): nom for nom, cat, kind, params in SOURCES}
        for f in as_completed(futures):
            nom = futures[f]
            try:
                offres.extend(o for o in f.result() if o)
            except Exception as err:  # une source en panne ne doit pas bloquer les autres
                erreurs[nom] = str(err)[:200]
    # dédoublonnage (même entreprise, même titre, même lieu)
    uniques = {(o["entreprise"], o["titre"].lower(), o["lieu"].lower()): o for o in offres}
    return sorted(uniques.values(), key=lambda o: o["date"] or "", reverse=True), erreurs
