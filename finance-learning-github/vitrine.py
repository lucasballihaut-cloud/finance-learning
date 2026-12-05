"""Page de présentation publique : explique l'application, puis connexion, création de compte et abonnement.

Tant que le visiteur n'a pas d'abonnement actif, c'est la seule page visible (voir app.py).
"""
import streamlit as st

import compte
import offres
from contenu import modules, part
from i18n import t

CSS = """
<style>
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="stExpandSidebarButton"] { display: none; }
.vt-hero h1 { font-size: 2.6rem; line-height: 1.15; margin-bottom: 0.4rem; color: #1f4e79; }
.vt-hero p { font-size: 1.15rem; color: #444; }
.vt-chiffres { display: grid; grid-template-columns: repeat(auto-fill, minmax(130px, 1fr)); gap: 0.6rem;
  margin: 1.2rem 0 0.4rem; }
.vt-chiffres div { border: 1px solid rgba(49,51,63,0.2); border-radius: 0.6rem; padding: 0.6rem 0.8rem;
  background: #f7f9fc; }
.vt-chiffres div b { display: block; font-size: 1.6rem; line-height: 1.2; color: #1f4e79; }
.vt-chiffres div span { font-size: 0.82rem; line-height: 1.25; color: #555; display: block; }
.vt-offres { margin: 1.5rem 0 1rem; padding: 1.4rem 1.6rem; border-radius: 0.8rem;
  border: 1px solid rgba(49,51,63,0.2); background: #fff; }
.vt-offres h2 { color: #1f4e79; font-size: 1.7rem; margin: 0.4rem 0 0.5rem; padding: 0; }
.vt-offres p { font-size: 1.05rem; color: #444; margin-bottom: 0.6rem; }
.vt-offres ul { margin: 0 0 0 1.1rem; padding: 0; color: #333; }
.vt-offres li { margin: 0.25rem 0; }
.vt-badge { display: inline-block; background: #f2c14e; color: #1f2d3d; font-weight: 700; font-size: 0.78rem;
  padding: 0.15rem 0.6rem; border-radius: 1rem; text-transform: uppercase; letter-spacing: 0.04em; }
.vt-tarifs { display: flex; gap: 0.6rem; }
.vt-carte { flex: 1; border: 1px solid rgba(49,51,63,0.2); border-radius: 0.5rem; padding: 0.55rem 0.7rem; }
.vt-nom { font-size: 0.8rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: #555; }
.vt-montant { font-size: 1.35rem; font-weight: 800; color: #1f4e79; line-height: 1.3; }
.vt-montant span { font-size: 0.8rem; font-weight: 400; color: #555; }
.vt-detail { font-size: 0.78rem; color: #666; }
.vt-prix { font-size: 2rem; font-weight: 800; color: #1f4e79; margin: 0.2rem 0; }
</style>
"""


def _chiffres():
    ms = modules()
    return {
        "cours": len(ms),
        "chapitres": sum(len(m["chapitres"]) for m in ms),
        "quiz": sum(len(m["quiz"]) for m in ms),
        "entretiens": len(part("entretiens").QUESTIONS),
        "brainteasers": len(part("brainteasers").BRAINTEASERS),
        "employeurs": len(offres.SOURCES) + len(offres.LIENS_DIRECTS),
    }


def _prix(formule):
    return compte._secret("app", f"prix_{formule}_affiche", "36,99 €" if formule == "mensuel" else "99,99 €")


# ---------------------------------------------------------------- bloc compte (colonne de droite)

