# Solar System Mining — générateur local d’assets

Service isolé de l’application du jeu. Toutes les requêtes d’inférence restent sur la machine : Ollama pour les prompts, ComfyUI local pour les images. Les fichiers publiés ne sont remplacés qu’après validation explicite; les anciennes versions approuvées sont archivées.

## État de cette installation

- Catalogue copié depuis `../docs/conception/exports/arbre-technologique.json` : **45 technologies et 7 catégories**. `make setup` recopie le fichier source à chaque installation; le code ne contient pas la liste des technologies.
- Le Mac observé est ARM64, MacBook Air M2, macOS 26.6.2, 24 Go. Le générateur local utilise Python 3.12.12 et PyTorch 2.7.1; le doctor rapporte `mps_available: false` dans son environnement courant. Le Python système (3.15) est distinct de ces environnements.
- Le dernier `make doctor` confirme 343,5 Go libres, le catalogue valide (45 technologies, 7 catégories) et l’installation native de ComfyUI. Il n’a pas pu vérifier les services locaux Ollama, ComfyUI, n8n et FastAPI, car les connexions loopback sont refusées depuis la sandbox de développement. Docker est installé, mais son daemon est arrêté.
- La référence artistique `input/reference.png` est l’illustration carrée « Lunar Signal Dish Interface » (1254×1254). La miniature précédente est conservée séparément sous `input/reference-thumbnail-64.png`. La planche `input/Solar System Mining Icon Catalogue.png` sert à la comparaison visuelle; elle n’est pas envoyée au générateur car elle contient plusieurs icônes et du texte.
- Audit des anciennes sorties : le workflow chargeait FLUX.2 Klein **Base** avec 4 étapes et guidance 1, paramètres du workflow **Distilled**. Le modèle Base officiel utilise 20 étapes et guidance 5. Il utilisait aussi un T02 64×64 comme `ReferenceLatent`, puis ajoutait un cadre générique arrondi. Le workflow reste sur MPS, mais son prompt bleu et ses paramètres sous-échantillonnés expliquent faible détail, domination bleue et résultats abstraits.
- Les mesures des trois sorties refusées sont archivées dans SQLite : 366 s / 7,2 Go RSS pour T01, 115 s / 3,5 Go pour T03, 106 s / 3,2 Go pour T04. Leur seed et leur révision de workflow n’avaient pas été conservés; le benchmark T01 les enregistrera explicitement.

## Choix des modèles

| Modèle | Licence vérifiée | Image de référence | M2/24 Go | Décision |
|---|---|---|---|---|
| FLUX.2 Klein 4B | Apache 2.0, usage commercial permis | Oui, édition avec référence via `ReferenceLatent` | 22 min sans référence, 55 min avec; forte dominante bleue/rose | Gardé pour le test A/B, pas retenu provisoirement |
| FLUX.1 Schnell | Apache 2.0 | Principalement texte-image | Modèle 12B lourd; les versions FP8 posent des problèmes MPS. Quantification alternative ajoute une dépendance/nœud | Écarté pour ce Mac |
| Z-Image Turbo | Apache 2.0 | Variante Turbo ciblée texte-image; variantes édition séparées | 17 min 15 s, BF16, le plus proche visuellement de la cible sur T01 | Candidat provisoire, validation humaine requise |
| DreamShaper XL 1.0 / SDXL | OpenRAIL++ | Image-vers-image possible selon le workflow | 5 min 25 s; scène trop chargée à 32/64 px | Écarté provisoirement |

Le benchmark T01 terminé favorise provisoirement Z-Image Turbo : la fusée blanche/orange et son pas de tir sont les plus proches de la direction artistique, et l’essai a pris 17 min 15 s. Klein Base reste utile pour l’A/B de référence, mais l’image avec référence a pris 55 min 19 s sans gain visuel net et garde une dominante bleue/rose. DreamShaper est plus rapide mais trop chargé en petit format. Consulte la galerie `benchmarks/t01/index.html`; ne lance pas le catalogue complet avant la validation humaine des tailles 64/32.

Sources primaires : [carte FLUX.2 Klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), [workflow ComfyUI FLUX.2 Klein](https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_flux2_klein_text_to_image.json), [carte Z-Image Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo), [licence SDXL](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md), [licence FLUX.1 Schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell).

## Installation et commandes

L’installation ComfyUI se fait nativement sur macOS; aucun conteneur ComfyUI n’est créé. Elle installe uniquement le checkpoint Klein 4B base, son encodeur Qwen 3 4B et le VAE ComfyUI nécessaires (environ 15 Go). Ollama réutilise un modèle Qwen3-VL local si déjà installé, sinon récupère `qwen3-vl:4b`. Elle exige Python 3.12 ou 3.13, Git, curl et l’accès local à Ollama plus un accès Hugging Face. Le Python système observé (3.15) n’est pas utilisé pour ComfyUI.

