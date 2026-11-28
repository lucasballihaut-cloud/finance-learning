import random

import pandas as pd
import streamlit as st

import progression as prog
from contenu import all_flashcards, modules
from i18n import t

st.title("🃏 Flashcards")
st.caption(t("Méthode de Leitner : une carte connue monte d'une boîte (1 → 5), une carte ratée retourne en boîte 1. "
             "Les cartes des petites boîtes reviennent beaucoup plus souvent.",
             "Leitner method: a card you know moves up one box (1 → 5), a card you miss goes back to box 1. "
             "Cards in the lower boxes come back much more often."))

data = prog.load()
MODS = modules()
# Paquets identifiés par un code (et non par leur nom) : le choix survit au changement de langue
decks = ["all", "lexique"] + [m["id"] for m in MODS]
names = {"all": t("Tous les modules", "All modules"), "lexique": t("📖 Lexique", "📖 Glossary")}
names.update({m["id"]: m["titre"] for m in MODS})
filtre = st.sidebar.selectbox(t("Paquet", "Deck"), decks, format_func=names.get)
cards = all_flashcards()
if filtre != "all":
    cards = [c for c in cards if c["module"] == filtre]
by_id = {c["id"]: c for c in cards}


def draw_card(exclude=None):
    """Tirage pondéré : poids 16 en boîte 1, 8 en boîte 2… 1 en boîte 5."""
    pool = [c for c in cards if c["id"] != exclude] or cards
    weights = [2 ** (5 - data["flashcards"].get(c["id"], 1)) for c in pool]
    return random.choices(pool, weights=weights)[0]["id"]


state = st.session_state.setdefault("flash", {"id": None, "revealed": False})
if state["id"] not in by_id:
    state.update(id=draw_card(), revealed=False)
card = by_id[state["id"]]
box = data["flashcards"].get(card["id"], 1)

with st.container(border=True):
    st.caption(t(f"Boîte {box} / 5 · module {names.get(card['module'], card['module'])}",
                 f"Box {box} / 5 · module {names.get(card['module'], card['module'])}"))
    st.markdown(f"### {card['recto']}")
    if state["revealed"]:
        st.divider()
        st.markdown(f"#### {card['verso']}")

if not state["revealed"]:
    if st.button(t("🔄 Retourner la carte", "🔄 Flip the card"), type="primary"):
        state["revealed"] = True
        st.rerun()
else:
    c1, c2 = st.columns(2)
    if c1.button(t("✅ Je savais", "✅ I knew it"), type="primary", width="stretch"):
        prog.update_flashcard(data, card["id"], known=True)
        prog.save(data)
        state.update(id=draw_card(card["id"]), revealed=False)
        st.rerun()
    if c2.button(t("❌ À revoir", "❌ Review again"), width="stretch"):
        prog.update_flashcard(data, card["id"], known=False)
        prog.save(data)
        state.update(id=draw_card(card["id"]), revealed=False)
        st.rerun()

st.subheader(t("Répartition du paquet", "Deck breakdown"))
counts = pd.Series([data["flashcards"].get(c["id"], 1) for c in cards]).value_counts()
dist = pd.DataFrame({t("Cartes", "Cards"): [int(counts.get(b, 0)) for b in range(1, 6)]},
                    index=[t(f"Boîte {b}", f"Box {b}") for b in range(1, 6)])
st.bar_chart(dist)
