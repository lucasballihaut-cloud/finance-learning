"""Registre des modules de cours, en français (contenu/) et en anglais (contenu/en/).

Pour ajouter un module : créer contenu/mon_module.py et contenu/en/mon_module.py (mêmes `id`),
puis ajouter son nom à NOMS_MODULES.
"""
import importlib
import re

NOMS_MODULES = ["marches", "actions", "derives", "options", "taux", "risque", "gestion_risques", "macro", "structures", "commodities", "ml", "quant"]

# Modules prévus, affichés sur la page d'accueil (pas encore rédigés)
A_VENIR = []


def _lang(lang):
    if lang is None:
        from i18n import lang as current
        lang = current()
    return lang


def part(name, lang=None):
    """Un fichier de contenu (ex. "entretiens", "lexique", "culture") dans la langue voulue."""
    prefix = "contenu.en." if _lang(lang) == "en" else "contenu."
    return importlib.import_module(prefix + name)


def modules(lang=None):
    return [part(n, lang).MODULE for n in NOMS_MODULES]


MODULES = modules("fr")  # version française (tests, compatibilité)


def get_module(module_id, lang=None):
    return next(m for m in modules(lang) if m["id"] == module_id)


def lexique_flashcards(lang=None):
    """Les termes du lexique sous forme de flashcards (recto = terme, verso = définition)."""
    fr = part("lexique", "fr").LEXIQUE
    local = part("lexique", lang).LEXIQUE
    # Identifiant tiré du terme français (et non de sa position) : la progression est la même dans les deux langues
    return [{"id": "lex-" + re.sub(r"[^a-z0-9]+", "-", f["terme"].lower()).strip("-"),
             "recto": e["terme"], "verso": e["definition"], "module": "lexique"} for f, e in zip(fr, local)]


def all_flashcards(with_lexique=True, lang=None):
    """Toutes les flashcards, avec le module d'origine (et le lexique)."""
    cards = [dict(card, module=m["id"]) for m in modules(lang) for card in m["flashcards"]]
    return cards + (lexique_flashcards(lang) if with_lexique else [])
