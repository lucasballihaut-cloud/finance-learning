import random

import streamlit as st

import progression as prog
from contenu import all_flashcards, modules
from i18n import t

st.title("Flashcards")
st.caption(t("Lis la question, réfléchis à ta réponse, puis retourne la carte. Les cartes que tu rates reviennent "
             "plus souvent.",
             "Read the question, think of your answer, then flip the card. Cards you miss come back more often."))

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

CSS = """
<style>
[class*="st-key-carte_"] {
  border-radius: 18px; min-height: 300px; padding: 1.4rem 1.8rem 1.8rem; justify-content: center;
  box-shadow: 0 10px 28px rgba(31, 78, 121, 0.22); animation: retourne 0.45s ease-out; transform-origin: center;
}
[class*="st-key-carte_recto"] { background: linear-gradient(135deg, #1f4e79 0%, #2e6da4 100%); }
[class*="st-key-carte_recto"] p, [class*="st-key-carte_recto"] li, [class*="st-key-carte_recto"] .katex,
[class*="st-key-carte_recto"] h3 { color: #fff !important; }
[class*="st-key-carte_verso"] { background: #fffdf6; border: 2px solid #f2c14e; }
[class*="st-key-carte_"] h3 { text-align: center; font-size: 1.6rem; line-height: 1.35; }
[class*="st-key-carte_verso"] h3 { color: #1f4e79; }
.fc-tag { font-size: 0.75rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; }
.fc-recto { color: rgba(255, 255, 255, 0.75); }
.fc-verso { color: #b8860b; }
[class*="st-key-carte_verso"] [data-testid="stCaptionContainer"] { text-align: center; }
@keyframes retourne { from { transform: perspective(1200px) rotateY(90deg); opacity: 0.4; }
                      to { transform: perspective(1200px) rotateY(0deg); opacity: 1; } }
</style>
"""
st.html(CSS)
module = names.get(card["module"], card["module"])
_, centre, _ = st.columns([1, 6, 1])
with centre:
    cle = card["id"].replace("-", "_")
    if not state["revealed"]:
        with st.container(key=f"carte_recto_{cle}"):
            st.html(f'<div class="fc-tag fc-recto">{t("Question", "Question")} · {module}</div>')
            st.markdown(f"### {card['recto']}")
        if st.button(t("Retourner la carte", "Flip the card"), type="primary", width="stretch"):
            state["revealed"] = True
            st.rerun()
    else:
        with st.container(key=f"carte_verso_{cle}"):
            st.html(f'<div class="fc-tag fc-verso">{t("Réponse", "Answer")} · {module}</div>')
            st.caption(card["recto"])
            st.markdown(f"### {card['verso']}")
        c1, c2 = st.columns(2)
        if c1.button(t("Je savais", "I knew it"), type="primary", width="stretch"):
            prog.update_flashcard(data, card["id"], known=True)
            prog.save(data)
            state.update(id=draw_card(card["id"]), revealed=False)
            st.rerun()
        if c2.button(t("À revoir", "Review again"), width="stretch"):
            prog.update_flashcard(data, card["id"], known=False)
            prog.save(data)
            state.update(id=draw_card(card["id"]), revealed=False)
            st.rerun()
