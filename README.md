# Accessibilité en fauteuil roulant : comparaison entre OpenStreetMap et Kéroul

## Présentation

Ce projet porte sur l’information d’accessibilité en fauteuil roulant des établissements situés dans les centres-villes de Sherbrooke, Trois-Rivières et Québec.

Il vise à comparer les informations publiées dans **OpenStreetMap (OSM)** et dans **Kéroul** pour un échantillon de 20 établissements. L’analyse repose sur :

- Une extraction des données OSM à l’aide de requêtes Overpass, exécutées et documentées avec Python.
- La consultation des fiches Kéroul.
- La préparation des données avec Python.
- La constitution d’un tableau comparatif.
- La rédaction d’un court rapport présentant les ressemblances, les différences et les informations manquantes.

## Problématique

Quelles sont les ressemblances, les différences et les informations manquantes sur l’accessibilité en fauteuil roulant de 20 établissements des centres-villes de Sherbrooke, Trois-Rivières et Québec entre OpenStreetMap et Kéroul ?

## Objectifs

- Sélectionner 20 établissements selon des critères clairement décrits.
- Extraire les informations d’accessibilité disponibles dans OpenStreetMap à l’aide de requêtes Overpass documentées.
- Consulter les fiches Kéroul et relever les informations d’accessibilité disponibles.
- Préparer les données OSM et Kéroul à l’aide de scripts Python, tout en vérifiant manuellement les correspondances entre établissements.
- Organiser les informations des deux sources dans un tableau comparatif, en conservant les données de chaque source dans des colonnes séparées.
- Présenter les principales ressemblances, différences et informations manquantes dans un court rapport.

## Périmètre et limites

### Territoire et période étudiés

- Centres-villes de Sherbrooke, Trois-Rivières et Québec.
- Les limites précises des secteurs étudiés seront définies après l’exploration des données.
- Les données correspondent à celles disponibles au moment de l’extraction.
- Les dates d’extraction OSM et de consultation des fiches Kéroul sont conservées.
- Aucune analyse historique ni mise à jour en temps réel n’est prévue.

### Résultats attendus

- Un tableau comparatif de 20 établissements.
- Une liste des sources et des dates de collecte.
- Les requêtes OSM utilisées.
- Les fichiers de données préparés.
- Un court rapport comprenant la méthode, les résultats et les limites.

### Limites connues

- Les résultats ne constituent pas une certification de l’accessibilité réelle des établissements.
- L’échantillon n’est pas représentatif de tous les établissements des trois villes.
- Le choix de partir de Kéroul influence les résultats.
- Les classifications des deux sources peuvent être difficiles à comparer.
- Certains établissements peuvent ne pas être retrouvés avec certitude dans OSM.
- Les informations peuvent être absentes, imprécises ou anciennes.

## Équipe

- **Auteure :** Chelali Kamelia
- **Contact :** chek1521@usherbrooke.ca

## Bien démarrer

1. **Clarifier le projet** dans [la définition du projet](docs/project-definition.md) : besoin, question, objectifs et périmètre.
2. **Inventorier les données** dans [l’analyse des données](docs/data-assessment.md) : sources, formats, dates, qualité et conditions d’utilisation.
3. **Décrire l’approche** dans [la conception de la solution](docs/solution-design.md) : sélection des établissements, règles de comparaison et vérifications.
4. **Préparer l’environnement** : Python, tableur et requêtes Overpass, avec documentation des étapes.
5. **Avancer par petites étapes** : vérifier les données et les résultats à chaque étape, puis consigner les décisions et les prochaines actions dans [le journal du projet](docs/project-journal.md).

Ne pas supposer que les informations de deux sources sont comparables parce qu’elles portent sur le même établissement : vérifier la caractéristique décrite, la date et la signification de chaque valeur avant de les comparer.

## Méthode

1. Consulter les conditions d’utilisation des sources.
2. Définir les secteurs et les catégories d’établissements.
3. Préciser les critères de sélection et constituer l’échantillon.
4. Rechercher et relever les informations dans OSM et Kéroul.
5. Préparer les données avec des scripts Python et vérifier manuellement les correspondances entre établissements.
6. Remplir le tableau comparatif selon les règles définies.
7. Vérifier le tableau et les références.
8. Rédiger une synthèse des résultats et des limites.

La répartition proposée de l’échantillon est la suivante, sous réserve de confirmation :

| Ville | Nombre d’établissements |
|---|---:|
| Sherbrooke | 7 |
| Trois-Rivières | 7 |
| Québec | 6 |
| **Total** | **20** |

## Règles de comparaison

| Résultat | Règle |
|---|---|
| Informations semblables | Même caractéristique et situation compatible |
| Informations différentes | Même caractéristique, mais situations contradictoires |
| Comparaison non possible | Signification insuffisamment proche ou information trop imprécise |
| Information non renseignée | Établissement retrouvé, mais information absente |
| Établissement non retrouvé | Établissement non identifié avec certitude |

L’absence d’information n’est jamais interprétée comme une absence d’accessibilité. Une valeur OSM n’est pas automatiquement équivalente à une cote Kéroul. En cas de différence, aucune source n’est présumée correcte.

## Travail préliminaire

Un comptage des éléments OSM portant l’attribut `wheelchair` a été réalisé avec une même requête Overpass appliquée à chaque ville entière.

| Ville | Nodes | Ways | Relations | Total |
|---|---:|---:|---:|---:|
| Sherbrooke | 99 | 59 | 3 | 161 |
| Trois-Rivières | 65 | 33 | 1 | 99 |
| Québec | 362 | 361 | 3 | 726 |
| Drummondville | 5 | 7 | 0 | 12 |

