# Audit des modèles et protocole de benchmark T01

## État observé avant correction

- ComfyUI natif, révision `c5296d65ddca51fbef3d1dc226f47e720ab8a110`, version `v0.49.0-14-gc529d65d`.
- PyTorch ComfyUI `2.7.1`. Les journaux de génération indiquent `Device: mps`, VAE sur MPS en FP16 et modèle FLUX en BF16. Aucun message OOM ou NaN n’a été observé. La vérification PyTorch isolée de `doctor` a rapporté MPS indisponible, ce qui contredit le journal du processus ComfyUI; le benchmark conservera `/system_stats` et les dernières lignes du journal pour trancher dans le processus réel.
- Diffusion model FLUX.2 Klein 4B Base : `flux-2-klein-base-4b.safetensors`, 7 751 105 712 octets, poids safetensors BF16. SHA-256 observé : `9c5fed22b76baea749d88fc2abe3ad53245e7b21a0d353a762665eea00043b92`.
- Text encoder Qwen 3 4B : `qwen_3_4b.safetensors`, 8 044 982 048 octets, BF16 sur disque; ComfyUI le charge sur CPU en FP16.
- VAE `flux2-vae.safetensors`, 336 213 556 octets, tenseurs de stockage majoritairement FP32; ComfyUI l’exécute sur MPS en FP16.

## Cause des sorties refusées

Le workflow chargeait **FLUX.2 Klein Base**, mais utilisait `Flux2Scheduler: 4 steps` et `CFGGuider: 1`, réglages du modèle **Distilled**. Le workflow officiel Klein Base est donné à 20 étapes, guidance 5, résolution 1024², Euler et `Flux2Scheduler`; le template Distilled est celui qui utilise 4 étapes et guidance 1. Ce mélange est la cause technique principale du manque de détail et des formes faibles.

Le workflow injectait en plus l’icône T02 64×64, cadre compris, par `VAEEncode` puis `ReferenceLatent`. Le nœud n’exposait pas de force/poids de référence. Cette source trop petite et porteuse d’un autre sujet pouvait contaminer la silhouette et introduire du moiré. La génération n’était que 512² avant réduction. Enfin, Ollama transformait la demande en prompts chargés de bleu électrique et d’ondes, d’où les images monochromes et les sujets secondaires. Le post-traitement ajoutait un cadre générique arrondi qui ne correspond pas au cadre artistique attendu.

Les journaux ne montrent pas d’erreur de précision MPS ou de quantification : les poids sont BF16, pas FP8/INT8. Rien n’indique que MPS soit la cause principale des déformations. Il faudra néanmoins vérifier `/system_stats` et les traces MPS pendant les nouveaux runs, car le `doctor` et le log du processus ne donnent pas la même disponibilité MPS.

Mesures persistées des sorties refusées : T01 366 s / pic RSS 7 420 MB; T03 115 s / 3 537 MB; T04 106 s / 3 305 MB. Elles étaient faites en 512² et les seeds historiques n’étaient pas enregistrées.

## Paramètres des comparaisons

| Modèle | Poids et composants | Paramètres du benchmark sans référence | Référence |
|---|---|---|---|
| FLUX.2 Klein 4B Base | diffusion BF16, Qwen 3 4B, VAE FLUX.2 | 1024², Euler, `Flux2Scheduler`, 20 steps, guidance 5; génération texte-image sans denoise partiel | test A/B optionnel avec le nœud officiel `ReferenceLatent`, même prompt/seed |
| Z-Image Turbo | diffusion BF16, Qwen 3 4B en mode `lumina2`, VAE `ae.safetensors` | 1024², `res_multistep`, scheduler `simple`, 8 steps, CFG 1, AuraFlow shift 3, denoise 1 | aucun; le template officiel fourni est texte-image |
| DreamShaper XL 1.0 | checkpoint Diffusers FP16, 2 text encoders SDXL et VAE FP16 | 1024², sampler DEIS, 25 steps, guidance 7,5, denoise 1 | aucun dans le benchmark de base |

Le prompt demandé par l’utilisateur est transmis directement aux trois modèles. La seed commune est `20261216`. Le benchmark sauvegarde les poids utilisés avec tailles/SHA-256, la révision ComfyUI, le hash du workflow, les paramètres, la référence et son hash, le temps, le pic RSS, la mémoire système, `/system_stats`, les traces MPS et les PNG en 1024/64/32.

