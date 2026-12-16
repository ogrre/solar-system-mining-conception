# Conception v0.2 — 14 décembre 2026

## Intention et périmètre

Créer un compte, nommer sa société, financer puis exploiter une chaîne industrielle spatiale. Le premier accomplissement est une entreprise lunaire durable, pas simplement un alunissage. Interface en tableaux : trésorerie, stocks par site, capacités, contrats, recherches, chantiers et missions.

Le joueur achète d'abord les services de lancement et les équipements disponibles ; il ne réinvente pas toute l'astronautique. Une technologie débloquée signifie capacité acquise et qualifiée par sa société, pas découverte mondiale.

## Positionnement : Universal Paperclips × OGame

Le cap de conception est un mélange des deux références, adapté à une entreprise spatiale réaliste, au jeu solo initial et à un temps simulé accéléré.

| Référence | Ce que l’on veut reprendre comme sensation ou structure | Ce que Solar System Mining en fait |
|---|---|---|
| **Universal Paperclips** | Démarrer avec une action simple, automatiser progressivement, voir la production et les revenus s’accélérer, puis découvrir de nouveaux niveaux de ressources et de problèmes à résoudre. | Faire passer la société de missions sous-traitées à une entreprise intégrée, puis à une industrie lunaire, sans perdre le fil économique entre les étapes. |
| **OGame** | Gérer une économie par bâtiments et capacités, planifier recherches et constructions, respecter les prérequis, envoyer des missions et développer plusieurs sites sur la durée. | Organiser les contrats, recherches, usines, flottes et sites dans des tableaux et des files d’action asynchrones. Le joueur planifie les opérations ; il ne pilote pas les fusées en temps réel. |

La boucle centrale devient : **obtenir des contrats → générer des revenus et des données → rechercher → automatiser et augmenter la capacité → réduire les coûts ou servir de nouveaux marchés → financer l’expansion**. La croissance doit donner une sensation d’accélération, mais rester limitée par la demande, les stocks, l’énergie, la production, les lancements, les risques et les délais logistiques.

Les décisions du joueur portent sur les priorités, les budgets, les capacités et les risques. Les tâches répétitives deviennent automatisables ; la progression ne doit pas reposer durablement sur des clics manuels ou une connexion permanente. Les files d’action et le temps hors ligne sont à concevoir selon le temps simulé accéléré du projet, pas à recopier comme attente réelle d’OGame. Les codes visuels, textes, factions, noms et règles propriétaires des jeux de référence ne sont pas repris.

OGame apporte une inspiration de planification d’empire et de progression par ressources, technologies et missions ; sa compétition multijoueur et ses mécaniques militaires ne font pas partie du périmètre initial solo. Universal Paperclips illustre la montée de la production manuelle vers l’automatisation et le changement d’échelle ; Solar System Mining conserve en plus une économie à coûts, contrats, capacités et contraintes physiques.

## Phases et objectifs observables

La progression ci-dessous reste une proposition de cadrage ; les boucles et sous-phases sont détaillées dans les documents dédiés.

| Phase | Décisions du joueur | Condition de réussite proposée |
|---|---|---|
| 0 — Création de la société | Choisir le profil de départ, nommer l’entreprise et sélectionner une première offre commerciale | Un premier contrat et un lancement compatibles avec les moyens de départ sont disponibles sans recherche préalable |
| 1.1 — Démarrage commercial | Signer des contrats, louer des services de lancement, choisir missions et risques, commencer la recherche | Activité génératrice de revenus et premières recherches financées |
| 1.2 — Autonomie industrielle | Développer technologies, usines, lanceurs et pas de tir ; dimensionner la production tout en continuant les contrats | Capacité interne soutenable qui finance une partie du programme lunaire et n’interrompt pas l’activité commerciale |
| 2 — Conquête lunaire | Prospecter, choisir un site, installer des opérations robotisées, extraire des ressources et chercher des débouchés | Entreprise lunaire durable, avec production utile, maintenance et chaîne logistique financée |
| Branche astéroïdes — en parallèle ou après l’amorçage lunaire | Prospecter des cibles, financer des missions selon leurs fenêtres et comparer les départs orbitaux ou cislunaires | Ressource caractérisée et chaîne d’exploitation dont le débouché couvre la logistique |
| 3 — Mars et expansion du réseau | Réutiliser les capacités lunaire, industrielle et logistique pour installer des opérations martiennes et étendre les marchés | Autonomie partielle mesurée, réserves suffisantes et activités maintenues au-delà d’un cycle de ravitaillement |

