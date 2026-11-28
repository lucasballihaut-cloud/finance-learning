import streamlit as st

import progression as prog
from i18n import t
from ui import WIDGETS, module_picker

module = module_picker()
data = prog.load()
lus = data["chapitres_lus"].get(module["id"], [])
chapitres = module["chapitres"]

st.title(f"{module['icone']} {module['titre']}")
st.caption(module["resume"])
st.progress(len(lus) / len(chapitres), text=t(f"Chapitres lus : {len(lus)} / {len(chapitres)}",
                                              f"Chapters read: {len(lus)} / {len(chapitres)}"))

# Index du chapitre affiché, mémorisé par module
key = f"chap_{module['id']}"
idx = st.session_state.get(key, 0)
labels = [("✅ " if c["id"] in lus else "⬜ ") + c["titre"] for c in chapitres]
idx = st.selectbox(t("Chapitre", "Chapter"), range(len(chapitres)), index=idx, format_func=lambda i: labels[i])
st.session_state[key] = idx
chap = chapitres[idx]

st.header(chap["titre"])
st.markdown(chap["contenu"])

if chap.get("widget") in WIDGETS:
    with st.container(border=True):
        WIDGETS[chap["widget"]]()

st.info(t("**Points clés à retenir**", "**Key takeaways**") + "\n\n" + "\n".join(f"- {p}" for p in chap["points_cles"]))

col1, col2, col3 = st.columns([2, 1, 1])
deja_lu = chap["id"] in lus
if col1.button(t("↩️ Marquer comme non lu", "↩️ Mark as unread") if deja_lu
               else t("✅ J'ai lu et compris ce chapitre", "✅ I have read and understood this chapter"),
               type="secondary" if deja_lu else "primary"):
    prog.mark_chapter(data, module["id"], chap["id"], read=not deja_lu)
    prog.save(data)
    st.rerun()
if col2.button(t("⬅️ Précédent", "⬅️ Previous"), disabled=idx == 0):
    st.session_state[key] = idx - 1
    st.rerun()
if col3.button(t("Suivant ➡️", "Next ➡️"), disabled=idx == len(chapitres) - 1):
    st.session_state[key] = idx + 1
    st.rerun()

if idx == len(chapitres) - 1:
    st.success(t("Fin du module : teste-toi maintenant avec le quiz !", "End of the module: now test yourself with the quiz!"))
    st.page_link("vues/2_Quiz.py", label=t("Passer le quiz de ce module", "Take this module's quiz"), icon="✅")