def _bloc_connexion():
    if not compte.configure():
        st.info(t("Les inscriptions ouvrent très bientôt.", "Sign-ups open very soon."))
        return
    if not compte.paiement_configure():
        st.caption(t("Accès anticipé : connecte-toi si tu as reçu une invitation.",
                     "Early access: sign in if you have received an invitation."))

    connexion, inscription, oubli = st.tabs([t("Se connecter", "Sign in"), t("Créer un compte", "Create an account"),
                                             t("Mot de passe oublié", "Forgot password")])
    with connexion:
        with st.form("connexion"):
            email = st.text_input("Email", key="cx_email")
            mdp = st.text_input(t("Mot de passe", "Password"), type="password", key="cx_mdp")
            if st.form_submit_button(t("Se connecter", "Sign in"), type="primary", width="stretch"):
                ok, msg = compte.connecter(email, mdp)
                if ok:
                    st.rerun()
                st.error(msg)
    with inscription:
        with st.form("inscription"):
            c_prenom, c_nom = st.columns(2)
            prenom = c_prenom.text_input(t("Prénom", "First name"), key="in_prenom")
            nom = c_nom.text_input(t("Nom", "Last name"), key="in_nom")
            email = st.text_input("Email", key="in_email")
            mdp = st.text_input(t("Mot de passe (8 caractères minimum)", "Password (8 characters minimum)"),
                                type="password", key="in_mdp")
            mdp2 = st.text_input(t("Confirme le mot de passe", "Confirm password"), type="password", key="in_mdp2")
            cgv = st.checkbox(t("J'accepte les conditions générales de vente", "I accept the terms of sale"))
            if st.form_submit_button(t("Créer mon compte", "Create my account"), type="primary", width="stretch"):
                if not prenom.strip() or not nom.strip():
                    st.error(t("Indique ton prénom et ton nom.", "Please enter your first and last name."))
                elif len(mdp) < 8:
                    st.error(t("Le mot de passe doit faire au moins 8 caractères.", "The password must be at least 8 characters."))
                elif mdp != mdp2:
                    st.error(t("Les deux mots de passe ne sont pas identiques.", "The two passwords do not match."))
                elif not cgv:
                    st.error(t("Merci d'accepter les conditions générales de vente.", "Please accept the terms of sale."))
                else:
                    ok, msg = compte.inscrire(email, mdp, prenom, nom)
                    if ok and not msg:
                        st.rerun()
                    (st.success if ok else st.error)(msg)
        lien_cgv = compte._secret("app", "url_cgv")
        if lien_cgv:
            st.caption(f"[{t('Lire les conditions générales de vente', 'Read the terms of sale')}]({lien_cgv})")
    with oubli:
        if not compte.code_par_email():
            st.info(t("La réinitialisation du mot de passe arrive bientôt. En attendant, contacte-nous par email.",
                      "Password reset is coming soon. In the meantime, contact us by email."))
        elif not st.session_state.get("code_envoye"):
            with st.form("oubli"):
                email = st.text_input("Email", key="ou_email")
                if st.form_submit_button(t("Recevoir un code par email", "Get a code by email"), width="stretch"):
                    ok, msg = compte.envoyer_code(email)
                    if ok:
                        st.session_state["code_envoye"] = email
                        st.rerun()
                    st.error(msg)
        else:
            email = st.session_state["code_envoye"]
            st.caption(t(f"Si un compte existe pour {email}, un code à 6 chiffres vient d'être envoyé.",
                         f"If an account exists for {email}, a 6-digit code has just been sent."))
            with st.form("nouveau_mdp"):
                code = st.text_input(t("Code reçu par email", "Code received by email"), max_chars=6)
                mdp = st.text_input(t("Nouveau mot de passe", "New password"), type="password")
                if st.form_submit_button(t("Changer le mot de passe", "Change password"), type="primary", width="stretch"):
                    if len(mdp) < 8:
                        st.error(t("Le mot de passe doit faire au moins 8 caractères.", "The password must be at least 8 characters."))
                    else:
                        ok, msg = compte.nouveau_mot_de_passe(email, code, mdp)
                        if ok:
                            st.session_state.pop("code_envoye", None)
                            st.rerun()
                        st.error(msg)
            if st.button(t("Utiliser une autre adresse", "Use another address")):
                st.session_state.pop("code_envoye", None)
                st.rerun()


