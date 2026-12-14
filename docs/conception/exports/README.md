# Arbre technologique — Knowledge Graph Map

Ouvrir `arbre-technologique.html` dans un navigateur. Sur macOS, depuis la racine du projet :

```sh
open docs/conception/exports/arbre-technologique.html
```

La page interactive est générée avec [knowledge-graph-map](https://github.com/AragornZJF/knowledge-graph-map) 1.1.5. Elle propose une disposition par forces, un thème sombre et sept catégories. Le fichier est local ; aucun hébergement n'est nécessaire. Les bibliothèques et styles du modèle sont chargés depuis des CDN : une connexion Internet reste nécessaire.

## Données et régénération

Le fichier `arbre-technologique.json` contient 45 technologies et 63 relations au format documenté : `meta`, `nodes`, `links`, `categories`. Chaque nœud possède `id`, `name`, `category` et `weight`. Le poids uniforme de 60 règle seulement la taille visuelle, pas le coût ou la maturité de la technologie.

Les champs supplémentaires `description`, `prerequisites` et `evidence` conservent les effets, conditions et sources de la table de conception. Ils ne sont pas nécessairement affichés par le modèle HTML standard. Les liens alternatifs portent la relation « Alternative possible » ; consulter les conditions exactes dans le JSON ou le [document de conception](../03-technologies.md). Le graphe ne calcule aucun déblocage.

Pour régénérer la page après modification du JSON :

```sh
npx --yes knowledge-graph-map@1.1.5 -f docs/conception/exports/arbre-technologique.json -o docs/conception/exports/arbre-technologique.html --no-open
```

La génération a été exécutée avec le paquet officiel installé temporairement hors du projet. Les données ont passé son validateur (poids, identifiants, références et absence de cycle). Le HTML a été généré ; son interaction dans un navigateur n'a pas été vérifiée.

La table de conception reste la référence ; actualiser cet instantané lors de ses modifications. Les anciens exports cosmo-flow et graph-tui ont été retirés du projet ; les outils installés sur la machine ne sont pas désinstallés.
