# Premier arbre technologique — v0.1

Il s'agit d'un graphe de capacités : plusieurs prérequis peuvent converger. Toutes les dépendances sont des choix de conception proposés, non des conclusions des articles. « ET » est implicite dans une liste ; « OU » indique une alternative. Un déblocage exige aussi financement, équipement livré et qualification : connaître un procédé ne crée pas une usine.

Statuts : **D** = principe ou famille décrit dans le corpus, sans garantie de maturité industrielle ; **E** = extrapolation pour son emploi dans le jeu ; **P** = proposition à sourcer ; **F** = spéculation de fin de jeu. Source « — » = aucune preuve attribuée à ce stade.

| ID | Capacité à débloquer | Prérequis | Effet et contrainte principale | Statut / source |
|---|---|---|---|---|
| T01 | Catalogue de services de lancement et fret | Société créée ; disponible immédiatement | Plusieurs offres déjà qualifiées ; capacité, destination et budget limités | E / S3 p. 1 |
| T02 | Avionique et communications de mission | T01 | Contrôle d'une sonde ; disponibilité des liaisons | D / S5 p. 1 |
| T03 | Alimentation et gestion thermique | T01 | Alimente les équipements ; énergie et chaleur limitent le débit | E / S1 p. 1 |
| T04 | Prospection lunaire | T02, T03 | Carte de ressources et incertitude sur le gisement | E / S1 pp. 2–5 |
| T05 | Livraison et installation robotique | T04 | Installer un site ; fret et qualification | P / — |
| T06 | Protection contre poussière et maintenance | T05 | Tenue dans le temps ; pièces importées | P / — |
| T07 | Réseau énergétique local et réserves | T03, T05 | Production durable sous profil d'éclairement ; stockage dimensionné | E / S1 p. 1 |
| T08 | Excavation et préparation du régolithe | T06, T07 | Alimente les procédés ; usure et composition | E / S1 pp. 4–9 |
| T09 | Extraction thermique de glace | T08, gisement glacé confirmé | Eau brute ; ressource locale et chaleur nécessaires | D / S1 pp. 4–5 |
| T10 | Purification et stockage de l'eau | T09 | Eau utilisable ou vendable ; qualité et capacité | E / S1 pp. 4–5 |
| T11 | Électrolyse de l'eau | T10 | Oxygène et hydrogène ; consommation d'eau et d'énergie | D / S1 p. 4 |
| T12 | Réduction du régolithe par hydrogène | T08, hydrogène importé OU T11 | Eau intermédiaire puis récupération d'oxygène ; recyclage du réactif | D / S1 pp. 4–7 |
| T13 | Électrolyse du régolithe fondu | T08, énergie haute puissance qualifiée | Oxygène et produits métalliques ; haute température et tenue des matériaux | D / S1 pp. 6–7 |
| T14 | Réduction carbothermique | T08, réactifs carbonés importés | Autre filière d'oxygène ; réactifs et chaleur | D / S1 p. 7 |
| T15 | Conditionnement de l'oxygène | T11 OU T12 OU T13 OU T14 | Lot livré conforme ; purification, stockage et contrôle qualité | E / S1 pp. 6–7 |
| T16 | Cryogénie et transfert d'ergols | T15, T07 | Ravitaillement ; refroidissement, pertes et interfaces | E / S3 p. 1 |
| T17 | Construction par frittage | T08 | Surfaces et éléments locaux ; qualification mécanique | D / S1 pp. 8–9 |
| T18 | Valorisation des coproduits métalliques | T13 | Matière utilisable ; séparation et qualité à démontrer | E / S1 pp. 6–7 |
| T19 | Atelier de pièces simples | T17, T18 | Réduit certaines importations ; pas d'électronique produite localement | E / S1 p. 1 |
| T20 | Diagnostic embarqué | T02, T06 | Détection de défauts ; calcul, capteurs et validation | E / S5, S7 p. 1 |
| T21 | Autonomie locale supervisée | T20 | Moins d'interventions ; limites de sûreté et d'énergie | E / S7 p. 1 |
| T22 | Coordination de robots | T21 | Plusieurs unités coopèrent ; communications et pannes communes | E / S8 p. 1 |
| T23 | Interfaces orbitales standardisées | T02 | Modules compatibles ; qualification des connexions | D / S6 p. 1 |
| T24 | Assemblage et dépôt orbital | T23, T16 | Réseau logistique ; chantier et entretien | E / S6, S3 p. 1 |
| T25 | Prospection d'astéroïdes | T02, T03 | Choix de cible et estimation des ressources | P / — |
| T26 | Ancrage et collecte en faible gravité | T25, T21 | Matière confinée ; forces de réaction et poussière | P / — |
| T27 | Traitement des volatils astéroïdaux | T26, cible adaptée | Eau pour clients spatiaux ; composition variable | P / — |
| T28 | Tri et traitement métallique astéroïdal | T26, cible adaptée | Produits métalliques ; marché et coût du retour à établir | P / — |
| T29 | Fret interplanétaire électrique solaire | T02, T03 | Transport économe en ergols ; puissance et durée limitantes | P / — |
| T30 | Réacteur de fission et radiateurs | T20, T23 | Puissance indépendante de l'éclairement ; masse et refroidissement | E / S4 p. 1 |
| T31 | Propulsion nucléaire électrique | T30, propulsion électrique qualifiée (T29) | Missions énergivores ; faible accélération et masse système | E / S4 p. 1 |
| T32 | Propulsion nucléaire thermique | T16, réacteur propulsif spécifiquement qualifié | Forte poussée ; hydrogène, protections et essais dédiés | E / S4 p. 1 |
| T33 | Reconnaissance et fret martiens | T02, T03, transport martien acheté OU T29 | Déployer une mission préparatoire ; fenêtre et atterrissage | P / — |
| T34 | Eau et oxygène martiens | T33, énergie locale qualifiée | Production locale ; gisement et procédé spécifiques à valider | P / — |
| T35 | Habitat et support-vie | T34, systèmes habités importés et qualifiés | Présence humaine ; secours, recyclage et réserves | P / S2 à dépouiller |
| T36 | Agriculture contrôlée | T35 | Réduction d'une partie du fret alimentaire ; eau, lumière et nutriments | P / — |
| T37 | Industrie martienne diversifiée | T35, atelier adapté qualifié | Extension de colonie ; dépendances terrestres persistantes | P / — |
| T38 | Propulsion à fusion | T31, démonstrateur à bilan système positif | Extension très lointaine ; masse, chaleur et confinement | F / S4 p. 1 |
| T39 | Intégration terrestre de lanceurs | T01, bureau d'études et composants achetés qualifiés | Concevoir sa gamme ; interfaces et compétences | P / — |
| T40 | Qualification de moteurs et structures | T39, bancs d'essai financés | Maîtrise industrielle ; essais, matériaux et contrôle qualité | E / S3 p. 1 ; progression proposée |
| T41 | Usine de fabrication de fusées | T40, usine construite et approvisionnée | Produire des lanceurs ; cadence, travail et fonds immobilisés | P / — |
| T42 | Qualification en vol du lanceur | T41, pas de tir compatible loué, équipe d'opérations | Démontrer la capacité ; campagnes d'essais et coût des vols | P / — |
| T43 | Acquisition et adaptation d'un pas de tir | T42, site acquis et moyens sol qualifiés | Infrastructure propre ; maintenance, compatibilité et cadence | P / — |
| T44 | Lancements commerciaux en propre | T42, pas de tir loué OU T43 | Lancer ses charges et vendre du fret ; coûts complets et demande limitée | P / — |
| T45 | Récupération et remise en vol | T44, systèmes de récupération qualifiés et atelier adapté | Réutilisation ; inspection, durée de vie et délai de remise en état | E / S3 p. 1 ; progression proposée |

