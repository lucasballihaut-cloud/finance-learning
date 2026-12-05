"""Parcours sur mesure : la personne dit ce qu'elle prépare, on lui propose un programme ciblé."""
import streamlit as st

import navigation_pages
import parcours as pc
import progression as prog
from contenu import get_module
from i18n import t
from parcours import tr

st.title(t("Mon parcours", "My learning path"))
data = prog.load()
actuel = pc.actif(data)
modifier = st.session_state.get("parcours_modifier", False)

EXEMPLES = t("Ex. : « Je prépare un entretien de quant chez JP Morgan » ou « Je postule en sales produits "
             "structurés à la Société Générale »",
             "E.g. \"I'm preparing a quant interview at JP Morgan\" or \"I'm applying for structured products "
             "sales at Société Générale\"")

if not actuel or modifier:
    st.markdown(t("Dis-moi ce que tu prépares : je garde seulement les cours utiles pour ce poste, "
                  "dans le bon ordre, et je masque le reste.",
                  "Tell me what you are preparing for: I keep only the courses useful for that role, in the right "
                  "order, and hide the rest."))
    texte = st.text_area(t("Je postule pour un poste de…", "I'm applying for a role in…"), value=(actuel or {}).get("texte", ""), placeholder=EXEMPLES)
    detecte = pc.detecter(texte)
    ids = list(pc.PROFILS)
    if texte.strip():
        if detecte:
            st.success(t("Poste reconnu : ", "Role recognised: ") + f"**{tr(pc.PROFILS[detecte]['nom'])}**")
        else:
            st.warning(t("Je n'ai pas reconnu le poste : choisis-le ci-dessous.",
                         "I did not recognise the role: pick it below."))
    profil = st.selectbox(t("Poste visé (tu peux corriger)", "Target role (you can change it)"), ids,
                          index=ids.index(detecte or (actuel or {}).get("profil") or "quant"),
                          format_func=lambda i: tr(pc.PROFILS[i]["nom"]), key=f"choix_profil_{detecte}")
    c1, c2, _ = st.columns([1, 1, 3])
    if c1.button(t("Créer mon parcours", "Create my path"), type="primary"):
        data["parcours"] = {"profil": profil, "texte": texte.strip(), "tout_afficher": False}
        prog.save(data)
        st.session_state["parcours_modifier"] = False
        st.rerun()
    if actuel and c2.button(t("Annuler", "Cancel")):
        st.session_state["parcours_modifier"] = False
        st.rerun()
    st.stop()

profil = pc.PROFILS[actuel["profil"]]
if st.button(t("Je postule pour un poste de…", "I'm applying for a role in…"), type="primary",
             icon=":material/edit:", width="stretch"):
    st.session_state["parcours_modifier"] = True
    st.rerun()
st.subheader(tr(profil["nom"]))
if actuel.get("texte"):
    st.caption(f"« {actuel['texte']} »")
st.markdown(tr(profil["resume"]))

ent = pc.entreprise(actuel.get("texte"))
if ent:
    st.info(f"**{ent[0]}** — {tr(ent[1])}")

# Avancement global sur les chapitres clés
cles = pc.chapitres_cles(actuel["profil"])
total = sum(len(c) for c in cles.values())
faits = sum(len(set(c) & set(data["chapitres_lus"].get(m, []))) for m, c in cles.items())
st.progress(faits / total if total else 0, text=t(f"Chapitres clés lus : {faits} / {total}",
                                                  f"Key chapters read: {faits} / {total}"))

st.markdown("### " + t("Les étapes, dans l'ordre", "The steps, in order"))
for n, etape in enumerate(profil["etapes"], start=1):
    with st.container(border=True, key=f"case_etape_{n}"):
        if etape[0] == "cours":
            _, mid, chaps = etape
            module = get_module(mid)
            titres = {c["id"]: c["titre"] for c in module["chapitres"]}
            lus = set(data["chapitres_lus"].get(mid, []))
            a, b = st.columns([4, 1])
            a.markdown(f"**{n}. {navigation_pages.nom_court(mid)}** — "
                       + t(f"{len(set(chaps) & lus)} / {len(chaps)} chapitres", f"{len(set(chaps) & lus)} / {len(chaps)} chapters"))
            a.markdown("\n".join(f"- {'✅' if c in lus else '⬜'} {titres[c]}" for c in chaps))
            if b.button(t("Ouvrir", "Open"), key=f"ouvrir_{n}"):
                restants = [i for i, c in enumerate(chaps) if c not in lus]
                st.session_state[f"chap_{mid}"] = restants[0] if restants else 0
                st.session_state["parcours_focus"] = True
                st.switch_page(navigation_pages.COURS[mid])
        else:
            _, chemin, titre, pourquoi = etape
            a, b = st.columns([4, 1])
            a.markdown(f"**{n}. {tr(titre)}**  \n{tr(pourquoi)}")
            if b.button(t("Ouvrir", "Open"), key=f"ouvrir_{n}"):
                st.switch_page(chemin)

st.divider()
tout = st.toggle(t("Afficher aussi les autres cours dans le menu", "Also show the other courses in the menu"),
                 value=actuel.get("tout_afficher", False))
if tout != actuel.get("tout_afficher", False):
    actuel["tout_afficher"] = tout
    prog.save(data)
    st.rerun()
if st.button(t("Supprimer le parcours", "Delete the path")):
    data["parcours"] = None
    prog.save(data)
    st.rerun()
