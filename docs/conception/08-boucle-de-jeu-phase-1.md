# Boucle de jeu — Phase 1 : contrats, lancements et recherche

**Statut : proposition de conception en cours.** Le principe d’assurance facultative décrit ci-dessous est validé par l’utilisateur ; ses tarifs et modalités détaillées restent à définir. Les autres règles, formules, valeurs économiques, probabilités et conditions de fin de phase restent à valider. Aucun code n’est développé à ce stade.

La phase 1.1 couvre le démarrage commercial par contrats et lancements loués. La montée en autonomie industrielle (phase 1.2), puis la conquête lunaire et la place des astéroïdes sont développées dans [la proposition de progression des phases 1.2 et 2](09-phases-1-2-industrie-lune-asteroides.md).

## Intention de la phase

Le joueur dirige une jeune entreprise spatiale. Il doit générer ses premiers revenus en réalisant des contrats et lancer des recherches technologiques pour améliorer ses futures opérations. Il accède aux lancements par des prestataires déjà disponibles au démarrage ; il n’a pas à construire un lanceur ou un pas de tir avant sa première mission.

La phase doit rendre les arbitrages lisibles : contrat plus rémunérateur mais risqué, fournisseur moins cher mais moins fiable, mission ambitieuse qui apporte des données de recherche, ou contrat simple qui consolide la trésorerie.

## Boucle principale

```mermaid
flowchart LR
    A[Consulter les contrats] --> B[Choisir un objectif et une charge utile]
    B --> C[Choisir prestataire, lanceur et technologies disponibles]
    C --> D[Lire coût, délai et risque estimé]
    D --> E[Accepter et financer la mission]
    E --> F[Résolution du lancement et de la mission]
    F --> G[Revenus, réputation, données et conséquences]
    G --> H[Financer des recherches]
    H --> I[Nouvelles capacités et contrats]
    I --> A
```

## Déroulement d’une opération

1. **Consulter le marché** : le joueur voit les contrats disponibles, leur client, leur objectif, leur charge utile, leur délai, leur rémunération, leurs pénalités et les critères de réussite.
2. **Choisir une mission** : il sélectionne un contrat compatible avec les capacités commerciales accessibles à son profil d’entreprise. Les premières missions peuvent s’appuyer sur un service de lancement loué.
3. **Préparer le lancement** : il choisit le prestataire, le lanceur et les technologies ou options déjà accessibles. Les options peuvent influer sur le prix, le délai, la capacité et la fiabilité.
4. **Évaluer le risque** : avant de s’engager, il voit une probabilité estimée d’échec et les principaux facteurs qui la composent. Il peut comparer des solutions et payer davantage pour réduire certains risques.
5. **Accepter et engager les coûts** : les frais de préparation et de lancement sont débités selon des règles de contrat qui restent à définir. Le temps simulé avance pendant la préparation, le lancement et le trajet.
6. **Résoudre la mission** : le résultat peut être un succès, un succès partiel, un retard ou un échec. La résolution applique les termes du contrat.
7. **Réinvestir** : le joueur reçoit les paiements dus, les données de mission et les effets sur la réputation, puis finance des recherches ou prépare de nouvelles opérations.

## Contrats et revenus

Les contrats doivent proposer des objectifs variés, sans tous se réduire à « payer un lancement » :

- mettre en orbite un satellite ou une charge utile cliente ;
- réaliser une démonstration technologique ;
- transporter un instrument ou un équipement vers une destination donnée ;
- collecter des observations ou des données utiles à une recherche ;
- livrer du fret pour préparer une opération ultérieure.

Chaque contrat présente avant acceptation : paiement, coûts prévisibles, délai, exigences de charge utile, critères de réussite, pénalités et risques. Certaines missions peuvent verser une avance ou être payées par étapes ; le modèle de paiement reste à choisir. Les contrats plus exigeants peuvent accroître la réputation et ouvrir un marché plus intéressant, mais ne doivent pas être le seul moyen de progresser.

## Risque de lancement et de mission

La probabilité affichée est une **estimation de gameplay**, calculée à partir des facteurs connus au moment de la décision. Elle ne prétend pas prédire la fiabilité réelle d’un lanceur. La formule et son calibrage seront définis ultérieurement.

Facteurs proposés :

- historique et fiabilité du prestataire et du lanceur ;
- maturité de la configuration choisie et adéquation entre lanceur et charge utile ;
- complexité de la mission et exigences de délai ;
- technologies utilisées, niveau de maîtrise interne et procédures de contrôle qualité ;
- essais, inspections, redondance et options de mitigation achetées.

Le jeu doit expliquer le risque plutôt que donner un pourcentage opaque : afficher le taux global, un niveau lisible et les principaux facteurs qui l’augmentent ou le réduisent. Les technologies de fiabilité et de contrôle peuvent réduire le risque ou en diminuer les conséquences ; elles ne rendent pas automatiquement toute mission infaillible.

