# Préparer l’alpha — périmètre et décisions de conception

**Statut : proposition de cadrage à valider avant tout développement.** Ce document identifie les décisions nécessaires pour concevoir une première version jouable. Il ne constitue ni une spécification technique ni une autorisation de commencer le code.

## But d’une alpha

L’alpha doit vérifier qu’une personne comprend la boucle, fait des choix intéressants et a envie de développer sa société. Elle ne cherche pas à contenir toute la progression du jeu.

Le test essentiel proposé est : **partir d’une jeune entreprise qui loue ses lancements, gagner ses premiers revenus, démarrer la recherche, automatiser une activité répétitive et établir une première opération robotique de prospection ou d’exploitation lunaire.**

Cette tranche verticale relie le démarrage commercial de la phase 1.1 à une première preuve d’automatisation et d’économie lunaire. Elle ne demande pas encore l’autonomie complète de la phase 1.2.

## Périmètre jouable proposé

### Parcours de la partie

1. Créer une société et choisir parmi quelques profils de départ donnant accès à différentes offres commerciales.
2. Prendre un premier contrat sans recherche préalable, comparer les solutions de lancement, le prix, le délai et le risque, puis décider si l’assurance optionnelle est utile.
3. Résoudre le vol et le contrat ; recevoir les revenus, les données, la réputation et les conséquences de l’issue.
4. Investir dans une petite sélection de recherches et lancer au moins deux projets de front : amélioration opérationnelle et capacité lunaire.
5. Préparer une mission robotique lunaire, prospecter une zone et choisir une première filière pilote.
6. Installer une petite chaîne de production automatisée, définir ses priorités et utiliser ou vendre le produit obtenu.
7. Revenir à la gestion des contrats, de la trésorerie et de la capacité en tenant compte de cette nouvelle production.

### Systèmes indispensables à cette tranche

| Système | Version minimale à concevoir pour l’alpha |
|---|---|
| Société et profil | Une société sauvegardée ; quelques profils simples qui changent réellement le départ. |
| Contrats | Un petit catalogue renouvelé de contrats avec paiement, coûts, délai, exigence de livraison et pénalité lisibles. |
| Prestataires | Quelques offres fictives différenciées en coût, capacité, délai et historique de fiabilité. |
| Risque et assurance | Pourcentage de risque affiché avec ses facteurs ; assurance facultative pour une charge utile cliente ou un actif propre, selon le cas. |
| Économie | Trésorerie, dépenses, revenus, coûts récurrents et stocks localisés ; aucune ressource sans usage ou débouché. |
| Recherche | Un arbre très réduit avec des effets visibles, une file de recherche et au moins un déblocage de l’automatisation. |
| Temps et files | Contrats, recherches, production, construction et trajets avancent dans le même temps simulé. |
| Automatisation | Le joueur configure une règle ou une priorité ; l’opération se répète sans clic constant et respecte capacité, stocks, budget et limites. |
| Lune | Une seule mission robotique, un site, un équipement de prospection et une filière de production pilote. |
| Interface | Écrans textuels cohérents : tableau de bord, marché, recherches, opérations, production, trésorerie et journal des événements. |
| Sauvegarde | Une partie reprend correctement après déconnexion ; le modèle de progression hors ligne et ses plafonds sont définis avant implémentation. |

## L’automatisation doit être au cœur de l’alpha

La première partie peut commencer avec des décisions manuelles simples. L’automatisation doit ensuite transformer la manière de jouer, pas seulement appliquer un bonus de vitesse.

Une règle d’automatisation proposée comporte :

- **un objectif** : produire, maintenir un stock, approvisionner un site ou répéter une opération ;
- **des priorités** : par exemple servir un contrat avant de reconstituer les stocks ;
- **des conditions d’arrêt** : budget minimum, stock cible, panne, seuil de risque ou capacité atteinte ;
- **un retour lisible** : ce qui a été fait, ce qui a bloqué et les ressources consommées.

Pour l’alpha, une seule chaîne automatisée suffit si elle permet de voir ce compromis. Exemple à discuter : une installation lunaire extrait une matière puis la traite en produit utile selon une consigne de stock ; le joueur garde le contrôle du budget, de l’énergie, du fret et des commandes prioritaires. Une seconde automatisation éventuelle peut utiliser un modèle de mission répétable.

L’objectif est que le joueur passe des ordres et ajuste les politiques de la société ; l’interface ne lui demande pas de répéter chaque tâche de routine. L’industrialisation complète des lanceurs, des usines et des pas de tir reste la progression de la phase 1.2, au-delà de cette première tranche.

## Décisions à prendre avant de figer le périmètre