def _bloc_abonnement():
    u = compte.utilisateur()
    st.markdown(t(f"Connecté : **{u['email']}**", f"Signed in: **{u['email']}**"))
    if not compte.paiement_configure():
        st.info(t("Ton compte est bien créé. Les abonnements ouvrent très bientôt.",
                  "Your account is created. Subscriptions open very soon."))
        if st.button(t("Se déconnecter", "Sign out"), width="stretch"):
            compte.deconnecter()
            st.rerun()
        return
    st.markdown(t("Dernière étape : choisis ta formule pour débloquer tout le contenu.",
                  "Last step: choose your plan to unlock all the content."))
    for formule, nom, detail in [
        ("mensuel", t("Mensuel", "Monthly"), t("par mois, sans engagement", "per month, cancel anytime")),
        ("trimestriel", t("3 mois", "3 months"), t("pour 3 mois, soit 33,33 € par mois", "for 3 months, i.e. €33.33 a month")),
    ]:
        with st.container(border=True, key=f"case_formule_{formule}"):
            st.markdown(f"**{nom}** — {_prix(formule)} {detail}")
            cle = f"paiement_{formule}"
            if st.session_state.get(cle):
                st.link_button(t("Payer sur la page sécurisée Stripe", "Pay on the secure Stripe page"),
                               st.session_state[cle], type="primary", width="stretch")
            elif st.button(t(f"Choisir la formule {nom.lower()}", f"Choose the {nom.lower()} plan"), key=f"choix_{formule}",
                           width="stretch"):
                try:
                    st.session_state[cle] = compte.lien_paiement(formule)
                except Exception:
                    st.error(t("Le paiement est momentanément indisponible, réessaie plus tard.",
                               "Payment is temporarily unavailable, please try again later."))
                st.rerun()
    st.caption(t("La page de paiement s'ouvre dans un nouvel onglet. Une fois le paiement fait, reviens ici :",
                 "The payment page opens in a new tab. Once you have paid, come back here:"))
    c1, c2 = st.columns(2)
    if c1.button(t("J'ai payé : accéder à l'app", "I've paid: open the app"), type="primary", width="stretch"):
        if compte.abonnement_actif(forcer=True):
            st.rerun()
        st.warning(t("Paiement pas encore reçu. Attends quelques secondes puis réessaie.",
                     "Payment not received yet. Wait a few seconds and try again."))
    if c2.button(t("Se déconnecter", "Sign out"), width="stretch"):
        compte.deconnecter()
        st.rerun()


def _tarifs():
    """Deux petites cartes côte à côte (aussi sur téléphone)."""
    def carte(nom, prix, periode, detail):
        return (f'<div class="vt-carte"><div class="vt-nom">{nom}</div>'
                f'<div class="vt-montant">{prix}<span> / {periode}</span></div><div class="vt-detail">{detail}</div></div>')
    st.html('<div class="vt-tarifs">'
            + carte(t("Mensuel", "Monthly"), _prix("mensuel"), t("mois", "month"), t("Sans engagement", "No commitment"))
            + carte(t("3 mois", "3 months"), _prix("trimestriel"), t("3 mois", "3 months"),
                    t("Soit 33,33 € / mois", "i.e. €33.33 / month"))
            + "</div>")


def _offres(n):
    """Mise en avant des offres de postes centralisées (point fort de l'application)."""
    points = [
        t("<b>Stages, alternances, VIE et graduate programs</b> réunis sur une seule page",
          "<b>Internships, apprenticeships, VIE and graduate programmes</b> on a single page"),
        t("<b>Mises à jour plusieurs fois par jour</b>, directement depuis les sites carrières",
          "<b>Refreshed several times a day</b>, straight from the career sites"),
        t("<b>Filtres</b> par contrat, métier (sales, trading, quant, M&A…), pays et entreprise",
          "<b>Filters</b> by contract, role (sales, trading, quant, M&A…), country and company"),
        t("<b>Un clic pour postuler</b> sur la page officielle de l'employeur",
          "<b>One click to apply</b> on the employer's official page"),
    ]
    st.html(f"""<div class="vt-offres">
<div class="vt-badge">{t("Le plus demandé", "Most requested")}</div>
<h2>{t("Toutes les offres de postes en finance, au même endroit", "Every finance job offer, in one place")}</h2>
<p>{t(f"Fini le tour de {n['employeurs']} sites carrières chaque semaine : les offres des banques, sociétés de "
      "gestion, hedge funds et market makers sont réunies ici, et les pages carrières des autres sont à un clic.",
      f"No more checking {n['employeurs']} career sites every week: offers from banks, asset managers, hedge "
      "funds and market makers are gathered here, and the other career pages are one click away.")}</p>
<ul>{"".join(f"<li>{x}</li>" for x in points)}</ul>
</div>""")


