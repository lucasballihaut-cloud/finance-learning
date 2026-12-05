"""Demander une visio avec un professionnel de la finance (CV, choix de métier, de banque, entretien blanc)."""
import streamlit as st

import compte
import visios
from i18n import t

st.title(t("Visios avec des pros de la finance", "Calls with finance professionals"))
st.markdown(t("Échange en visio avec quelqu'un qui travaille en banque ou dans un fonds : il te conseille sur ton CV, t'aide à "
              "choisir ton métier ou ton établissement, ou te fait passer un entretien blanc.",
              "Talk over video with someone working in a bank or a fund: they advise you on your CV, help you choose your "
              "role or firm, or run a mock interview with you."))

# ---------------------------------------------------------------- formules
st.subheader(t("Les formules", "The formats"))
cols = st.columns(len(visios.FORMULES))
for col, (fid, nom_fr, nom_en, duree, prix, desc_fr, desc_en) in zip(cols, visios.FORMULES):
    with col.container(border=True, height="stretch", key=f"case_visio_{fid}"):
        st.markdown(f"**{t(nom_fr, nom_en)}**")
        st.markdown(f"### {prix}")
        st.caption(duree)
        st.markdown(t(desc_fr, desc_en))
st.caption(t("Les visios sont payées à part, en plus de l'abonnement. Tu ne paies qu'une fois le créneau confirmé.",
             "Calls are paid separately from the subscription. You only pay once the slot is confirmed."))

# ---------------------------------------------------------------- les pros (masqué tant qu'il n'y en a pas)
if visios.PROS:
    st.subheader(t("Les professionnels", "The professionals"))
    if any(p.get("exemple") for p in visios.PROS):
        st.info(t("Profils d'exemple : les professionnels disponibles te seront présentés lors de la prise de rendez-vous.",
                  "Example profiles: the available professionals will be introduced to you when booking."))
    cols = st.columns(2)
    for i, pro in enumerate(visios.PROS):
        with cols[i % 2].container(border=True, key=f"case_pro_{i}"):
            st.markdown(f"**{pro['nom']}** — {t(pro['poste_fr'], pro['poste_en'])}")
            st.caption(t(pro["etablissement_fr"], pro["etablissement_en"]))
            st.markdown(t("Sujets : ", "Topics: ") + t(pro["sujets_fr"], pro["sujets_en"]))

# ---------------------------------------------------------------- demande
st.subheader(t("Demander une visio", "Request a call"))
st.markdown(t("1. Tu remplis ce formulaire.  \n2. On te répond par email sous 48 h avec des créneaux et le "
              "professionnel le plus adapté.  \n3. Tu confirmes et tu paies par un lien sécurisé Stripe.  \n"
              "4. Tu reçois le lien de la visio.",
              "1. You fill in this form.  \n2. We reply by email within 48 hours with slots and the most suitable "
              "professional.  \n3. You confirm and pay through a secure Stripe link.  \n4. You receive the call link."))

if st.session_state.get("visio_envoyee"):
    st.success(t("Demande envoyée ! Tu recevras une réponse par email sous 48 h.",
                 "Request sent! You will get an answer by email within 48 hours."))
    if st.button(t("Faire une autre demande", "Make another request")):
        st.session_state.pop("visio_envoyee")
        st.rerun()
else:
    u = compte.utilisateur()
    ids = [f[0] for f in visios.FORMULES]
    noms = {f[0]: f"{t(f[1], f[2])} — {f[3]}, {f[4]}" for f in visios.FORMULES}
    with st.form("demande_visio"):
        formule = st.selectbox(t("Type de visio", "Type of call"), ids, format_func=noms.get)
        sujets = st.multiselect(t("Ce dont tu veux parler", "What you want to talk about"),
                                [t(fr, en) for fr, en in visios.SUJETS])
        email = st.text_input(t("Ton email (pour te répondre)", "Your email (so we can reply)"),
                              value=u["email"] if u else "")
        situation = st.text_input(t("Ta situation (études, école, année)", "Your situation (studies, school, year)"),
                                  placeholder=t("Ex. : M1 finance de marché, cherche un stage de 6 mois en 2027",
                                                "E.g. MSc in finance, looking for a 6-month internship in 2027"))
        message = st.text_area(t("Ton besoin, en quelques lignes", "What you need, in a few lines"),
                               placeholder=t("Ex. : j'hésite entre sales et structuration, et je veux savoir si mon CV "
                                             "est au niveau pour les grandes banques.",
                                             "E.g. I'm torn between sales and structuring, and I'd like to know if my "
                                             "CV is good enough for the big banks."))
        dispos = st.text_input(t("Tes disponibilités", "When you are available"),
                               placeholder=t("Ex. : en semaine après 18 h, ou le samedi matin",
                                             "E.g. weekdays after 6pm, or Saturday morning"))
        st.caption(t("Pour un conseil CV, tu l'enverras en réponse à notre email.",
                     "For CV advice, you will send it in reply to our email."))
        if st.form_submit_button(t("Envoyer ma demande", "Send my request"), type="primary"):
            if "@" not in email or len(message.strip()) < 10:
                st.error(t("Indique ton email et décris ton besoin en quelques mots.",
                           "Please give your email and describe what you need in a few words."))
            else:
                demande = {"formule": formule, "sujets": sujets, "email": email.strip().lower(),
                           "situation": situation.strip(), "message": message.strip(), "disponibilites": dispos.strip()}
                if visios.enregistrer(demande):
                    st.session_state.setdefault("demandes_visio_session", []).append(
                        {"formule": formule, "statut": "nouvelle"})
                    st.session_state["visio_envoyee"] = True
                    st.rerun()
                else:
                    st.error(t("La demande n'a pas pu être envoyée. Réessaie dans un instant.",
                               "The request could not be sent. Please try again in a moment."))

anciennes = visios.mes_demandes()
if anciennes:
    with st.expander(t(f"Mes demandes ({len(anciennes)})", f"My requests ({len(anciennes)})")):
        noms_courts = {f[0]: t(f[1], f[2]) for f in visios.FORMULES}
        for d in anciennes:
            date = (d.get("date") or "")[:10]
            st.markdown(f"- {date} {noms_courts.get(d['formule'], d['formule'])} — {d.get('statut', '')}")
