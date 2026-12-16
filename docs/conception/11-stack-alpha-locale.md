# Socle de l’alpha locale — décision de travail

**Statut : choix adopté pour prototyper et tester l’alpha en local.** Ce choix permet de construire une première tranche jouable ; il ne fige pas l’architecture de production ni le déploiement Dokploy.

## Projets séparés

- **Backend** : dépôt `solar-system-mining-backend`, application Rust créée avec le CLI officiel Laravel Rust. Laravel/PHP n’est pas utilisé dans ce premier essai.
- **Services locaux** : `docker-compose.yml` dans le backend pour l’API Laravel Rust, son worker, PostgreSQL, Redis et Kafka.
- **Frontend** : dépôt distinct `solar-system-mining-frontend`, Vue 3 + TypeScript + Vite, avec Bun pour installer les paquets, lancer le serveur de développement et construire les assets. Les composants et leurs variantes sont d’abord conçus dans Storybook. Le site statique sera hébergé sur Vercel.
- **Échange** : le frontend communique avec le backend par HTTP API. Le serveur Vite écoute sur `http://localhost:5173` et relaie localement `/api` vers le backend Laravel Rust sur `http://127.0.0.1:8000`.

Le starter officiel Laravel Rust contient encore une page de démonstration Inertia/React dans le backend. Elle ne constitue pas le frontend cible ; celui-ci est le projet Vue/Vite séparé.

Le frontend lit `VITE_API_BASE_URL` au moment du build. En local, sa valeur par défaut est `/api` et Vite relaie les appels vers `http://127.0.0.1:8000`, sans CORS local. Sur Vercel, chaque environnement Preview/Production doit recevoir l’URL HTTPS publique de l’API ; le backend Dokploy doit autoriser les origines frontend correspondantes en CORS. Cette variable est publique une fois intégrée au bundle et ne peut contenir de secret. Vercel sert les fichiers `dist` et une réécriture SPA permet les routes profondes. Le domaine public API et la stratégie same-origin/cookies pour l’authentification restent à définir avant la mise en place des sessions.

Storybook tourne en local sur `http://localhost:6006` et fournit le catalogue de composants avant la création de nouveaux écrans métier. Il n’est pas encore publié ; l’application reste le déploiement Vercel destiné aux joueurs.

Kafka est lancé dans Compose, mais aucun producteur ou consommateur de l’application ne l’utilise encore. La nécessité de Kafka et son rôle dans les événements de simulation seront éprouvés avec la boucle de jeu.

## Direction visuelle provisoire

L’interface vise un poste de gestion opérationnel, lisible et textuel : navigation par systèmes, contrats sous forme de tableaux, états de mission, ressources, recherches, files de travaux et journal d’événements. La densité d’information s’inspire des jeux de gestion spatiale et de *EVE Online* ; la progression incrémentale et l’automatisation évoquent *Universal Paperclips*.

La première maquette utilise des fonds ardoise, des bordures fines, des nombres en police monospace et quelques accents olive et bleu-gris. Elle n’utilise ni illustration ni animation. Ces choix visuels sont des pistes à valider pendant les tests de l’alpha, pas des contraintes définitives.

## État du prototype

L’écran initial contient une vue générale avec contrats, mission, recherche, indicateurs économiques et journal. Ces valeurs sont fictives et explicitement signalées dans l’interface. Le seul échange réel avec le backend vérifie `/api/version` pour afficher l’état de connexion ; les systèmes de jeu et leurs règles économiques ne sont pas encore implémentés.

Voir les instructions de lancement dans les README des projets backend et frontend. La documentation du concept continue de distinguer les règles confirmées, les propositions de gameplay et les faits scientifiques.
