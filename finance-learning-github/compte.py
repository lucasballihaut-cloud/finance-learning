"""Comptes (email + mot de passe) et abonnements payants.

- Les comptes sont gérés par **Supabase Auth** : les mots de passe ne passent jamais par notre code en clair
  au-delà de l'envoi à Supabase, qui les stocke chiffrés, envoie l'email de confirmation et les codes de connexion.
- Les paiements passent par **Stripe Checkout** (page de paiement hébergée par Stripe) : aucun numéro de carte
  ne transite par l'application. Un abonnement est « actif » si Stripe a un abonnement actif pour l'email du compte.
- La progression de chaque abonné est enregistrée dans une table Supabase `progression`.

Toutes les clés sont lues dans les secrets Streamlit (.streamlit/secrets.toml en local, « Secrets » en ligne),
jamais dans le code ni sur GitHub. Voir GUIDE_ABONNEMENTS.md.
"""
import hmac
import time

import streamlit as st

import progression as prog
from i18n import t

ETATS_ACTIFS = {"active", "trialing", "past_due"}  # past_due : quelques jours de grâce si un prélèvement échoue
VERIF_ABONNEMENT = 15 * 60  # on revérifie l'abonnement auprès de Stripe toutes les 15 minutes


# ---------------------------------------------------------------- configuration

def _secret(section, cle, defaut=None):
    try:
        return st.secrets[section][cle]
    except Exception:  # pas de fichier de secrets, ou clé absente
        return defaut


def configure():
    """True si les comptes (Supabase) sont configurés : on peut créer un compte et se connecter."""
    return bool(_secret("supabase", "url") and _secret("supabase", "anon_key"))


def code_par_email():
    """True quand le modèle d'email Supabase envoie un code à 6 chiffres (il faut un SMTP personnalisé)."""
    return bool(_secret("supabase", "code_par_email", False))


def paiement_configure():
    """True si les abonnements (Stripe) sont configurés. Sans Stripe, seuls les accès offerts entrent."""
    return bool(_secret("stripe", "secret_key") and _secret("stripe", "prix_mensuel")
                and _secret("stripe", "prix_trimestriel"))


def url_app():
    return _secret("app", "url", "http://localhost:8502").rstrip("/")


def mode_developpement():
    """Sur ton ordinateur, sans clés configurées : accès complet pour développer."""
    return not prog.WEB and not configure()


def _supabase():
    """Un client Supabase par visiteur (il garde la session de connexion de ce visiteur seulement)."""
    if "sb" not in st.session_state:
        from supabase import create_client
        st.session_state["sb"] = create_client(_secret("supabase", "url"), _secret("supabase", "anon_key"))
    return st.session_state["sb"]


def _stripe():
    import stripe
    stripe.api_key = _secret("stripe", "secret_key")
    return stripe


# ---------------------------------------------------------------- état du visiteur

def utilisateur():
    """{'id', 'email'} du visiteur connecté, ou None."""
    return st.session_state.get("utilisateur")


def _ouvrir_session(user):
    meta = getattr(user, "user_metadata", None) or {}
    st.session_state["utilisateur"] = {"id": user.id, "email": (user.email or "").lower(),
                                       "prenom": (meta.get("prenom") or "").strip(),
                                       "nom": (meta.get("nom") or "").strip()}
    st.session_state.pop("abonnement", None)
    charger_progression()


def deconnecter():
    try:
        _supabase().auth.sign_out()
    except Exception:
        pass
    for cle in ["utilisateur", "abonnement", "sb", "acces_code", prog.SESSION_KEY]:
        st.session_state.pop(cle, None)


# ---------------------------------------------------------------- comptes

