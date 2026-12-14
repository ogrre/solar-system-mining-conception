# Proposition de catégories technologiques

**Statut : proposition à valider.** Ce document organise les familles observées dans l’inventaire documentaire ; il ne modifie ni ne classe encore les entrées du JSON. Les noms ci-dessous sont des catégories de conception, pas des technologies déjà validées.

## Recommandation

Je recommande sept grands domaines affichés comme les « cercles » principaux de l’arbre. Chacun pourra ensuite se déployer en sous-catégories, technologies et dépendances. Les cercles donnent une lecture immédiate du projet ; les liens entre technologies donnent la profondeur de Factorio. Les technologies accessibles plus tard pourront être débloquées à la fois par prérequis concrets et par un seuil souple de recherches du domaine, dans l’esprit d’Endless Space 2. Le joueur doit voir ce qui est nécessaire et pouvoir choisir son prochain objectif.

| Grand domaine | Sous-catégories candidates | Exemples déjà présents dans l’inventaire |
|---|---|---|
| **1. Exploration et connaissance** | Observation et cartographie ; prospection ; géologie et caractérisation des ressources ; navigation, positionnement et temps ; traitement et transmission des données scientifiques | Télédétection, prospection des ressources, PNT, communications optiques, filtrage embarqué de données |
| **2. Énergie et environnement thermique** | Production ; stockage ; distribution locale ; transmission sans fil ; gestion de la chaleur et du froid | Solaire de surface, pile à combustible régénérative, réacteur de fission de surface, transmission optique ou RF, hubs thermiques |
| **3. Extraction et transformation des ressources** | Excavation et manutention ; eau et volatils ; extraction d’oxygène ; métallurgie ; matériaux de construction ; recyclage et économie circulaire | Extraction de glace, électrolyse du régolithe fondu, réduction carbothermique, raffinage des métaux, Re-ISRU, vitrification laser |
| **4. Transport et logistique spatiale** | Services de lancement ; lanceurs et moteurs ; transfert et propulsion orbitale ; atterrissage ; mobilité de surface ; fret et réseaux logistiques | Prestataires de lancement, lanceur réutilisable, transfert cryogénique, SEP/NEP/NTP, atterrisseurs, rovers, train lunaire, hubs et dépôts |
| **5. Robotique, automatisation et IA** | Manipulation et assemblage robotisés ; maintenance ; autonomie des véhicules ; avionique et calcul embarqué ; IA embarquée ; essaims et calcul distribué | Assemblage robotique, inspection de satellites, navigation autonome, inférence basse consommation, accélérateurs FPGA/SoC, essaims autonomes |
| **6. Infrastructures et production industrielle** | Sites d’exploitation ; plateformes et routes ; ateliers et usines ; interfaces d’assemblage ; réseaux de surface ; hubs orbitaux et cislunaires | Plateformes d’atterrissage, routes consolidées, interfaces modulaires, tours et hubs, assemblage en orbite, usines de traitement |
| **7. Présence humaine et habitat** | Support-vie ; habitats et protection ; activité extravéhiculaire ; mobilité habitée ; santé et sécurité ; agriculture et bioproduction | ECLSS et recyclage, rover pressurisé, biomanufacturing, culture de plantes, protection contre les radiations |

Ces domaines se croisent volontairement. Le train lunaire relève du **transport** ; ses voies et stations relèvent aussi des **infrastructures** ; son fonctionnement dépend de l’**énergie** et de la **robotique**. Pour garder une lecture nette, chaque technologie devrait avoir **un domaine principal**, puis des étiquettes secondaires (énergie, robotique, surface lunaire, orbital, humain, etc.) et des liens de prérequis vers les autres domaines.

## Une progression qui donne envie de jouer

### Démarrer immédiatement

Au lancement du jeu, le joueur choisit un profil d’entreprise et un petit ensemble de capacités commerciales déjà accessibles. Il peut louer un lancement, sélectionner une mission et commencer à prospecter ou exploiter sans attendre une recherche. Les profils donnent plusieurs portes d’entrée — par exemple opérateur de prospection, sous-traitant logistique ou intégrateur d’équipements — avec des avantages et des coûts différents, sans enfermer le joueur dans une seule branche.

La progression distingue clairement :

1. **Accès au marché** : acheter ou louer une capacité auprès d’un prestataire.
2. **Maîtrise** : rechercher, tester et améliorer cette capacité en interne.
3. **Industrialisation** : construire les installations nécessaires pour la produire ou l’opérer.
4. **Autonomie commerciale** : remplacer progressivement les prestataires et vendre à son tour des services.

Ainsi, la recherche de lanceurs et de pas de tir devient une voie de croissance intéressante, mais elle n’est pas un péage avant le premier lancement.

### Des choix et des retours fréquents