Les issues possibles doivent produire des conséquences distinctes :

| Issue | Conséquence de jeu à envisager |
|---|---|
| Succès | Paiement complet ou étape validée ; réputation et éventuelles données de mission. |
| Succès partiel | Paiement réduit ou objectif secondaire perdu ; une partie des données ou de la charge utile peut être récupérée. |
| Retard | Coûts prolongés et pénalité éventuelle selon le contrat ; mission encore récupérable. |
| Échec au lancement | Perte ou endommagement de la charge utile ; coûts engagés et conséquences contractuelles. |
| Échec en mission | Résultat propre à l’objectif ; certaines données, options de secours ou éléments peuvent être récupérés. |

Les premiers contrats doivent permettre d’apprendre le système sans entraîner une faillite immédiate après un seul échec. Assurance, garanties du prestataire, pénalités, responsabilité et coûts de remplacement sont des leviers de conception à comparer.

## Assurance : pratique réelle et traduction en jeu

### Repères documentés

Il faut distinguer plusieurs couvertures :

| Couverture | Ce qu’elle protège généralement | Qui peut la prendre |
|---|---|---|
| Pré-lancement | Le satellite ou ses composants pendant la fabrication, le transport, les essais et l’intégration avant le départ. | Le propriétaire ou une partie ayant un intérêt assurable. |
| Lancement et début de vie orbitale | La perte ou les dommages de la charge utile pendant le lancement et une période définie en orbite. La police porte surtout sur le satellite ; la valeur assurée peut inclure le coût du lancement. | Le plus souvent l’opérateur du satellite, mais la partie assurée dépend du contrat et de son intérêt assurable. |
| Vie en orbite | Les pertes totales ou partielles pendant l’exploitation, généralement avec une police distincte et renouvelée périodiquement. | L’opérateur ou le propriétaire du satellite. |
| Responsabilité envers les tiers | Les dommages causés à des tiers ou à des biens tiers par une activité de lancement. Ce n’est pas l’assurance de la charge utile du client. | Le lancement commercial peut devoir fournir une responsabilité financière selon la juridiction et la licence. Aux États-Unis, la FAA définit notamment la couverture et sa durée réglementaires. |

L’assurance lancement de la charge utile ne signifie pas que le lanceur du prestataire est lui-même assuré par cette police. La note d’Aon décrit un modèle fréquent où le service de lancement est considéré comme exécuté au démarrage du lanceur, que la mission réussisse ou non ; le contrat exact reste déterminant. L’assurance achetée par le client peut donc couvrir le coût de remplacement du satellite et inclure le coût du lancement dans la somme déclarée. Les polices distinguent aussi les pertes totales et partielles.

La prime est généralement un **taux appliqué à la valeur assurée**, qui peut inclure la charge utile et le coût du lancement, et non uniquement un pourcentage du tarif du lanceur. Le taux dépend entre autres de l’historique de la variante du lanceur, de l’héritage du satellite, du profil de mission, du montant assuré et de l’état du marché. Il ne correspond donc pas mécaniquement à la probabilité d’échec affichée dans le jeu.

À titre de repère de marché daté, le rapport Aon Q1 2026 indique pour ses taux de lancement normalisés à une couverture « lancement + 12/16 mois » un taux typique de **12,5 %**, avec des valeurs annuelles min/max de **9,5 % à 24,5 %** dans son tableau 2024–2026. Ce sont des observations de marché, pas un tarif universel ni une constante à recopier dans l’économie du jeu.

### Règle de jeu validée et modalités proposées

**Décision validée : l’assurance est facultative.** Elle est disponible aussi bien pour une mission qui transporte la charge utile d’un client que pour les missions et actifs de l’entreprise.

1. **Charge utile cliente** : le joueur peut ajouter une couverture facultative au contrat de lancement pour couvrir le risque associé au lancement du satellite ou de l’autre charge utile du client. Le contrat indique qui souscrit et paie la prime — client ou entreprise — ainsi que la part du risque qui reste à leur charge.
2. **Actifs de l’entreprise** : le joueur peut choisir d’assurer son satellite, un autre équipement ou la valeur de lancement de sa propre mission. Ces éléments peuvent être présentés comme des postes de couverture séparés afin que le joueur choisisse ce qu’il protège.
3. Le joueur choisit une couverture nulle, partielle ou complète et voit avant le lancement la prime, le montant couvert et la part qui restera à sa charge en cas de perte.
4. L’écran affiche séparément le **risque d’échec** estimé et le **devis d’assurance**. La prime dépend du montant assuré et des conditions du risque ; elle ne se déduit pas directement du pourcentage d’échec.
5. Pour une première abstraction, la valeur assurable peut inclure la charge utile et le coût de lancement. La prime est calculée comme un taux du montant assuré. L’interface peut également afficher l’équivalent en **pourcentage du prix du lancement** pour faciliter la comparaison.
6. Dans l’univers du jeu, l’entreprise achète cette couverture à un prestataire d’assurance spatial. Elle ne paie pas elle-même les sinistres comme un assureur (auto-assurance), sauf si une mécanique financière dédiée est ajoutée plus tard.
7. Un sinistre couvert est indemnisé selon le niveau de perte prévu au contrat ; il ne rembourse pas automatiquement tous les revenus futurs ni toutes les pénalités commerciales. Franchise et exclusions restent à définir.
8. La responsabilité envers les tiers est un système séparé, surtout utile plus tard quand l’entreprise possède ses propres lanceurs et pas de tir. Elle ne remplace pas l’assurance facultative de la charge utile ou de la mission.

