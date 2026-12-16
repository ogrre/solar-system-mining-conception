# Proposition de catégories technologiques

**Statut : classification v0.1 appliquée aux inventaires à la demande de l’utilisateur.** Les sept domaines ci-dessous organisent les familles observées dans le corpus ; chaque entrée possède désormais un domaine principal et une sous-catégorie dans le JSON, le XLSX et le tableau d’inventaire. Les paliers ne sont pas attribués. La classification reste révisable.

## Recommandation

Je recommande sept grands domaines affichés comme les « cercles » principaux de l’arbre. Chacun pourra ensuite se déployer en sous-catégories, technologies et dépendances. Les cercles donnent une lecture immédiate du projet ; les liens entre technologies donnent la profondeur de Factorio. Les technologies accessibles plus tard pourront être débloquées à la fois par prérequis concrets et par un seuil souple de recherches du domaine, dans l’esprit d’Endless Space 2. Le joueur doit voir ce qui est nécessaire et pouvoir choisir son prochain objectif.

| Grand domaine | Sous-catégories candidates | Exemples déjà présents dans l’inventaire |
|---|---|---|
| **1. Exploration et prospection** | Observation ; cartographie ; prospection géologique ; caractérisation et suivi des gisements ; analyse des données scientifiques | Télescope UV/SWIR en essaim. **La prospection lunaire et minière reste à documenter ou à concevoir** dans le corpus actuel. |
| **2. Systèmes numériques, communications et IA** | Avionique ; réseaux de données ; communications ; PNT ; calcul embarqué et distribué ; IA embarquée ; autonomie logicielle | Communications optiques, PNT, avionique modulaire, réseaux embarqués, inférence IA, FPGA/SoC, essaims et edge computing |
| **3. Énergie et gestion thermique** | Production ; stockage ; conversion ; distribution ; transmission d’énergie ; dissipation thermique et contrôle des températures | Solaire de surface, pile à combustible régénérative, fission de surface, transmission laser ou RF, hubs thermiques, radiateurs |
| **4. Propulsion, mobilité et logistique** | Services de lancement ; lanceurs et moteurs ; propulsion orbitale ; transfert et ravitaillement ; atterrissage ; véhicules de surface ; fret | Prestataires de lancement (accès initial en jeu), lanceur réutilisable, propulsion autophage, SEP/NEP/NTP, atterrisseurs, rovers, train lunaire |
| **5. Extraction, ISRU et matériaux** | Excavation ; eau et volatils ; oxygène ; raffinage et métallurgie ; fabrication de matériaux ; réemploi et recyclage | Extraction de glace, électrolyses, réduction carbothermique, métaux, Re-ISRU, frittage et construction par régolithe |
| **6. Robotique et automatisation industrielle** | Manipulation ; déploiement ; maintenance ; assemblage robotique ; manutention ; automatisation d’usines et de réseaux | Robotique comme service, maintenance et déballage robotisés, assemblage de structures, chargement ferroviaire, assemblage en orbite |
| **7. Infrastructures et habitat** | Sites et réseaux de surface ; plateformes et routes ; ateliers et usines ; hubs et dépôts ; interfaces structurales ; habitats ; support-vie et bioproduction | Plateformes d’atterrissage, rails et stations, hubs, interfaces orbitales, support-vie, rover pressurisé, cultures et biomanufacturing |

Ces domaines se croisent volontairement. Le train lunaire relève du **transport** ; ses voies et stations relèvent aussi des **infrastructures** ; son fonctionnement dépend de l’**énergie** et de la **robotique**. Pour garder une lecture nette, chaque technologie aurait **un domaine principal**, puis des étiquettes secondaires (énergie, robotique, surface lunaire, orbital, humain, maturité, etc.) et des liens de prérequis vers les autres domaines. Une capacité absente des sources peut être ajoutée plus tard comme technologie de conception, clairement marquée comme extrapolation ou invention de gameplay.

### Point de méthode : entrées documentaires et technologies de jeu

Les **149 entrées** sont des lignes d’inventaire documentaire, rangées dans **7 catégories et 28 sous-catégories** ; elles ne correspondent pas nécessairement à 149 recherches distinctes dans l’arbre. Le classeur Excel et le JSON contiennent chacun les deux champs de classification pour chaque entrée. Quelques concepts sont déjà répétés dans plusieurs sources, notamment l’électrolyse du régolithe fondu (TECH-010 et TECH-063) et les familles NTP, NEP et SEP (TECH-076–078 et TECH-138–140). Au moment d’établir la liste des nœuds de jeu, il faudra regrouper les occurrences d’un même concept en conservant toutes leurs références, et distinguer un concept général d’un système précis comme la propulsion autophage et OPAL.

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

L’IA spatiale est classée dans **Systèmes numériques, communications et IA**, mais ses bénéfices traversent l’arbre. Elle peut analyser les données de prospection, repérer des procédés plus efficaces, accélérer les essais, assister la maintenance et améliorer la coordination des véhicules. En jeu, cela se traduit par un bonus de recherche et par des effets de rendement ou de disponibilité dans les domaines concernés.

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

1. Réviser les noms ou les frontières des sept domaines après lecture de l’affectation.
2. Vérifier si **Infrastructures et habitat** regroupe clairement les installations industrielles et les systèmes de présence humaine, qui arrivent à des moments différents de la progression.
3. Confirmer que l’IA figure dans le domaine numérique tout en conservant son bonus transversal de recherche.
4. Repérer les technologies affectées à la mauvaise branche, les doublons documentaires et les sous-catégories à compléter. Les paliers restent à définir séparément.

## Sources et limites

Les exemples sont tirés de l’inventaire local [06 — technologies et sources](06-inventaire-technologies-sources.md), qui contient actuellement 149 entrées fondées sur les PDF listés dans `datasource/`. Les domaines, les profils d’entreprise et les règles de progression sont des propositions de conception, pas des conclusions scientifiques. Les inspirations de jeux ci-dessus renseignent des formes de progression, pas le contenu scientifique du jeu.
