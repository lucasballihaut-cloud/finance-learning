import unicodedata

import streamlit as st

from contenu import part
from i18n import t

lex = part("lexique")
CATEGORIES, LEXIQUE = lex.CATEGORIES, lex.LEXIQUE


def simplify(text):
    """Minuscules sans accents, pour une recherche tolérante (« equite » trouve « équité »)."""
    return "".join(c for c in unicodedata.normalize("NFD", text.lower()) if unicodedata.category(c) != "Mn")


st.title(t("📖 Lexique", "📖 Glossary"))
st.caption(t(f"{len(LEXIQUE)} termes expliqués simplement, avec un exemple. "
             "Les mêmes termes sont révisables dans 🃏 Flashcards (paquet « Lexique »).",
             f"{len(LEXIQUE)} terms explained simply, with an example. "
             "You can review the same terms in 🃏 Flashcards (“Glossary” deck)."))

query = st.text_input(t("🔎 Rechercher un terme ou un mot de la définition", "🔎 Search for a term or a word in the definition"),
                      placeholder=t("ex. : ITM, down-and-in, skew, gamma…", "e.g. ITM, down-and-in, skew, gamma…"))
cats = st.pills(t("Catégories", "Categories"), CATEGORIES, selection_mode="multi", default=CATEGORIES)

q = simplify(query.strip())
results = [e for e in LEXIQUE if e["categorie"] in cats
           and (not q or q in simplify(e["terme"]) or q in simplify(e["definition"]))]
st.write(t(f"**{len(results)}** terme(s)", f"**{len(results)}** term(s)"))

for cat in CATEGORIES:
    entries = [e for e in results if e["categorie"] == cat]
    if not entries:
        continue
    st.subheader(cat)
    for e in entries:
        with st.expander(e["terme"], expanded=bool(q)):
            st.markdown(e["definition"])
            if e["exemple"]:
                st.info(t(f"**Exemple** : {e['exemple']}", f"**Example**: {e['exemple']}"))
