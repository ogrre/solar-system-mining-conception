# Socle de l’alpha locale — décision de travail

**Statut : choix adopté pour prototyper et tester l’alpha en local.** Ce choix permet de construire une première tranche jouable ; il ne fige pas l’architecture de production ni le déploiement Dokploy.

## Projets séparés

- **Backend** : dépôt `solar-system-mining-backend`, application Rust créée avec le CLI officiel Laravel Rust. Laravel/PHP n’est pas utilisé dans ce premier essai.
- **Services locaux** : `docker-compose.yml` dans le backend pour l’API Laravel Rust, son worker, PostgreSQL, Redis et Kafka.
- **Frontend** : dépôt distinct `solar-system-mining-frontend`, Vue 3 + TypeScript + Vite, avec Bun pour installer les paquets, lancer le serveur de développement et construire les assets. Les composants et leurs variantes sont d’abord conçus dans Storybook. Le site statique sera hébergé sur Vercel.
- **Échange** : le frontend communique avec le backend par HTTP API. Le serveur Vite écoute sur `http://localhost:5173` et relaie localement `/api` vers le backend Laravel Rust sur `http://127.0.0.1:8000`.

Le starter officiel Laravel Rust contient encore une page de démonstration Inertia/React dans le backend. Elle ne constitue pas le frontend cible ; celui-ci est le projet Vue/Vite séparé.

Le frontend lit `VITE_API_BASE_URL` au moment du build. En local, sa valeur par défaut est vide : les requêtes utilisent `/api` et Vite les relaie vers le backend, sur la même origine que le navigateur. En production, renseigner l’origine HTTPS de l’API dans `VITE_API_BASE_URL` et autoriser les origines exactes du frontend dans `FRONTEND_ORIGINS`. Les sessions utilisent des cookies ; le frontend et l’API devront être configurés sur des domaines compatibles avec les règles de cookies du navigateur. Les environnements Preview Vercel doivent aussi être inscrits dans la liste CORS. Cette variable est publique une fois intégrée au bundle et ne peut contenir de secret. Vercel sert les fichiers `dist` et une réécriture SPA permet les routes profondes.

Storybook tourne en local sur `http://localhost:6006` et fournit le catalogue de composants avant la création de nouveaux écrans métier. Il n’est pas encore publié ; l’application reste le déploiement Vercel destiné aux joueurs.

Kafka est lancé dans Compose, mais aucun producteur ou consommateur de l’application ne l’utilise encore. La nécessité de Kafka et son rôle dans les événements de simulation seront éprouvés avec la boucle de jeu.

## Direction visuelle provisoire

L’interface vise un poste de gestion opérationnel, lisible et textuel : navigation par systèmes, contrats sous forme de tableaux, états de mission, ressources, recherches, files de travaux et journal d’événements. La densité d’information s’inspire des jeux de gestion spatiale et de *EVE Online* ; la progression incrémentale et l’automatisation évoquent *Universal Paperclips*.

La première maquette utilise des fonds ardoise, des bordures fines, des nombres en police monospace et quelques accents olive et bleu-gris. Elle n’utilise ni illustration ni animation. Ces choix visuels sont des pistes à valider pendant les tests de l’alpha, pas des contraintes définitives.

## Première tranche implémentée : compte et démarrage

Le frontend Vue et l’API permettent maintenant de créer un compte avec nom de dirigeant, adresse e-mail et nom d’entreprise. Le mot de passe est haché par Laravel Rust ; l’adresse doit être confirmée avant de démarrer une partie. L’inscription est limitée en fréquence et protégée par session et CSRF.

La confirmation utilise un lien signé. L’événement `AccountRegistered` déclenche le job `SendVerificationEmail`, puis l’e-mail de vérification est placé dans la file Redis. Le modèle d’e-mail reprend la palette sombre et l’accent olive du frontend. En configuration locale, `MAIL_MAILER=log` écrit le message rendu dans les logs du backend ; l’envoi à un fournisseur réel reste à configurer pour la production.

Après confirmation, le joueur peut démarrer sa première partie. Le backend enregistre une partie active liée à l’entreprise ; la requête est idempotente et ne crée pas de doublon. L’écran affiche uniquement ces données enregistrées. Les contrats, les ressources, les profils d’entreprise et les règles de simulation ne sont pas encore implémentés ; les choix de profil et les règles économiques restent à concevoir et valider.

Le frontend ne présente plus les anciens indicateurs fictifs. L’API expose `/api/auth/*` pour la session et la vérification, ainsi que `GET`/`POST /api/games` pour consulter ou démarrer une partie. Kafka reste lancé dans Compose mais n’est pas encore utilisé par le code de jeu. La communication entre Vercel et Dokploy devra être validée sur les domaines réels avant déploiement avec authentification par cookie.

La documentation du concept continue de distinguer les règles confirmées, les propositions de gameplay et les faits scientifiques.