Les conditions non numérotées sont des jalons de qualification ou des achats, à détailler en fiches ; elles ne sont pas des technologies implicites supposées gratuites. T12 peut démarrer avec de l'hydrogène importé : aucune boucle obligatoire T11→T12→T11. Les filières T12–T14 sont alternatives et ne doivent pas toutes être recherchées.

## Accès commercial et maîtrise interne

T01 est acquis dès le départ. Les équipements et services qualifiés associés à T02–T05 peuvent être achetés pour la première mission ; leurs prérequis organisent les capacités disponibles, sans imposer une recherche initiale. T39–T45 concernent la maîtrise interne et les infrastructures propres. Cette branche terrestre ne dépend ni de la métallurgie lunaire ni d'une production locale d'ergols : composants, matériaux et ergols peuvent être achetés sur Terre.

Les premières offres, les critères de choix et le parcours de démarrage sont décrits dans [le cadrage](01-cadrage.md). Les appellations fictives n'impliquent aucune performance technique réelle.

## Vue des grandes branches

```mermaid
flowchart TD
  A[Services terrestres] --> B[Prospection lunaire]
  A --> O[Intégration et qualification de lanceurs]
  O --> P[Usine et essais en vol sur site loué]
  P --> Q[Lancements propres et pas de tir acquis]
  Q --> R[Réutilisation et ventes de services]
  B --> C[Site robotique et énergie]
  C --> D[Eau polaire]
  C --> E[Oxygène du régolithe]
  D --> F[Production et livraison]
  E --> F
  C --> G[Construction et maintenance locales]
  G --> H[Entreprise lunaire pérenne]
  F --> H
  A --> I[Prospection des astéroïdes]
  I --> J[Collecte et traitement]
  H --> K[Réseau logistique]
  J --> K
  A --> L[Préparation robotique de Mars]
  L --> M[Consommables et habitat qualifiés]
  M --> N[Colonie martienne]
```

Cette vue résume les parcours ; la table fait autorité pour les prérequis. Ni fusion ni propulsion nucléaire ne sont obligatoires pour la Lune ou Mars.

## Fiche à compléter avant équilibrage

Pour chaque ID : rôle et décision offerte ; source et passage ; maturité constatée ; extrapolation retenue ; prérequis ET/OU ; site requis ; coûts de qualification ; équipements ; entrées/sorties par unité de temps simulé ; puissance et chaleur ; équipe ; entretien ; rendement ; capacité ; plage de durée ; risque et récupération ; critère de validation. Toute valeur de gameplay devra porter la mention « hypothèse d'équilibrage » tant qu'elle n'est pas calibrée.