Les détails à calibrer restent le barème de prime, les niveaux de couverture disponibles, les franchises et les clauses contractuelles. Le principe d’assurance facultative sur les charges utiles clientes et sur les actifs propres est acté.

## Recherche pendant la phase

La recherche commence dès la première phase et progresse en parallèle de l’activité commerciale. Le joueur choisit des projets et affecte des moyens plutôt que d’attendre une phase dédiée. Les contrats et missions peuvent fournir les fonds, les résultats d’essais ou les données nécessaires pour orienter ces recherches.

La recherche peut ouvrir progressivement :

- une meilleure sélection et évaluation des prestataires ;
- des améliorations de fiabilité, d’intégration de charge utile et d’assurance qualité ;
- des missions et contrats supplémentaires ;
- la maîtrise interne de systèmes jusque-là accessibles comme services commerciaux ;
- à terme, la conception, la production de lanceurs et l’exploitation de pas de tir.

Une technologie recherchée, un service acheté et une infrastructure possédée restent trois états distincts. Acheter un lancement donne accès à une capacité commerciale ; cela ne signifie pas que l’entreprise maîtrise le lanceur ou possède l’usine et le pas de tir nécessaires.

## Garde-fous de conception

- Une première mission est disponible sans recherche préalable.
- Le joueur compare coût, durée, risque et récompense avant de s’engager.
- Le risque reste visible et compréhensible ; les échecs ne sont pas des événements arbitraires sans explication.
- Les profils d’entreprise modifient les options de départ sans enfermer le joueur dans une seule stratégie.
- Les contrats sûrs ont une utilité économique, même quand les contrats à haut risque offrent de meilleurs gains ou davantage de données.
- Les conséquences d’un échec créent un défi et une possibilité de rebond, pas une impasse de progression.

## Décisions à prendre ensemble

1. La première mission est-elle un contrat client, une mission propre de prospection, ou le joueur choisit-il entre les deux ?
2. La recherche consomme-t-elle uniquement de l’argent et du temps, ou également des données, des résultats d’essais et des pièces de mission ?
3. Les contrats sont-ils générés en continu, renouvelés par lots ou proposés par une campagne de clients identifiés ?
4. Pour une charge utile cliente, la prime est-elle payée par défaut par le client en option ou intégrée à une offre de lancement de l’entreprise ?
5. Le risque est-il affiché comme un pourcentage précis accompagné d’une explication, ou comme une fourchette jusqu’à ce que l’entreprise ait davantage de données ?
6. Quels critères marquent le passage de la phase 1.1 commerciale à la phase 1.2 industrielle : trésorerie stable, capacité de recherche, réputation, nombre de missions réussies ou combinaison de critères ?

## Séparation des faits et des règles

Cette boucle et ses conséquences sont des **propositions de gameplay**, pas des faits documentés par les sources techniques. Les sources de lanceurs et de fiabilité seront attachées aux fiches concernées lors de la conception des contrats et du modèle de risque. Les probabilités de jeu devront rester clairement identifiées comme des paramètres de simulation.

### Références sur l’assurance spatiale

- Aon, *Q1 2026 Space Insurance Market Report*, tableau des taux de lancement L+12/16 mois et taux observés normalisés à L+1 : [rapport PDF](https://assets.aon.com/-/media/files/aon/capabilities/risk-transfer/space-insurance-market-report---q1-2026.pdf), consulté le 14 décembre 2026.
- Aon Risk Solutions, *Insuring Space Activities*, sections sur l’assurance pré-lancement, lancement, valeur assurée et souscription : [rapport PDF](https://www.aon.com/russia/files/Insuring_Space_Activities_whitepaper.pdf), consulté le 14 décembre 2026.
- FAA, 14 CFR Part 440, durée et conditions de responsabilité financière pour les lancements et rentrées autorisés aux États-Unis : [texte réglementaire](https://www.govinfo.gov/content/pkg/CFR-2024-title14-vol4/xhtml/CFR-2024-title14-vol4-part440.html), consulté le 14 décembre 2026.