- Afficher dès le début les technologies futures et leurs prérequis, avec des états lisibles : disponible, accessible via un service, à rechercher, bloquée par une dépendance.
- Donner à chaque recherche un effet utile ou une nouvelle option de contrat, de production ou de mission. Éviter les suites de recherches qui ne font qu’augmenter un chiffre.
- Autoriser plusieurs stratégies viables : se spécialiser dans la prospection et vendre des données, dans l’énergie, dans le transport, dans les matériaux ou dans les infrastructures.
- Créer des synergies sans rendre chaque branche obligatoire : par exemple, la production locale d’ergols réduit la dépendance aux livraisons, et le train augmente le rayon d’action d’une mine.
- Réserver les choix exclusifs à des spécialisations qui changent réellement le style ou l’économie de l’entreprise ; offrir sinon des compromis réversibles ou des alternatives accessibles plus tard.
- Montrer le niveau de maturité des concepts et distinguer technologie démontrée, prototype, projet et extrapolation ludique. Cela soutient l’apprentissage sans faire passer une proposition d’étude pour une capacité déjà opérationnelle.

## L’IA comme accélérateur de recherche

L’IA spatiale appartient au domaine **Robotique, automatisation et IA**, mais ses bénéfices doivent traverser l’arbre. Elle peut analyser les données de prospection, repérer des procédés plus efficaces, accélérer les essais, assister la maintenance et améliorer la coordination des véhicules. En jeu, cela se traduit par un bonus de recherche et par des effets de rendement ou de disponibilité dans les domaines concernés.

Pour rendre ce bonus intéressant et crédible, la recherche assistée par IA dépend de moyens concrets : données de mission, capteurs, calcul embarqué ou au sol, alimentation électrique, communications et robustesse aux radiations. Les premiers niveaux peuvent aider modestement la recherche à partir des données ramenées par les missions ; les niveaux avancés demandent davantage de calcul et de données. Le bonus devrait avoir des rendements décroissants et ne jamais remplacer les prérequis physiques : une IA peut améliorer l’étude d’une usine, elle ne livre ni l’énergie, ni les matériaux, ni l’usine.

## Forme de l’arbre et règles de déverrouillage

Je propose de combiner trois mécanismes :

1. **Domaines en cercles et étapes visibles** : une vue d’ensemble en sept domaines, chacun révélant progressivement des sous-catégories et des étapes. Cela conserve une orientation claire même quand l’inventaire grandit.
2. **Prérequis explicites entre technologies** : les dépendances décrivent les vrais enchaînements techniques et industriels. Une technologie peut dépendre de plusieurs domaines.
3. **Seuils de progression modérés** : certains paliers avancés demandent aussi un nombre raisonnable de technologies maîtrisées dans le domaine, afin d’éviter le saut direct vers le très avancé sans forcer une recherche complète et linéaire.

Pour éviter l’impression de loterie, je déconseille de tirer au hasard les technologies proposées. Le joueur devrait pouvoir choisir toute recherche dont il satisfait les prérequis. Les contrats, découvertes de mission et événements peuvent révéler une opportunité, un bonus ou une variante, sans cacher durablement une technologie fondamentale derrière le hasard.

Les cercles représentent des domaines, pas les phases de campagne. La conquête de la Lune, l’extension vers les astéroïdes et la colonisation de Mars peuvent mobiliser plusieurs cercles chacun. Les phases définissent les objectifs et le contexte économique ; l’arbre décrit les moyens techniques choisis par le joueur.

## Inspirations de design

- **Factorio** : prérequis explicites et recherche reliée aux capacités de production. À adapter à une simulation d’entreprise plutôt qu’à une chaîne de fabrication de science packs. [Technologies — Factorio Wiki](https://wiki.factorio.com/Technologies)
- **Endless Space 2** : grands secteurs découpés en étapes ; le seuil de recherches permet d’ouvrir les étapes suivantes tout en laissant des spécialisations. [Technology — Endless Space 2 Wiki](https://endless-space-2.fandom.com/wiki/Technology) ; [présentation officielle de l’évolution de l’arbre](https://community.amplitude-studios.com/amplitude-studios/endless-space-2/blogs/496-horatio-update-focus-on)
- **Stellaris** : inspiration possible pour les technologies rares et les choix circonstanciels. Son tirage aléatoire d’options ne convient pas comme règle principale ici, car il réduirait la lisibilité et la maîtrise d’un arbre à visée pédagogique. [Technology — Stellaris Wiki](https://stellaris.fandom.com/wiki/Technology)

## Décisions à valider ensemble

1. Valider, renommer ou fusionner les sept domaines principaux.
2. Décider si **Présence humaine et habitat** mérite un grand domaine dès la progression lunaire, ou s’il devient plus visible au moment de Mars.
3. Confirmer que l’IA reste une sous-catégorie identifiable avec des effets transversaux sur la recherche.
4. Choisir l’étape suivante : répartir les 143 entrées de l’inventaire entre domaines principaux et sous-catégories candidates, sans encore modifier le JSON source tant que cette proposition n’est pas validée.

## Sources et limites

Les exemples sont tirés de l’inventaire local [06 — technologies et sources](06-inventaire-technologies-sources.md), lui-même fondé sur les PDF listés dans `datasource/`. Les domaines, les profils d’entreprise et les règles de progression sont des propositions de conception, pas des conclusions scientifiques. Les inspirations de jeux ci-dessus renseignent des formes de progression, pas le contenu scientifique du jeu.
