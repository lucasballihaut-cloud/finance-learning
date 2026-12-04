"""Offres de stage, alternance, VIE et graduate programs en banque et dans les fonds."""
from datetime import datetime

import pandas as pd
import streamlit as st

import offres
from i18n import t

st.title(t("Offres de stage en finance", "Finance internship offers"))
st.caption(t("Offres lues directement sur les sites carrières des banques et des fonds. Mise à jour toutes les 6 heures.",
             "Offers read directly from bank and fund career sites. Refreshed every 6 hours."))


@st.cache_data(ttl=6 * 3600, show_spinner=False)
def charger():
    liste, erreurs = offres.toutes_les_offres()
    return liste, erreurs, datetime.now().strftime("%d/%m/%Y %H:%M")


if st.button(t("Actualiser maintenant", "Refresh now")):
    charger.clear()
with st.spinner(t("Recherche des offres…", "Fetching offers…")):
    liste, erreurs, maj = charger()

CONTRATS = {"stage": t("Stage", "Internship"), "alternance": t("Alternance", "Apprenticeship"),
            "vie": "VIE", "graduate": "Graduate program"}
CATS = {offres.BANQUE: t("Banque", "Bank"), offres.GESTION: t("Gestion d'actifs", "Asset management"),
        offres.TRADING: t("Hedge fund / prop trading", "Hedge fund / prop trading"),
        offres.PE: t("Private equity / conseil", "Private equity / advisory")}
METIERS = {"sales_trading": "Sales & trading", "quant": "Quant", "ib": t("Banque d'affaires", "Investment banking"),
           "gestion": t("Gestion", "Investment management"), "risque": t("Risque", "Risk"),
           "tech": "Tech", "autre": t("Autre", "Other")}
ZONES = {"france": "France", "royaume_uni": t("Royaume-Uni", "United Kingdom"), "europe": "Europe",
         "ameriques": t("Amériques", "Americas"), "asie": t("Asie", "Asia"),
         "moyen_orient_afrique": t("Moyen-Orient / Afrique", "Middle East / Africa"), "autre": t("Autre", "Other")}

c1, c2 = st.columns(2)
f_contrat = c1.pills(t("Contrat", "Contract"), list(CONTRATS), format_func=CONTRATS.get, selection_mode="multi")
f_cat = c2.pills(t("Employeur", "Employer type"), list(CATS), format_func=CATS.get, selection_mode="multi")
c3, c4, c5 = st.columns(3)
f_metier = c3.multiselect(t("Métier", "Role"), list(METIERS), format_func=METIERS.get)
f_zone = c4.multiselect(t("Zone", "Region"), list(ZONES), format_func=ZONES.get)
f_ent = c5.multiselect(t("Entreprise", "Company"), sorted({o["entreprise"] for o in liste}))
recherche = st.text_input(t("Rechercher dans le titre ou le lieu", "Search title or location"))

def garder(o):
    return ((not f_contrat or o["contrat"] in f_contrat) and (not f_cat or o["categorie"] in f_cat)
            and (not f_metier or o["metier"] in f_metier) and (not f_zone or o["zone"] in f_zone)
            and (not f_ent or o["entreprise"] in f_ent)
            and (not recherche or recherche.lower() in (o["titre"] + " " + o["lieu"]).lower()))

choix = [o for o in liste if garder(o)]
st.markdown(t(f"**{len(choix)} offres** (sur {len(liste)}) — mise à jour : {maj}",
              f"**{len(choix)} offers** (out of {len(liste)}) — updated: {maj}"))

if choix:
    df = pd.DataFrame([{
        "Date": o["date"], t("Entreprise", "Company"): o["entreprise"], t("Poste", "Position"): o["titre"],
        t("Contrat", "Contract"): CONTRATS.get(o["contrat"], ""), t("Métier", "Role"): METIERS.get(o["metier"], ""),
        t("Lieu", "Location"): o["lieu"], "Lien": o["url"]} for o in choix])
    st.dataframe(df, hide_index=True, width='stretch', height=560,
                 column_config={"Lien": st.column_config.LinkColumn(t("Lien", "Link"), display_text=t("Postuler", "Apply"))})
else:
    st.info(t("Aucune offre ne correspond à ces filtres.", "No offer matches these filters."))

st.subheader(t("Autres employeurs (liens directs)", "Other employers (direct links)"))
st.caption(t("Ces sites n'ont pas d'interface publique : consulte leurs offres directement.",
             "These sites have no public feed: check their offers directly."))
cols = st.columns(4)
for i, cat in enumerate(CATS):
    with cols[i]:
        st.markdown(f"**{CATS[cat]}**")
        for nom, c, url in offres.LIENS_DIRECTS:
            if c == cat:
                st.markdown(f"- [{nom}]({url})")

if erreurs:
    with st.expander(t("Sources indisponibles pour le moment", "Sources currently unavailable")):
        for nom, err in erreurs.items():
            st.caption(f"{nom} : {err}")