def _message_erreur(err):
    texte = str(err).lower()
    print(f"[compte] erreur Supabase : {err!r}", flush=True)  # visible dans « Manage app → logs » sur Streamlit
    if "invalid api key" in texte or "no api key" in texte or "jwt" in texte or "name or service not known" in texte \
            or "nodename nor servname" in texte or "connecterror" in texte or "failed to resolve" in texte:
        return t("Le service de comptes est mal configuré (URL ou clé Supabase dans les Secrets).",
                 "The account service is misconfigured (Supabase URL or key in the Secrets).")
    if "sending" in texte and "email" in texte:
        return t("L'email de confirmation n'a pas pu être envoyé (limite d'envoi atteinte). Réessaie dans une heure.",
                 "The confirmation email could not be sent (sending limit reached). Try again in an hour.")
    if "email" in texte and "invalid" in texte:
        return t("Cette adresse email n'est pas acceptée. Vérifie-la ou utilise une autre adresse.",
                 "This email address is not accepted. Check it or use another one.")
    if "invalid login" in texte or "invalid credentials" in texte:
        return t("Email ou mot de passe incorrect.", "Wrong email or password.")
    if "not confirmed" in texte:
        return t("Confirme d'abord ton adresse : clique sur le lien reçu par email.",
                 "Confirm your address first: click the link in the email you received.")
    if "already registered" in texte or "already exists" in texte:
        return t("Un compte existe déjà avec cet email : connecte-toi.", "An account already exists with this email: sign in.")
    if "password" in texte and ("least" in texte or "short" in texte or "weak" in texte):
        return t("Mot de passe trop faible : au moins 8 caractères, avec lettres et chiffres.",
                 "Password too weak: at least 8 characters, with letters and digits.")
    if "rate limit" in texte or "too many" in texte or "security purposes" in texte:
        return t("Trop de tentatives : réessaie dans quelques minutes.", "Too many attempts: try again in a few minutes.")
    if "token" in texte and ("expired" in texte or "invalid" in texte):
        return t("Code incorrect ou expiré.", "Wrong or expired code.")
    return t("Une erreur est survenue, réessaie.", "Something went wrong, please try again.")


def inscrire(email, mot_de_passe, prenom="", nom=""):
    """Crée le compte (le prénom est gardé dans le profil Supabase). Renvoie (ok, message)."""
    try:
        rep = _supabase().auth.sign_up({"email": email.strip().lower(), "password": mot_de_passe,
                                        "options": {"email_redirect_to": url_app(),
                                                    "data": {"prenom": prenom.strip()[:40], "nom": nom.strip()[:60]}}})
    except Exception as err:
        return False, _message_erreur(err)
    if rep.session:  # confirmation par email désactivée dans Supabase : connecté tout de suite
        _ouvrir_session(rep.user)
        return True, ""
    return True, t("Compte créé ! Clique sur le lien de confirmation reçu par email, puis connecte-toi.",
                   "Account created! Click the confirmation link sent by email, then sign in.")


def connecter(email, mot_de_passe):
    try:
        rep = _supabase().auth.sign_in_with_password({"email": email.strip().lower(), "password": mot_de_passe})
    except Exception as err:
        return False, _message_erreur(err)
    _ouvrir_session(rep.user)
    return True, ""


def envoyer_code(email):
    """Mot de passe oublié, étape 1 : envoie un code à 6 chiffres par email (seulement si le compte existe)."""
    try:
        _supabase().auth.sign_in_with_otp({"email": email.strip().lower(), "options": {"should_create_user": False}})
    except Exception as err:
        if "signups not allowed" in str(err).lower() or "not found" in str(err).lower():
            return True, ""  # on ne révèle pas si un compte existe
        return False, _message_erreur(err)
    return True, ""


def nouveau_mot_de_passe(email, code, mot_de_passe):
    """Mot de passe oublié, étape 2 : vérifie le code puis enregistre le nouveau mot de passe."""
    try:
        rep = _supabase().auth.verify_otp({"email": email.strip().lower(), "token": code.strip(), "type": "email"})
        _supabase().auth.update_user({"password": mot_de_passe})
    except Exception as err:
        return False, _message_erreur(err)
    _ouvrir_session(rep.user)
    return True, ""