```bash
cd solar-system-mining-v2-conception/asset-generator
cp .env.example .env
uv python install 3.12
make setup PYTHON="$(uv python find 3.12)"
make doctor
```

La génération de production n’utilise aucun fallback de référence. L’illustration haute résolution est configurée dans `input/reference.png`. Le cadre métallique angulaire est extrait localement vers `input/reference-frame.png` par `scripts/extract_frame.py`; le masque transparent garde le cadre et sa lumière, et retire la scène centrale et l’extérieur. `input/frame.png`, l’ancien cadre générique, n’est plus utilisé. Les anciennes sorties refusées ne sont pas promues.

Le benchmark local compare le même prompt T01 et la même seed sur FLUX.2 Klein Base, Z-Image Turbo BF16 et DreamShaper XL 1.0 FP16. Le modèle Z-Image reste texte-image; le test de contamination avec/sans image se fait sur Klein, qui possède une condition de référence native. Il sauvegarde l’original 1024, ses exports 64/32, la configuration, le temps et la mémoire sous `benchmarks/t01/`.

```bash
make benchmark-setup
make benchmark
make benchmark-gallery
```

Le setup télécharge environ 19 Go de poids Z-Image BF16 et DreamShaper XL FP16 depuis Hugging Face; Qwen 3 4B partagé et les fichiers Klein déjà présents sont réutilisés. DreamShaper XL est listé OpenRAIL++; SDXL/OpenRAIL impose des restrictions d’usage qui s’appliquent aux dérivés. Les poids Z-Image et Klein sont sous Apache 2.0.

Une fois la qualité du benchmark T01 examinée, relance d’abord les sorties rejetées T01/T03/T04 :

```bash
make preview
make gallery
```

Après validation visuelle de T01, T03 et T04, le catalogue complet se lance avec `make generate`. Les nouveaux fichiers apparaissent en statut `review`; la galerie les publie dans `assets/originals/`, `assets/64x64/` et `assets/32x32/` seulement après validation. Chaque sortie générée reste une seule image carrée, source 1024 px conservée, PNG Lanczos aux deux tailles. Les icônes déjà validées sont ignorées par `make generate`. `make regenerate ID=T02` crée un candidat à examiner et conserve l’original antérieur.

```text
make start       # API et ComfyUI liés à 127.0.0.1
make stop        # arrête les deux processus lancés ici
make test
make doctor
make preview     # démarre/attend l’API et ComfyUI, puis génère T01, T03, T04
make generate    # toutes les sorties manquantes
make resume
make status
make gallery
make regenerate ID=T02
```

`make doctor` affiche la connectivité, modèles Ollama, version PyTorch/MPS, catalogue, espace disque et mémoire. La file SQLite est en mode WAL. Avant de modifier la file, la génération vérifie Ollama et ComfyUI; si un service manque, elle indique `make start`. `make preview` démarre et attend l’API et ComfyUI automatiquement. Les réponses lentes d’Ollama ont jusqu’à 600 secondes; son prompt validé est réutilisé si ComfyUI échoue, afin d’éviter de refaire le travail Ollama lors d’un nouvel essai. Une seule image est soumise à ComfyUI à la fois; chaque tâche dispose de trois tentatives avec backoff exponentiel. Le statut `review` attend la validation dans la galerie. Temps et pic RSS du processus ComfyUI sont stockés avec la tâche.

## n8n

Importe `workflows/n8n.json`. Il comprend un déclencheur manuel et un webhook `POST /webhook/ssm-assets/generate`, interroge le service jusqu’à la fin et récupère le manifest final. Si n8n tourne dans Docker, définis `SSM_ASSET_API_URL=http://host.docker.internal:8000` dans son conteneur. S’il tourne directement sur macOS, remplace cette URL par `http://127.0.0.1:8000`. Garde les ports liés à loopback et n’ajoute aucune redirection Internet.

## Fichiers

- `input/` : catalogue, référence artistique haute résolution, planche de comparaison et cadre métallique transparent extrait localement.
- `workflows/n8n.json` et `workflows/comfyui-api.json` : exports importables.
- `data/tasks.sqlite3` : progression persistante et rapports de temps/mémoire.
- `assets/review/` : candidats non validés; `assets/history/` : versions approuvées précédentes.
- `manifest.json` et `gallery.html` : rapport et aperçu local aux tailles 64 et 32 px.
- `assets/asset-catalog.json` : catalogue dérivé synchronisé depuis l’arbre canonique; ses slugs, couleurs, chemins et statuts sont réconciliés à chaque rapport.
- `.env.example` : URLs locales. Aucun secret ou endpoint distant d’inférence.

Si Ollama est dans Docker, le nœud n8n doit joindre Ollama via `host.docker.internal:11434`. Le service API et ComfyUI restent sur macOS. L’API ne lie que `127.0.0.1`.