La phase 1.1 est détaillée dans [la boucle contrats, lancements et recherche](08-boucle-de-jeu-phase-1.md). La phase 2 est un programme de longue durée, pas une mission unique. Ses sous-phases — prospection, implantation, opérations de surface, extraction pilote et économie pérenne — sont décrites dans [la proposition des phases 1.2 et 2](09-phases-1-2-industrie-lune-asteroides.md). Les astéroïdes peuvent devenir une branche parallèle : le jeu ne suppose pas qu’une base lunaire soit toujours le meilleur point de départ pour chaque cible.

## Démarrage immédiat et progression vers ses propres lancements

Orientation confirmée par l'utilisateur : plusieurs technologies de lancement sont accessibles dès la création de société via les offres de prestataires. Le joueur doit pouvoir choisir et commander un premier lancement pendant sa première session, sans attendre une recherche ou construire une usine. Le capital initial et les missions proposées doivent rendre au moins une chaîne complète abordable, avec une réserve d'exploitation. Les délais physiques restent simulés et accélérés ; démarrage rapide ne signifie pas trajet instantané.

Distinguer trois états : **disponible sur le marché**, **maîtrisé par la société**, **capacité industrielle opérationnelle**. Acheter un vol sur un lanceur réutilisable n'en débloque pas les plans. Les sondes, équipements de production et services de mission nécessaires au démarrage peuvent également être achetés qualifiés. Le joueur peut donc commencer ses activités et gagner de l'argent avant de maîtriser la fabrication.

### Catalogue de départ proposé

Les profils ci-dessous appartiennent aux prestataires, sans enfermer le joueur dans une classe d'entreprise. Il peut changer de fournisseur à chaque mission. Noms de travail fictifs suggérés par l'utilisateur : SpaceY, MockingMarteen ; leur disponibilité juridique n'est pas établie par ce document.

| Offre accessible dès le départ | Technologie du prestataire | Choix de gameplay |
|---|---|---|
| Vol partagé économique | Lanceur chimique à premier étage réutilisable | Petite charge, prix réduit, calendrier et orbite imposés |
| Petit lancement dédié | Petit lanceur chimique consommable | Charge limitée, choix de mission plus souple |
| Fret lourd | Lanceur chimique lourd | Gros investissement par vol, intéressant pour regrouper des équipements |
| Livraison lunaire intégrée | Lancement, transfert et atterrisseur fournis ensemble | Plus chère mais permet de livrer un équipement au sol sans développer ces systèmes |

Ces offres et différences sont des hypothèses de gameplay, sans performances attribuées à des entreprises réelles. Chaque devis indique prix total, masse et volume admissibles, destination exacte, créneau, durée simulée, fiabilité annoncée et prestations incluses. Un billet vers l'orbite terrestre ne vaut pas livraison sur la Lune.

Premier parcours proposé : nommer sa société → choisir une mission rémunérée ou un petit équipement exploitable → comparer les offres compatibles → commander la mission complète → suivre le vol puis la livraison → encaisser et réinvestir. Afficher immédiatement la prochaine décision utile pendant l'attente. Tester ce parcours sur papier avant de fixer les durées joueur.

### Branche industrielle parallèle

Les profits financent progressivement la qualification des technologies de lancement, les bancs d'essai, les usines à fusées et l'acquisition de pas de tir. Cette branche peut progresser en parallèle de l'exploitation lunaire ; elle n'est pas un préalable aux premiers revenus ni une conséquence obligatoire de la colonisation de Mars.