# ---------------------------------------------------------------- abonnement (Stripe)

def _client_stripe(email):
    clients = _stripe().Customer.list(email=email, limit=10).data
    return clients


def verifier_code(code):
    """Code d'accès privé (secrets : app.codes_acces) : ouvre l'app sans compte, pour toi et tes proches."""
    essais = st.session_state.get("essais_code", 0)
    if essais >= 5:  # limite les essais au hasard
        return False
    codes = [str(c) for c in _secret("app", "codes_acces", [])]
    ok = any(hmac.compare_digest(code.strip(), c) for c in codes if c)
    st.session_state["essais_code"] = 0 if ok else essais + 1
    if ok:
        st.session_state["acces_code"] = True
    return ok


def abonnement_actif(forcer=False):
    """True si le visiteur a un abonnement actif, un accès offert, ou a saisi un code d'accès valide."""
    if st.session_state.get("acces_code"):
        return True
    u = utilisateur()
    if not u:
        return False
    if u["email"] in [e.lower() for e in _secret("app", "acces_offert", [])]:
        return True
    if not paiement_configure():
        return False
    cache = st.session_state.get("abonnement")
    if cache and not forcer and time.time() - cache["verifie"] < VERIF_ABONNEMENT:
        return cache["actif"]
    actif = False
    try:
        for client in _client_stripe(u["email"]):
            abonnements = _stripe().Subscription.list(customer=client.id, status="all", limit=20).data
            if any(a.status in ETATS_ACTIFS for a in abonnements):
                actif = True
                break
    except Exception:
        # Stripe injoignable : on garde le dernier résultat connu plutôt que de bloquer un abonné
        return bool(cache and cache["actif"])
    st.session_state["abonnement"] = {"actif": actif, "verifie": time.time()}
    return actif


def lien_paiement(formule):
    """Crée une page de paiement Stripe pour la formule « mensuel » ou « trimestriel » et renvoie son adresse."""
    u = utilisateur()
    stripe = _stripe()
    clients = _client_stripe(u["email"])
    params = dict(
        mode="subscription",
        line_items=[{"price": _secret("stripe", f"prix_{formule}"), "quantity": 1}],
        success_url=url_app() + "/?paiement=ok",
        cancel_url=url_app() + "/?paiement=annule",
        client_reference_id=u["id"],
        allow_promotion_codes=True,
        locale="fr" if st.session_state.get("lang", "fr") == "fr" else "en",
    )
    if clients:
        params["customer"] = clients[0].id
    else:
        params["customer_email"] = u["email"]
    return stripe.checkout.Session.create(**params).url


def lien_gestion():
    """Espace client Stripe : changer de carte, de formule, ou résilier. None si pas encore client."""
    if not paiement_configure():
        return None
    clients = _client_stripe(utilisateur()["email"])
    if not clients:
        return None
    return _stripe().billing_portal.Session.create(customer=clients[0].id, return_url=url_app()).url


# ---------------------------------------------------------------- progression par compte (table Supabase)

def charger_progression():
    u = utilisateur()
    if not u or not prog.WEB:
        return
    try:
        rep = _supabase().table("progression").select("data").eq("user_id", u["id"]).execute()
        data = rep.data[0]["data"] if rep.data else prog.empty()
        st.session_state[prog.SESSION_KEY] = prog.normalize(data)
    except Exception:
        st.session_state.setdefault(prog.SESSION_KEY, prog.empty())


def sauver_progression(data):
    u = utilisateur()
    if not u or "sb" not in st.session_state:
        return
    try:
        _supabase().table("progression").upsert({"user_id": u["id"], "data": data}).execute()
    except Exception:
        pass  # la progression reste dans la session ; on réessaiera à la prochaine sauvegarde


prog.SAUVEGARDE_DISTANTE = sauver_progression
