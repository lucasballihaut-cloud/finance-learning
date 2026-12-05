"""Visios avec des professionnels de la finance : formules proposées, profils des pros, enregistrement des demandes.

C'est ce fichier que tu modifies pour changer les prix ou ajouter les vrais profils :
- FORMULES : durée, prix et contenu de chaque type de visio ;
- PROS : une fiche par professionnel. Les fiches avec "exemple": True sont fictives et affichées comme telles :
  remplace-les par les vrais profils (avec leur accord) puis supprime "exemple".

Les demandes sont enregistrées dans la table Supabase `demandes_visio` (en ligne) ou dans
data/demandes_visio.json (sur ton ordinateur). Tu recontactes ensuite la personne par email avec les créneaux
et un lien de paiement Stripe.
"""
import json
from datetime import datetime
from pathlib import Path

import streamlit as st

import progression as prog

FICHIER_LOCAL = Path(__file__).parent / "data" / "demandes_visio.json"

# (id, nom FR, nom EN, durée, prix affiché, description FR, description EN)
FORMULES = [
    ("cv", "Conseils CV, filtres ATS, ce qu'un recruteur regarde en priorité",
     "CV advice, ATS filters, what a recruiter looks at first", "30 min", "25 €",
     "Un pro passe ton CV en revue avec toi : comment passer les filtres ATS (logiciels de tri des candidatures) "
     "et ce qu'un recruteur en finance va regarder en priorité.",
     "A professional goes through your CV with you: how to get past ATS filters (application screening software) "
     "and what a finance recruiter will look at first."),
    ("orientation", "Orientation : métier et établissement", "Career guidance: role and firm", "1 h", "55 €",
     "Sales, trading, quant, M&A, gestion d'actifs… banque ou fonds : quel chemin te correspond et comment y aller.",
     "Sales, trading, quant, M&A, asset management… bank or fund: which path suits you and how to get there."),
    ("entretien", "Simulation d'entretien", "Mock interview", "60 min", "89 €",
     "Un entretien blanc technique et comportemental pour le poste que tu vises, avec un retour détaillé.",
     "A technical and behavioural mock interview for your target role, with detailed feedback."),
]

SUJETS = [
    ("Mon CV", "My CV"),
    ("Choisir un métier", "Choosing a role"),
    ("Choisir une banque ou un fonds", "Choosing a bank or a fund"),
    ("Préparer un entretien précis", "Preparing a specific interview"),
    ("Candidatures et réseau", "Applications and networking"),
    ("Comparer des offres", "Comparing offers"),
]

# Vide pour l'instant : la section « Les professionnels » est masquée tant que la liste est vide.
# Modèle d'une fiche (avec l'accord de la personne) :
# {"nom": "Prénom N.", "poste_fr": "Trader dérivés actions", "poste_en": "Equity derivatives trader",
#  "etablissement_fr": "Banque d'investissement, Paris", "etablissement_en": "Investment bank, Paris",
#  "sujets_fr": "Trading, options, entretiens techniques", "sujets_en": "Trading, options, technical interviews"},
PROS = []


def enregistrer(demande):
    """Enregistre une demande de visio. Renvoie True si c'est bien enregistré."""
    demande = dict(demande, date=datetime.now().isoformat(timespec="seconds"), statut="nouvelle")
    import compte
    if compte.utilisateur() and compte.configure():
        try:
            compte._supabase().table("demandes_visio").insert(
                {"user_id": compte.utilisateur()["id"], **demande}).execute()
            return True
        except Exception:
            return False
    if prog.WEB:
        return False  # en ligne sans base configurée : rien n'est enregistré
    FICHIER_LOCAL.parent.mkdir(parents=True, exist_ok=True)
    demandes = json.loads(FICHIER_LOCAL.read_text(encoding="utf-8")) if FICHIER_LOCAL.exists() else []
    demandes.append(demande)
    FICHIER_LOCAL.write_text(json.dumps(demandes, ensure_ascii=False, indent=2), encoding="utf-8")
    return True


def mes_demandes():
    """Les demandes déjà envoyées par le visiteur connecté (pour les lui rappeler)."""
    import compte
    if compte.utilisateur() and compte.configure():
        try:
            rep = (compte._supabase().table("demandes_visio").select("date, formule, statut")
                   .eq("user_id", compte.utilisateur()["id"]).order("date", desc=True).execute())
            return rep.data
        except Exception:
            return []
    return st.session_state.get("demandes_visio_session", [])
