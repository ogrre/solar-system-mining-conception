# Modèle d'arbre technologique et outils d'édition

## Ce que les jeux apportent au modèle

| Jeu | Principe utile | Adaptation proposée |
|---|---|---|
| Endless Space 2 | Domaines de recherche séparés en quadrants et progression par âges ; certains seuils ouvrent l'âge suivant | Présenter les spécialités en branches et ouvrir les paliers via des seuils lisibles, sans rendre toutes les recherches précédentes obligatoires |
| Factorio | Prérequis explicites, objets de science consommés, bénéfices concrets de production | Afficher pour chaque recherche les prérequis, le budget/temps, les consommables et le déblocage industriel |
| Stellaris | Graphe sous-jacent de prérequis fixes, choix parmi plusieurs recherches admissibles | Garder des dépendances déterministes mais proposer un choix de recherches possibles, pour laisser de la variété sans hasard opaque |

Ces inspirations sont des mécaniques, pas une copie de leur arbre. Sources : [manuel Endless Space 2](https://steamcdn-a.akamaihd.net/store/apps/392110/manuals/User%27s_Manual_-_Endless_Space_2.pdf), [wiki Endless Space 2](https://endless-space-2.fandom.com/wiki/Science_and_Exploration), [wiki Factorio](https://wiki.factorio.com/Technologies), [wiki Stellaris](https://stellaris.fandom.com/wiki/Technology).

## Modèle de données à viser

Distinguer les **spécialités** (familles), les **paliers** (ampleur/capacité), les **recherches** (ce que la société maîtrise) et les **déblocages** (bâtiments, produits, contrats ou sites disponibles). Une technologie peut avoir plusieurs prérequis obligatoires (`all_of`) et plusieurs voies alternatives (`any_of`). Ajouter des contraintes de site, de ressources, d'équipement acheté, de capacité industrielle et de qualification. Distinguer « connu », « achetable », « construit », « testé » et « opérationnel ».

La progression pourrait afficher quatre informations sur chaque carte : coût/durée, prérequis, choix de branche et effet concret. Le temps simulé ne commence pas tant que le joueur ne finance pas la recherche ; l'exploitation commerciale peut déjà avancer en parallèle.

Branches candidates : accès spatial et lanceurs ; énergie et thermique ; prospection et navigation ; robotique et opérations ; ressources et procédés ; logistique orbitale ; systèmes habités ; spécialités par corps (Lune, astéroïdes, Mars). Les couleurs indiquent une spécialité ; les liens portent la contrainte. Les passages de palier peuvent exiger un nombre minimal de recherches pertinentes, mais chaque site doit rester atteignable par au moins une chaîne viable. Éviter les prérequis circulaires et les goulots uniques injustifiés.

## Outils considérés

| Outil | Atouts pour ce cas | Limites | Avis |
|---|---|---|---|
| yEd Graph Editor | Éditeur desktop gratuit, GraphML éditable, attributs sur nœuds/liens, groupes et swimlanes, mises en page hiérarchiques automatiques | Application à installer ; la génération d'un GraphML riche depuis les données demande un prototype de format | Meilleur candidat pour un arbre précis et éditable |
| diagrams.net | Gratuit, web ou desktop hors ligne, dessin et connecteurs immédiatement éditables | Attributs relationnels et contraintes métier moins structurés ; les dépendances sont surtout des formes et traits | Bon pour croquis de présentation |
| Kumu | Carte web interactive, attributs de connexions, filtres, regroupements et import tabulaire | Projets publics gratuits ; confidentialité des projets nécessite une offre payante | Bon pour exploration partagée si publication acceptable |
| Miro | Facile pour co-concevoir au tableau, mind map et liens libres | Mind map surtout hiérarchique ; arbre dense et nombreuses conditions moins faciles à maintenir comme données | Atelier de cadrage, pas source canonique |

Références : [manuel yEd](https://yed.yworks.com/support/manual/fileformat.html), [groupes yEd](https://yed.yworks.com/support/manual/hierarchy.html), [swimlanes yEd](https://yed.yworks.com/support/manual/swimlane.html), [diagrams.net](https://www.drawio.com/docs/integrations/), [prix Kumu](https://www.help.kumu.io/pricing), [mind map Miro](https://help.miro.com/hc/en-us/articles/360017730753-Mind-map).

## Recommandation de travail

Utiliser **yEd + GraphML** comme atelier visuel pour concevoir les branches et les contraintes. Garder la table Markdown comme référence de conception jusqu'à ce que le schéma de données soit stabilisé. Le premier diagramme doit être un extrait test de 10–15 recherches : plusieurs prérequis, une alternative ET/OU, un verrou de site et une contrainte d'achat/qualification. Vérifier l'import éditable, les propriétés visibles et la disposition swimlane avant d'étendre aux 45 technologies.

Le GraphML ne devient la donnée de jeu canonique qu'après un test de round-trip : modifier une recherche dans yEd, la réexporter, puis vérifier que tous les identifiants, prérequis, alternatives, métadonnées et sources sont préservés. Sinon, séparer données structurées et vue éditable. Toute décision d'équilibrage reste répercutée dans le document technologique.

## État

Cette recommandation est issue d'une comparaison documentaire. yEd n'est pas installé dans ce poste à la date de la vérification des applications. Un export GraphML complet n'a pas encore été produit ni testé. Ne pas prendre le HTML radial actuel pour le modèle définitif : ses paliers ont été assignés manuellement et doivent être validés en revue de conception.