Les résultats sont écrits séparément sous `benchmarks/t01/<modèle>/<avec-ou-sans-référence>/`. Ils ne remplacent pas les images approuvées ni les anciennes sorties rejetées.

## Résultats benchmark T01 du 17 décembre 2026

Les quatre essais ont terminé à 1024², seed `20261216`. Les PNG bruts, sorties avec cadre, exports 64/32 et paramètres complets sont conservés dans chaque dossier `run.json`. La galerie est `benchmarks/t01/index.html`.

| Essai | Temps total | Pic RSS ComfyUI | Mémoire système utilisée au pic | Lecture visuelle |
|---|---:|---:|---:|---|
| FLUX.2 Klein Base, sans référence | 22 min 02 s | 2 578 MB | 19 200 MB | Fusée lisible, mais rendu très bleu/rose et trop stylisé par rapport à la référence. |
| Z-Image Turbo, sans référence | 17 min 15 s | 6 498 MB | 17 856 MB | Meilleur compromis visuel : fusée blanche/orange, pas de déformation évidente; pas encore validée à 32 px. |
| DreamShaper XL, sans référence | 5 min 25 s | 7 513 MB | 17 670 MB | Scène encombrée; la silhouette se confond avec plusieurs éléments au petit format. |
| FLUX.2 Klein Base, avec référence | 55 min 19 s | 6 726 MB | 19 979 MB | Pas de contamination évidente par la parabole, mais l’image reste fortement bleue/rose; le gain de style ne justifie pas le temps. |

L’export montre que le compteur RSS du processus sous-représente la mémoire unifiée occupée par MPS; il faut lire la mesure système et les traces ComfyUI avec ce chiffre. La génération FLUX avec référence a atteint 14 % de mémoire libre pendant le suivi. Aucune erreur OOM/NaN n’apparaît dans les journaux fournis.

Décision provisoire : Z-Image Turbo est le meilleur candidat de ce test, mais la génération complète reste suspendue à la validation visuelle humaine, notamment du rendu 32×32. Les quatre images sont encore des candidats de benchmark, pas des assets approuvés.

## Référence artistique et cadre

La référence `input/reference.png` est maintenant l’illustration carrée « Lunar Signal Dish Interface » (1254×1254). La miniature 64×64 précédente reste disponible comme `input/reference-thumbnail-64.png`. La planche `Solar System Mining Icon Catalogue.png` (1536×1024, plusieurs sujets et libellés) sert uniquement à l’inspection visuelle, pas au conditionnement IA. Le cadre est extrait localement vers `input/reference-frame.png` par un masque déterministe : le cadre métallique et son éclairage restent opaques, tandis que le centre et l’extérieur deviennent transparents. Le résultat conserve 1254×1254 et son canal alpha est contrôlé.

L’ancien `input/frame.png` générique n’est plus utilisé ni régénéré. La configuration pointe sur `input/reference-frame.png`. Le benchmark comparera T01 sans référence, puis avec la parabole de la référence afin de vérifier si le conditionnement contamine le sujet fusée.

## Licences

- FLUX.2 Klein 4B : Apache 2.0, commercialement utilisable.
- Z-Image Turbo : Apache 2.0, commercialement utilisable.
- DreamShaper XL 1.0 : sa carte indique OpenRAIL++; les restrictions d’usage de la licence SDXL/OpenRAIL s’appliquent aux dérivés. L’usage commercial reste soumis à ces restrictions.

## Références officielles

- [Carte FLUX.2 Klein 4B et licence Apache 2.0](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- [Workflow ComfyUI officiel FLUX.2 Klein texte-image](https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_flux2_klein_text_to_image.json)
- [Carte Comfy-Org Z-Image Turbo et licence Apache 2.0](https://huggingface.co/Comfy-Org/Z-Image-Turbo)
- [Workflow ComfyUI officiel Z-Image Turbo](https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_z_image_turbo.json)
- [Carte officielle DreamShaper XL 1.0](https://huggingface.co/Lykon/dreamshaper-xl-1-0)
- [Licence officielle SDXL OpenRAIL++-M](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md)
- [Documentation PyTorch MPS](https://docs.pytorch.org/docs/stable/notes/mps.html)
