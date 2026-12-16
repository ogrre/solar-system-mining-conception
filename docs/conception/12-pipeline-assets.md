# Pipeline d’illustrations et fichiers de référence

## Sources canoniques

- `docs/conception/exports/arbre-technologique.json` est le catalogue canonique des 45 nœuds de jeu provisoires et de leurs 7 catégories. Le générateur en reçoit une copie locale dans `asset-generator/input/arbre-technologique.json` pendant `make setup`.
- `assets/arbre-technologique.json` est une copie de travail maintenue par le générateur. Elle doit être régénérée depuis l’export canonique, pas éditée indépendamment.
- `assets/asset-catalog.json` est le manifeste visuel dérivé : identifiants, libellés, catégorie, prompt de base, état de validation et chemins de fichiers. Le générateur le reconstruit avec `make setup` ou `make gallery`.
- `icons/technologies/` contient les illustrations validées conservées par le projet. Le nommage attendu par l’import est `<ID>-32.png` et `<ID>-64.png`. T02 est l’icône existante d’amorçage ; elle est recopiée dans les sorties locales à la préparation du générateur.

L’inventaire scientifique des 149 entrées dans `docs/conception/06-inventaire-technologies-sources.*` n’est pas encore le catalogue de 45 nœuds jouables. Le pipeline d’illustration consomme l’export de l’arbre provisoire, pas directement toutes les lignes documentaires.

## Périmètre du générateur à versionner

`asset-generator/` conserve le code Python, les tests, les workflows ComfyUI/n8n, les paramètres, les prompts, la documentation de benchmark, les références artistiques du projet et le benchmark T01. Les candidats `assets/review/` restent explicitement en attente de validation humaine. Ils ne sont pas des icônes approuvées pour l’interface.

Le fichier `asset-generator/.gitignore` exclut les données de travail locales : le clone ComfyUI, les poids, les environnements Python, la base SQLite, les journaux, les images temporaires et les copies générées du catalogue. `scripts/setup_comfyui.py` clone ComfyUI et récupère les seuls modèles nécessaires au poste local. Le dépôt de conception ne contient donc pas les 36 Go d’installation locale.

## Repères dans le pipeline

| Fichier | Rôle |
| --- | --- |
| `asset-generator/Makefile` | Installation, diagnostic local, démarrage des services et commandes de génération/benchmark. |
| `asset-generator/src/ssm_assets/core.py` | Catalogue, file de génération, appels locaux Ollama/ComfyUI, export des tailles et manifeste. |
| `asset-generator/scripts/setup_comfyui.py` | Installation native ComfyUI sur Apple Silicon et téléchargement explicite des poids configurés. |
| `asset-generator/scripts/import_legacy_icons.py` | Import des icônes déjà validées depuis `icons/technologies/`. |
| `asset-generator/scripts/sync_asset_catalog.py` | Synchronisation des catégories, métadonnées et états visuels vers `assets/asset-catalog.json`. |
| `asset-generator/docs/model-audit.md` et `asset-generator/benchmarks/t01/` | Protocole, mesures et rendus comparatifs qui motivent le choix provisoire du modèle. |
| `asset-generator/workflows/` | Graphes ComfyUI exportés et workflow d’orchestration n8n. |
| `asset-generator/input/reference.png` et `reference-frame.png` | Direction artistique de référence et cadre transparent extrait. |

Le benchmark conclut seulement que Z-Image Turbo est le meilleur candidat parmi les essais T01 réalisés. Sa sortie et celles des autres modèles restent à examiner à 32 px avant toute promotion dans `icons/`.