Ces nombres représentent des éléments OSM, et non des établissements distincts. Ils peuvent inclure des doublons entre nodes et ways, des entrées ou d’autres objets.

Ces résultats portent sur les villes entières et non sur les centres-villes. Les écarts peuvent refléter la fréquence à laquelle l’attribut `wheelchair` est renseigné dans OSM. Ils ne permettent donc pas de comparer l’accessibilité des villes.

Drummondville comptant très peu d’éléments, Québec est proposée comme troisième ville, sous réserve de l’avis de l’enseignant et de la disponibilité des fiches Kéroul.

### Exemple repéré dans OSM

- **Établissement :** Dépanneur Denault
- **Lien OSM :** [Dépanneur Denault](https://www.openstreetmap.org/node/2377034296)
- **Identifiant OSM :** node 2377034296
- **Catégorie :** `shop=convenience`
- **Adresse :** 1688, rue Denault
- **Attribut d’accessibilité :** `wheelchair=yes`
- **Date de consultation :** 18 novembre 2026

## Données et reproductibilité

- Le fichier `.gitignore` exclut le contenu du dossier `data/`.
- Seuls les fichiers `.gitkeep` des répertoires `raw/`, `processed/` et `outputs/` préservent la structure du dépôt dans Git.
- Ne pas forcer l’ajout de données au dépôt.
- Ne committer aucun jeu de données, même s’il est petit.
- Documenter plutôt la provenance, la licence et les étapes permettant d’obtenir les données : requêtes Overpass, date d’extraction et dates de consultation des fiches Kéroul.
- Ne jamais committer de secrets : mots de passe, jetons, clés privées ou fichiers de configuration contenant des identifiants.
- Ne publier que les informations dont la redistribution est autorisée.
- Les informations Kéroul ne sont utilisées et publiées que si leurs conditions d’utilisation le permettent.
- Conserver les données originales sans les modifier.
- Placer les données préparées et les résultats dans les répertoires correspondants.
- Conserver les informations des deux sources dans des colonnes séparées.
- Noter les versions des outils et les étapes nécessaires pour reproduire les résultats.

## Travail avec Git

Au début de chaque séance de travail, récupérer les changements du dépôt distant avec :

```bash
git pull --ff-only
```

Si des modifications locales non enregistrées existent ou si Git signale un conflit, sauvegarder le travail et résoudre la situation avant de poursuivre.

Utiliser des commits comme points de sauvegarde. Un commit devrait contenir un changement cohérent et être accompagné d’un message concis.

Exemple :

```bash
git commit -m "docs: compléter la définition du projet"
```

L’assistant IA peut aider à vérifier l’état Git, préparer les messages et exécuter les commandes si le dépôt le permet et si l’autorisation est donnée.

## Structure du dépôt

```text
.
├── data/
│   ├── raw/         # Extractions brutes (non modifiées)
│   ├── processed/   # Données préparées
│   └── outputs/     # Résultats produits (tableau comparatif)
├── docs/            # Cadrage, données, conception et journal
├── src/             # Code éventuel (requêtes, scripts)
├── tests/           # Tests éventuels
└── dashboard/       # Tableau de bord de suivi du projet
    ├── index.html
    └── dashboard-data.json
```

## Suivi du projet

Le dossier `dashboard/` sert à suivre l’avancement du projet : milestones, tâches et décisions.

Pour l’afficher :

1. Ouvrir `dashboard/index.html`.
2. Utiliser l’extension **Live Server** de VS Code.
3. Cliquer sur **Go Live**.

Utiliser des identifiants stables :

- `M-01` pour une milestone.
- `T-001` pour une tâche.
- `D-001` pour une décision.

Ne pas réutiliser les identifiants. Modifier `dashboard/dashboard-data.json` pour ajuster les statuts : **À faire**, **En cours** ou **Terminé**.

Supprimer les quatre décisions marquées **EXEMPLE FICTIF** avant d’utiliser le tableau de bord.

Les décisions structurantes sont ajoutées au journal du projet avec leur statut :

- Confirmée
- En attente
- Reportée
- Suspendue

## Outils et exécution

- **Langage ou environnement :** Python, pour l’extraction OSM, le nettoyage des données, l’aide à l’appariement des établissements et le calcul de nombres simples.
- **Bibliothèques et logiciels :** Overpass Turbo, Python, pandas, tableur (Excel ou LibreOffice Calc), navigateur Web, Git et GitHub.
- **Installation :** installer Python et les bibliothèques nécessaires, puis documenter leurs versions.
- **Exécution :** exécuter les requêtes OSM documentées, lancer les scripts de préparation, relever les fiches Kéroul, vérifier les correspondances, puis produire le tableau comparatif.

## Documentation du projet

- [Définition du projet](docs/project-definition.md)
- [Analyse des données](docs/data-assessment.md)
- [Conception de la solution](docs/solution-design.md)
- [Journal du projet](docs/project-journal.md)

## Validation des développements

Après chaque exécution de tests ou de vérifications, l’assistant IA présente les résultats et demande au développeur de les valider, soit en consultant le rapport, soit en effectuant une vérification manuelle.

Une tâche ou une milestone ne passe au statut **Terminé** qu’après cette confirmation.

## Références et remerciements

- **OpenStreetMap :** Données © contributeurs OpenStreetMap, disponibles sous la licence Open Database License (ODbL). https://www.openstreetmap.org/copyright
- **Kéroul :** fiches consultées, avec dates de consultation à compléter. https://www.keroul.qc.ca/