### 1. Quelle est la victoire de l’alpha ?

Choisir un jalon unique et démontrable. Proposition : **livrer le premier produit lunaire pilote et montrer que l’entreprise peut continuer à fonctionner grâce à une règle automatisée**. Le jeu peut ensuite laisser le joueur poursuivre librement.

### 2. Quelle filière lunaire tester ?

Choisir un seul parcours, par exemple extraction de volatils/eau ou production d’oxygène à partir du régolithe. Il faut préciser les entrées, sorties, énergie, maintenance, capacité, qualité du produit et client ou usage. Les sources scientifiques permettent de cadrer la plausibilité ; les rendements et prix restent des hypothèses de gameplay.

### 3. Quelles ressources économiques suivre ?

Décider du minimum nécessaire : crédits, données de recherche, matériaux ou pièces, énergie et stocks par site. Éviter d’introduire plusieurs unités de ressources qui ne créent pas encore de décisions distinctes.

### 4. Comment fonctionne la recherche ?

Déterminer si la recherche consomme des crédits, des données de mission, des essais ou plusieurs éléments. Fixer la simultanéité des projets, les critères de déblocage et les effets précis de chaque technologie incluse dans l’alpha.

### 5. Comment le temps et la progression hors ligne fonctionnent-ils ?

Fixer l’unité de temps simulé, l’accélération de référence, le comportement lorsque le joueur est absent, l’éventuel plafond de progression et la liste des opérations qui s’arrêtent faute de ressources. Les trajets peuvent utiliser des durées prédéfinies pour l’alpha ; le calcul de trajectoires reste ultérieur.

### 6. Comment un échec affecte-t-il la partie ?

Spécifier les résultats possibles, le calcul initial de risque, les effets de l’assurance, les remboursements ou pénalités et les moyens de rebond. Le joueur doit pouvoir comprendre la perte et poursuivre une stratégie viable après un revers.

### 7. Quel est le rythme de décision souhaité ?

Définir ce que le joueur fait lors d’une courte visite : lire les alertes, ajuster une priorité, accepter un contrat, démarrer une recherche. Définir aussi les décisions plus longues : agrandir la production, lancer une mission lointaine, investir dans une nouvelle technologie.

### 8. Comment vérifier que le prototype est amusant ?

Écrire un parcours papier complet, puis le faire jouer par des personnes qui n’ont pas participé à la conception. Observer si elles comprennent le risque et les coûts, trouvent des choix différents, remarquent l’effet de l’automatisation et atteignent le jalon sans explication orale constante.

## Hors périmètre de la première alpha proposée

- Colonisation martienne, équipage et support-vie complet.
- Extraction industrielle lunaire à grande échelle et plusieurs filières concurrentes.
- Exploitation commerciale d’astéroïdes ; au plus, les contrats ou références peuvent apparaître en aperçu.
- Calcul de trajectoires orbitales et fenêtres de lancement détaillés.
- Autonomie complète de construction et de lancement des fusées, plusieurs usines et plusieurs pas de tir.
- Technologie complète de 148 entrées documentaires : seuls les nœuds utiles au parcours sont sélectionnés et regroupés en technologies de jeu.
- Multijoueur, alliances, PvP, graphismes, animations et simulation de combat.
- Choix définitif de la stack ou de l’infrastructure avant validation de la boucle et des données.

## Conditions de sortie proposées

L’alpha est prête à être élargie quand :

- le joueur peut démarrer et terminer le parcours sans blocage ou aide du concepteur ;
- le premier lancement est immédiatement accessible ;
- contrats, recherche, production, transport et temps partagent un modèle cohérent ;
- au moins une automatisation produit un effet compréhensible et configurable ;
- le risque et l’assurance sont compréhensibles avant l’engagement ;
- le jalon lunaire est atteignable sans croissance financière artificielle ;
- un échec ne rend pas la partie irrécupérable ;
- les valeurs sont assez réglables pour tester durée, coûts et gains sans réécrire les règles.

## Découpage de conception conseillé

Avant le code, produire et valider dans cet ordre :

1. Le parcours de l’alpha sur papier, de la création de société au premier produit lunaire.
2. Un tableau des ressources, entrées/sorties, coûts, demande et revenus du parcours.
3. Les règles de temps, de files, de recherche, d’automatisation et de risque.
4. La liste réduite des technologies de l’alpha avec les dépendances exactes.
5. Les maquettes textuelles des écrans et le journal des événements.
6. Les critères de test avec quelques joueurs et les valeurs à équilibrer.

La pile technique et l’architecture peuvent être évaluées après la validation de ce parcours et des données nécessaires à son fonctionnement.
