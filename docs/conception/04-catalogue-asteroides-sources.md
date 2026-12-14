# Catalogue des astéroïdes et sources externes

Liens fournis par l'utilisateur, conservés le 10 décembre 2026. Document de préparation : aucun catalogue importé ni connecteur développé. Conserver les URL d'origine même si un accès échoue ou si une autre adresse est utilisée ultérieurement.

## Références conservées

### A1 — ESA NEO Coordination Centre : accès automatisé

URL d'origine : https://neo.ssa.esa.int/computer-access

Page consultée. Elle documente des accès HTTPS GET sans authentification, retournant des fichiers texte : listes d'objets, catalogues d'éléments orbitaux, approches proches et informations d'incertitude. L'interface est annoncée expérimentale et susceptible de changer.

Usage envisagé : identifiants, noms, orbites et époque des éléments pour les cibles du jeu. La couverture du NEOCC ne doit pas être assimilée à un catalogue exhaustif du système solaire. Elle ne constitue pas un inventaire de ressources minières.

Points d'entrée documentés à étudier lors de l'import futur :

- Liste des NEA : https://neo.ssa.esa.int/PSDB-portlet/download?file=allneo.lst
- Éléments orbitaux képlériens : https://neo.ssa.esa.int/PSDB-portlet/download?file=neo_kc.cat
- Liste des objets non-NEA suivis : https://neo.ssa.esa.int/PSDB-portlet/download?file=not_neas.lst

Ces fichiers n'ont pas été téléchargés dans cette étape.

### A2 — PDS Small Bodies Node : archives à explorer

URL d'origine : https://pdssbn.astro.umd.edu/index.shtml

Lien conservé pour rechercher les jeux de données sur les petits corps et compléter leurs caractéristiques physiques et observations. La page n'a pas pu être ouverte par l'outil de consultation, y compris via la racine du site : son contenu et les collections précises restent à vérifier. Aucun schéma, champ disponible ou mode d'accès n'est présumé confirmé.

Prochaine étape : identifier les collections adaptées, leurs références pérennes, leurs versions, les objets couverts et leurs conditions de réutilisation avant toute sélection ou import.

### A3 — DLR : CALLISTO et lanceurs réutilisables

URL d'origine : https://elib.dlr.de/223187/

Titre vérifié sur la notice : *CALLISTO: on the design and development of a reusable first stage demonstrator*, Sven Krummen et al., 2026, CEAS Space Journal.

DOI : https://doi.org/10.1007/s12567-026-00710-6

La notice et son résumé concernent un démonstrateur d'étage réutilisable à décollage et atterrissage verticaux, développé en coopération JAXA/CNES/DLR. Ils abordent conception, guidage, dynamique d'atterrissage et préparation des essais. Le PDF complet n'a pas été analysé ici.

Usage envisagé : enrichir T42 (qualification en vol) et T45 (récupération et remise en vol). Cette référence appartient aux technologies de lancement ; elle n'apporte pas de catalogue d'astéroïdes. Ne pas convertir les objectifs d'un démonstrateur en performances commerciales garanties.

## Structure proposée pour le futur catalogue

Chaque objet aura un identifiant interne stable et ses désignations externes ; le nom seul ne servira pas à fusionner deux entrées. Conserver, pour chaque donnée scientifique : source, identifiant du jeu de données, version, date de consultation, unité, méthode et incertitude lorsqu'elles existent.

| Groupe | Informations recherchées | Règle de conception |
|---|---|---|
| Identité | Numéro, désignation provisoire, nom, alias, catégorie | Conserver les correspondances et gérer les doublons |
| Orbite | Éléments, époque, référentiel, échelle de temps, incertitude | Ne pas mélanger des éléments d'époques différentes ; trajectoires détaillées ultérieures |
| Propriétés physiques | Diamètre, albédo, rotation, forme, masse ou densité si documentées | Distinguer mesure, estimation et absence de donnée |
| Composition | Spectres, taxonomie, observations de mission | Une classe spectrale ne suffit pas à fixer un tonnage exploitable |
| Couche de jeu | Ressources supposées, difficulté, rendement, découverte par prospection | Hypothèses de gameplay séparées des données scientifiques |

Proposition : construire un petit échantillon documenté avant d'élargir le catalogue. Garder un instantané versionné pour la cohérence d'une partie, plutôt que modifier silencieusement les cibles à chaque actualisation externe. Les futures sources supplémentaires seront ajoutées ici avec leur rôle et leur état de vérification.

Aucune valeur économique, teneur exploitable ou durée de voyage n'est déduite automatiquement d'un diamètre, d'une orbite ou d'un passage proche. Ces paramètres nécessitent des hypothèses et des études distinctes.