# ---------------------------------------------------------------- page

def afficher():
    st.html(CSS)
    n = _chiffres()

    retour = st.query_params.get("paiement")
    if retour == "ok":
        st.success(t("Paiement reçu, merci ! Connecte-toi pour accéder à tout le contenu.",
                     "Payment received, thank you! Sign in to access all the content."))
    elif retour == "annule":
        st.info(t("Paiement annulé : rien n'a été débité.", "Payment cancelled: you have not been charged."))

    gauche, droite = st.columns([3, 2], gap="large")
    with gauche:
        st.html(f"""<div class="vt-hero">
<h1>{t("Décroche ton poste en finance de marché", "Land your job in capital markets")}</h1>
<p>{t("Cours, entraînement et préparation aux entretiens au même endroit, pour les stages, alternances, VIE, "
      "CDD et CDI en banque, en gestion d'actifs, en hedge fund ou en trading, avec toutes les offres de "
      "postes réunies sur une seule page.",
      "Courses, practice and interview preparation in one place, for internships, apprenticeships, VIE, "
      "fixed-term and full-time roles in banks, asset management, hedge funds and trading firms, with every "
      "job offer gathered on a single page.")}</p>
<div class="vt-chiffres">
<div><b>{n['cours']}</b><span>{t("cours", "courses")}</span></div>
<div><b>{n['chapitres']}</b><span>{t("chapitres", "chapters")}</span></div>
<div><b>{n['quiz']}</b><span>{t("questions de quiz", "quiz questions")}</span></div>
<div><b>{n['entretiens']}</b><span>{t("questions d'entretien corrigées", "interview questions with answers")}</span></div>
<div><b>{n['brainteasers']}</b><span>brainteasers</span></div>
<div><b>{n['employeurs']}</b><span>{t("banques et fonds suivis pour les offres", "banks and funds tracked for job offers")}</span></div>
</div></div>""")
    with droite:
        with st.container(border=True):
            if compte.utilisateur():
                _bloc_abonnement()
            else:
                _bloc_connexion()
        if not compte.utilisateur():
            _tarifs()
        if compte._secret("app", "codes_acces"):
            with st.expander(t("J'ai un code d'accès", "I have an access code")):
                with st.form("code_acces"):
                    code = st.text_input(t("Code d'accès", "Access code"), type="password")
                    if st.form_submit_button(t("Entrer", "Enter"), width="stretch"):
                        if compte.verifier_code(code):
                            st.rerun()
                        st.error(t("Code incorrect.", "Wrong code."))

    _offres(n)

    st.header(t("Ce que tu vas pouvoir faire", "What you will be able to do"))
    atouts = [
        (t("Apprendre avec des cours clairs", "Learn with clear courses"),
         t("Marchés, actions, dérivés, options et Black-Scholes, taux, risques, produits structurés, matières "
           "premières, macro, finance quantitative et machine learning, avec des calculateurs interactifs.",
           "Markets, equities, derivatives, options and Black-Scholes, rates, risk, structured products, "
           "commodities, macro, quantitative finance and machine learning, with interactive calculators.")),
        (t("Un parcours sur mesure", "A tailored path"),
         t("Dis quel poste tu vises (« quant chez JP Morgan », « sales produits structurés à la Société Générale ») : "
           "l'application garde seulement ce qui t'est utile, dans le bon ordre.",
           "Say which role you are targeting (\"quant at JP Morgan\", \"structured products sales at Société "
           "Générale\"): the app keeps only what is useful to you, in the right order.")),
        (t("Réussir les entretiens", "Ace the interviews"),
         t(f"{n['entretiens']} questions techniques et comportementales avec corrigés, des brainteasers, "
           "du calcul mental chronométré et une partie culture générale sur les marchés. Les questions sont mises "
           "à jour très régulièrement avec celles posées en entretien à nos étudiants.",
           f"{n['entretiens']} technical and behavioural questions with model answers, brainteasers, timed "
           "mental maths and a general knowledge section on markets. Questions are updated very regularly with "
           "those asked to our students in their interviews.")),
        (t("Retenir sur la durée", "Remember for good"),
         t("Quiz par module, flashcards à répétition espacée et suivi de ta progression, sauvegardée dans ton compte.",
           "Quizzes for each module, spaced-repetition flashcards and progress tracking, saved in your account.")),
        (t("Des visios avec des pros (en option)", "Calls with professionals (optional)"),
         t("Réserve une visio avec quelqu'un qui travaille en banque ou dans un fonds : conseil CV, choix de "
           "métier ou d'établissement, entretien blanc.",
           "Book a video call with someone working in a bank or a fund: CV advice, choice of role or firm, "
           "mock interview.")),
        (t("30 stratégies d'options", "30 option strategies"),
         t("Chaque stratégie avec son payoff, ses scénarios et ses grecques, pour les questions de trading.",
           "Each strategy with its payoff, scenarios and Greeks, for trading questions.")),
    ]
    for ligne in range(0, len(atouts), 3):
        cols = st.columns(3)
        for i, (col, (titre, texte)) in enumerate(zip(cols, atouts[ligne:ligne + 3])):
            with col.container(border=True, height="stretch", key=f"case_atout_{ligne + i}"):
                st.markdown(f"**{titre}**")
                st.markdown(texte)

    st.header(t("Comment ça marche", "How it works"))
    c1, c2, c3 = st.columns(3)
    c1.markdown(t("**1. Crée ton compte**  \nAvec ton email et un mot de passe.",
                  "**1. Create your account**  \nWith your email and a password."))
    c2.markdown(t("**2. Choisis ta formule**  \nPaiement sécurisé par Stripe, résiliable à tout moment.",
                  "**2. Choose your plan**  \nSecure payment by Stripe, cancel at any time."))
    c3.markdown(t("**3. Dis-nous ton objectif**  \nTon parcours sur mesure est prêt, tu commences.",
                  "**3. Tell us your goal**  \nYour tailored path is ready, you can start."))

    st.header(t("Questions fréquentes", "FAQ"))
    for q, r in [
        (t("Puis-je résilier quand je veux ?", "Can I cancel whenever I want?"),
         t("Oui. Depuis l'application, « Gérer mon abonnement » ouvre ton espace Stripe : tu résilies en un clic et "
           "gardes l'accès jusqu'à la fin de la période payée.",
           "Yes. In the app, \"Manage my subscription\" opens your Stripe space: cancel in one click and keep access "
           "until the end of the paid period.")),
        (t("Le paiement est-il sécurisé ?", "Is payment secure?"),
         t("Le paiement se fait sur la page de Stripe, un des leaders du paiement en ligne. Tes coordonnées bancaires "
           "ne passent jamais par Finance Learning.",
           "Payment happens on Stripe's page, one of the leading online payment providers. Your card details never "
           "go through Finance Learning.")),
        (t("Pour quel niveau ?", "For which level?"),
         t("Du débutant (les cours partent des bases) jusqu'aux entretiens techniques de quant et de structuration.",
           "From beginners (courses start from the basics) up to technical quant and structuring interviews.")),
        (t("En quelle langue ?", "In which language?"),
         t("Tout le contenu existe en français et en anglais (sélecteur FR / EN en haut à droite).",
           "All the content is available in French and English (FR / EN switch at the top right).")),
    ]:
        with st.expander(q):
            st.markdown(r)

    liens = [(compte._secret("app", "url_mentions"), t("Mentions légales", "Legal notice")),
             (compte._secret("app", "url_cgv"), t("Conditions générales de vente", "Terms of sale")),
             (compte._secret("app", "url_confidentialite"), t("Confidentialité", "Privacy"))]
    liens = [f"[{nom}]({url})" for url, nom in liens if url]
    if liens:
        st.caption(" · ".join(liens))
