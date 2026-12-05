# Mettre en place les comptes et les abonnements

L'application est maintenant fermée : un visiteur voit seulement la page de présentation. Pour entrer,
il crée un compte (email + mot de passe), paie un abonnement, et accède à tout.

- **Supabase** (gratuit pour commencer) gère les comptes : mots de passe chiffrés, email de confirmation,
  code « mot de passe oublié », et la sauvegarde de la progression de chaque abonné.
- **Stripe** gère le paiement : la page de paiement est celle de Stripe, aucune carte bancaire ne passe par l'app.

Tant que les clés ne sont pas renseignées, la page en ligne affiche « Les inscriptions ouvrent très bientôt »
et personne n'entre. Sur ton ordinateur, sans clés, tu gardes l'accès complet pour travailler.

---

## Étape 1 — Supabase (les comptes)

1. Crée un compte sur supabase.com puis **New project** (région : Europe, par exemple Paris ou Frankfurt).
   Note le mot de passe de la base dans un endroit sûr.
2. **Project Settings → API** : copie **Project URL** et la clé **anon public**.
3. **Authentication → URL Configuration** : dans **Site URL**, mets l'adresse de ton app
   (`https://finance-learning-j56ddfzbtsf99uzqpdzfkp.streamlit.app`).
4. **Mot de passe oublié (plus tard)** : Supabase ne permet de modifier ses emails qu'avec un service d'envoi
   personnel (SMTP, voir le point 7). Tant que ce n'est pas fait, l'onglet « Mot de passe oublié » de l'app
   affiche « bientôt disponible ». Une fois le SMTP branché : **Authentication → Emails → Templates →
   Magic Link**, remplace le contenu par `Ton code Finance Learning : {{ .Token }}`, puis ajoute
   `code_par_email = true` dans la partie `[supabase]` des Secrets.
5. **SQL Editor → New query**, colle ceci puis **Run** (table de la progression, chacun ne voit que la sienne) :

```sql
create table public.progression (
  user_id uuid primary key references auth.users(id) on delete cascade,
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);
alter table public.progression enable row level security;
create policy "lire sa progression" on public.progression for select using (auth.uid() = user_id);
create policy "créer sa progression" on public.progression for insert with check (auth.uid() = user_id);
create policy "modifier sa progression" on public.progression for update using (auth.uid() = user_id) with check (auth.uid() = user_id);
grant select, insert, update on public.progression to authenticated;
```

6. Toujours dans **SQL Editor**, la table des **demandes de visio** (chacun peut créer et voir les siennes ;
   toi, tu les vois toutes dans **Table Editor → demandes_visio**) :

```sql
create table public.demandes_visio (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  date timestamptz not null default now(),
  formule text not null,
  sujets jsonb,
  email text not null,
  situation text,
  message text,
  disponibilites text,
  statut text not null default 'nouvelle'
);
alter table public.demandes_visio enable row level security;
create policy "créer sa demande" on public.demandes_visio for insert with check (auth.uid() = user_id);
create policy "voir ses demandes" on public.demandes_visio for select using (auth.uid() = user_id);
grant select, insert on public.demandes_visio to authenticated;
```

   Pour traiter une demande : réponds par email avec des créneaux, puis envoie un **lien de paiement Stripe**
   (Stripe → Liens de paiement → Créer, un par formule : 25 €, 55 €, 89 €, ou tes prix). Change la colonne
   `statut` (par exemple `confirmée`, `payée`, `faite`) : la personne voit ce statut dans l'app.
   Les prix et les profils des pros se changent dans `visios.py`.

7. Plus tard, avant d'avoir beaucoup d'inscrits : l'envoi d'emails intégré à Supabase est très limité
   (quelques emails par heure). Branche un service d'envoi (Brevo, Resend…) dans
   **Authentication → Emails → SMTP Settings**.

## Étape 2 — Stripe (les paiements)

1. Crée un compte sur stripe.com. Reste en **mode test** (interrupteur en haut) tant que tu testes.
2. **Catalogue de produits → Ajouter un produit** « Finance Learning », avec **deux prix récurrents** :
   36,99 € par mois, et 99,99 € tous les 3 mois (dans Stripe : période de facturation « Personnalisée », tous les 3 mois). Copie l'**ID de chaque prix** (`price_...`).
3. **Paramètres → Facturation → Portail client** : active-le et autorise la résiliation
   (c'est la page qu'ouvre « Gérer mon abonnement »).
4. **Développeurs → Clés API** : copie la **clé secrète** (`sk_test_...`).

## Étape 3 — Renseigner les clés

Le modèle est dans `secrets.exemple.toml`.

- **En ligne** : share.streamlit.io → ton app → **⋮ → Settings → Secrets** → colle le contenu du modèle rempli
  → **Save**. Mets ton email dans `acces_offert` pour entrer sans payer.
- **En local** (facultatif) : copie le modèle dans `.streamlit/secrets.toml`. Ce fichier ne doit **jamais**
  aller sur GitHub (il est dans `.gitignore`).

## Étape 4 — Tester

1. Ouvre l'app en navigation privée, crée un compte avec une autre adresse, confirme l'email.
2. Choisis une formule et paie avec la carte de test Stripe `4242 4242 4242 4242`, une date future,
   n'importe quel code à 3 chiffres.
3. Reviens sur l'onglet de l'app → **J'ai payé : accéder à l'app**.
4. Essaie « Gérer mon abonnement » → résilier, et « Mot de passe oublié ».

Quand tout marche : passe Stripe en **mode live**, crée le produit et les prix en live, et remplace dans les
Secrets la clé `sk_test_` par la `sk_live_` et les deux `price_...`.

## Avant d'encaisser de l'argent (à vérifier, je ne suis pas juriste)

- **Statut** : pour vendre, il faut une structure (par exemple une micro-entreprise) ; Stripe la demande
  pour activer le mode live.
- **Documents obligatoires** pour une vente en ligne en France : mentions légales, conditions générales de
  vente (avec le droit de rétractation de 14 jours et ses exceptions pour le contenu numérique),
  politique de confidentialité (RGPD : tu stockes des emails). Mets leurs liens dans les Secrets
  (`url_cgv`, `url_mentions`, `url_confidentialite`) : ils s'affichent en bas de la page.
- **Hébergement** : vérifie que les conditions de Streamlit Community Cloud autorisent une app payante ;
  sinon, l'app se déploie telle quelle sur un hébergeur payant (Render, Railway…).

## À savoir

- Si on recharge la page (F5), il faut se reconnecter : la connexion vit dans l'onglet.
- La progression d'un abonné est sauvegardée dans son compte et revient à la connexion suivante.
- L'abonnement est revérifié auprès de Stripe à la connexion puis toutes les 15 minutes : un abonné qui
  résilie garde l'accès jusqu'à la fin de la période payée.
