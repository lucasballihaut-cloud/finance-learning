"""Pages de cours du menu de gauche (une page par module), partagées entre app.py et les autres pages.

app.py remplit COURS à chaque exécution ; accueil.py s'en sert pour ouvrir directement un cours.
"""
from i18n import t

COURS = {}  # module_id -> page Streamlit


def nom_court(module_id):
    """Nom court d'un module pour le menu de gauche."""
    noms = {
        "marches": t("Marchés et produits linéaires", "Markets and linear products"),
        "actions": t("Actions", "Equities"),
        "derives": t("Produits dérivés", "Derivatives"),
        "options": t("Options et Black-Scholes", "Options and Black-Scholes"),
        "taux": t("Taux et obligations", "Rates and bonds"),
        "risque": t("Risque de marché", "Market risk"),
        "gestion_risques": t("Gestion des risques", "Risk management"),
        "macro": t("Macro et banques centrales", "Macro and central banks"),
        "structures": t("Produits structurés", "Structured products"),
        "commodities": t("Matières premières", "Commodities"),
        "ml": "Machine learning",
        "quant": t("Finance quantitative", "Quantitative finance"),
    }
    return noms.get(module_id, module_id)