Progression proposée : intégration de composants achetés → fabrication de lanceurs → qualification en vol avec infrastructure louée → acquisition et adaptation d'un pas de tir → opérations régulières → récupération et réutilisation → vente de places disponibles à des clients simulés. Louer un pas de tir reste possible avant d'en posséder un ; les prestataires externes restent utilisables pour les pointes de demande et les missions spécialisées.

Objectif économique : réduire le coût de ses missions et gagner une marge sur les vols vendus. Le gain dépend de la cadence : coût interne complet = fabrication ou remise en état + ergols + personnel + exploitation du site + maintenance + coût du capital et remplacement des actifs, répartis sur les vols. Une usine ou un pas de tir peu utilisé peut coûter davantage que la sous-traitance. Les clients externes ont une demande limitée ; les revenus de lancement ne sont pas automatiques.

## Boucle économique

Observer → financer → qualifier → construire → transporter → produire → livrer → maintenir → réinvestir.

Proposition : contrats de clients simulés, avec quantité, qualité, destination, échéance et demande limitée. Les données scientifiques financent le démarrage ; eau, oxygène et services logistiques prennent ensuite le relais. Pas d'acheteur infini ni de richesse automatique attachée à un minerai rare. Le retour de métaux sur Terre reste une option à étudier, pas la base économique présumée.

Marge d'un contrat = revenu livré − énergie achetée − consommables − transport − maintenance − travail affecté. Suivre séparément investissement initial et trésorerie. La pérennité exige aussi le remplacement des équipements ; une marge positive temporaire ne suffit pas.

Stocks distincts par lieu et état : régolithe brut, eau, oxygène, hydrogène, métaux, pièces et consommables. Un stock en transit n'est pas utilisable sur place. Conserver les bilans de masse : électrolyser consomme de l'eau et de l'énergie ; liquéfier ajoute un coût et le stockage peut occasionner des pertes. Pas de conversion universelle « minerai → argent ».

Les limites intéressantes sont l'énergie, la chaleur à évacuer, le débit des machines, la capacité de fret, les compétences, les stocks et les fenêtres de livraison. L'automatisation réduit la supervision, jamais tous les coûts. En cas de manque, mise en veille et contrat de secours proposent une récupération ; pénalités et faillite sont encore à arbitrer.

## Temps et réalisme

Séparer durée physique simulée et attente réelle du joueur : durée joueur = durée simulée / facteur d'accélération. Aucun facteur n'est fixé avant une simulation sur papier. Le même calendrier doit gouverner production, maintenance, construction et transport.

Les constructions dépendront de la masse à livrer, de l'assemblage, des équipes et de la qualification ; aucune durée chiffrée n'est encore justifiée. Prévoir des profils de missions documentés avec plages de durée et fenêtres de départ ; les trajectoires calculées viendront plus tard. Un moteur efficace en ergols ne garantit pas un voyage court.

La progression hors ligne est souhaitée comme proposition de design, avec arrêt sur épuisement des ressources et journal des événements. Déterminer ultérieurement plafond d'absence, accélération et fréquence de décisions.

## Travail de conception restant

1. Compléter les sources astéroïdes, Mars, durées et coûts de missions.
2. Détailler chaque procédé lunaire : entrées, sorties, énergie, chaleur, maintenance, rendement et maturité avec pages sources.
3. Jouer sur papier deux parcours : eau polaire et oxygène du régolithe, jusqu'à la pérennité.
4. Fixer seulement ensuite capital initial, demande, prix, durées et rythme des déblocages.
5. Valider le parcours, l’automatisation et le périmètre de la première alpha dans [la proposition de préparation alpha](10-preparation-alpha.md).
6. Définir les écrans et le premier périmètre implémentable.

Vue 3, Rust, éventuel Laravel PHP, PostgreSQL, Redis et Kafka restent des pistes. Le sens de « Laravel Rust » doit être précisé avant choix technique. Aucun besoin d'infrastructure n'est décidé par ce document.
