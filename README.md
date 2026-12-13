# Accessibilité en fauteuil roulant : comparaison entre OpenStreetMap et Kéroul

## Présentation

Ce projet porte sur l'information d'accessibilité en fauteuil roulant des établissements situés dans les centres-villes de Sherbrooke, Trois-Rivières et Québec.

Il vise à comparer les informations publiées dans **OpenStreetMap (OSM)** et dans **Kéroul** pour un échantillon de 20 établissements. L'analyse repose sur :

- Une extraction des données OSM à l'aide de requêtes Overpass, exécutées et documentées avec Python.
- La consultation des fiches Kéroul.
- La préparation des données avec Python.
- La constitution d'un tableau comparatif.
- La rédaction d'un court rapport présentant les ressemblances, les différences et les informations manquantes.

## Problématique

Quelles sont les ressemblances, les différences et les informations manquantes sur l'accessibilité en fauteuil roulant de 20 établissements des centres-villes de Sherbrooke, Trois-Rivières et Québec entre OpenStreetMap et Kéroul ?

## Objectifs

1. Sélectionner 20 établissements selon des critères clairement décrits.
2. Extraire les informations d'accessibilité disponibles dans OpenStreetMap à l'aide de requêtes Overpass documentées.
3. Consulter les fiches Kéroul et relever les informations d'accessibilité disponibles.
4. Préparer les données OSM et Kéroul à l'aide de scripts Python, tout en vérifiant manuellement les correspondances entre établissements.
5. Organiser les informations des deux sources dans un tableau comparatif, en conservant les données de chaque source dans des colonnes séparées.
6. Présenter les principales ressemblances, différences et informations manquantes dans un court rapport.

## Périmètre et limites

### Territoire et période étudiés

- Centres-villes de Sherbrooke, Trois-Rivières et Québec, délimités par des boîtes englobantes (bbox) documentées dans la conception de la solution et confirmées le 2026-12-06.
- Les données correspondent à celles disponibles au moment de l'extraction.
- Les dates d'extraction OSM et de consultation des fiches Kéroul sont conservées.
- Aucune analyse historique ni mise à jour en temps réel n'est prévue.

### Résultats attendus

- Un tableau comparatif de 20 établissements.
- Les sources et les dates de collecte, documentées dans l'analyse des données.
- Les requêtes OSM utilisées.
- Les fichiers de données préparés.
- Un court rapport comprenant la méthode, les résultats et les limites.

### Limites connues

- Les résultats ne constituent pas une certification de l'accessibilité réelle des établissements.
- L'échantillon n'est pas représentatif de tous les établissements des trois villes.
- Le choix de partir de Kéroul influence les résultats.
- Les établissements avec attribut `wheelchair` sont volontairement surreprésentés dans l'échantillon (10 sur 20, contre environ 7 % dans les centres-villes) : les proportions observées dans le tableau ne doivent pas être généralisées. Les résultats sont présentés par strate et pour l'ensemble.
- Les classifications des deux sources peuvent être difficiles à comparer.
- Les 20 appariements ont été vérifiés manuellement et confirmés ; aucun établissement n'est « non retrouvé ».
- Les informations peuvent être absentes, imprécises ou anciennes (une fiche Kéroul date de 2009 (Hôtel Gouverneur) et une fiche (Maison de la culture de Trois-Rivières) n'indique aucune année d'évaluation).

## Équipe

- Auteure : Kamelia Chelali
- Contact : chek1521@usherbrooke.ca

L'assistant IA m'a aidée à comprendre les étapes du projet et à faciliter le cheminement (explications des notions et des étapes). Les décisions, la vérification des appariements et la validation des résultats sont les miennes.

## Avancement

État au 2026-12-13 : **projet terminé — rapport finalisé, tableau comparatif vérifié et codes réécrits.**

- **Extraction OSM (faite)** : 1 336 établissements nommés dans les trois centres-villes, dont 94 portent l'attribut `wheelchair` (environ 7 %) : Sherbrooke 9 sur 358, Trois-Rivières 12 sur 237, Québec 73 sur 741. Le résultat principal est donc la **rareté de l'information d'accessibilité dans OSM**. De plus, les établissements à la fois étiquetés dans OSM et évalués par Kéroul sont encore plus rares : 11 trouvés après vérification de 25 fiches plausibles (Sherbrooke 1, Trois-Rivières 2, Québec 8).
- **Échantillon (fait)** : 20 établissements présents dans les deux sources, stratifiés 10 avec attribut OSM / 10 sans. Mon premier échantillon comptait 17 établissements sans attribut, ce qui rendait la comparaison pauvre ; je l'ai rééquilibré après avoir vérifié les fiches Kéroul des établissements étiquetés des trois secteurs.
- **Appariement et vérification (faits)** : j'ai vérifié manuellement les 20 appariements et confirmé qu'ils sont corrects. Trois corrections manuelles sont documentées : Brûlerie FARO, Vieille prison et Funiculaire.
- **Tableau comparatif (fait)** : 4 informations semblables, 1 information différente (Le Concorde), 5 comparaisons non possibles (à examiner) et 10 informations non renseignées, aucun établissement « non retrouvé ». Les 10 « informations non renseignées » correspondent exactement à la strate sans attribut `wheelchair` : elles découlent du plan d'échantillonnage (10/10) et ne mesurent pas la fréquence de l'information manquante. Ce sont les comptages d'ensemble ci-dessus qui renseignent sur la rareté de l'attribut dans OSM. Dans la strate avec attribut (10 établissements), 4 comparaisons sont semblables, 1 différente et 5 sont à examiner, surtout à cause de la différence de granularité entre `wheelchair` (accès de base, souvent l'entrée) et la cote Kéroul (visite complète).
- **Rapport (fait)** : problématique, méthode, catégories de comparaison définies, résultats, limites et conclusion. Les résultats reposent sur l'extraction du 2026-12-06 ; un programme d'actualisation (`main.py`, `src/refresh_osm_sample.py`) permet de récupérer plus tard les valeurs OSM à jour des 20 établissements, sans modifier les évaluations Kéroul.

Prochaine étape : remise sur Moodle avant le lundi 14 décembre 2026, minuit (rapport, tableau comparatif et codes).

## Méthode

1. Consulter les conditions d'utilisation des sources.
2. Définir les secteurs et les catégories d'établissements.
3. Préciser les critères de sélection et constituer l'échantillon.
4. Rechercher et relever les informations dans OSM et Kéroul.
5. Préparer les données avec des scripts Python et vérifier manuellement les correspondances entre établissements.
6. Remplir le tableau comparatif selon les règles définies.
7. Vérifier le tableau et les références.
8. Rédiger une synthèse des résultats et des limites.

La répartition de l'échantillon, révisée et confirmée le 2026-12-06 (décision D-004) :

| Ville | Nombre d'établissements |
|---|---|
| Sherbrooke | 6 |
| Trois-Rivières | 6 |
| Québec | 8 |
| Total | 20 |

L'échantillon est stratifié selon l'information OSM : 10 établissements dont l'élément OSM porte l'attribut `wheelchair`, 10 présents dans OSM sans cet attribut. Les 20 établissements sont présents dans les deux sources.

## Règles de comparaison

| Résultat | Règle |
|---|---|
| Informations semblables | Même caractéristique et situation compatible |
| Informations différentes | Même caractéristique, mais situations contradictoires |
| Comparaison non possible | Signification insuffisamment proche ou information trop imprécise |
| Information non renseignée | Établissement retrouvé, mais information absente |
| Établissement non retrouvé | Établissement non identifié avec certitude |

L'absence d'information n'est jamais interprétée comme une absence d'accessibilité. Une valeur OSM n'est pas automatiquement équivalente à une cote Kéroul : avant de comparer, il faut vérifier la caractéristique décrite, la date et la signification de chaque valeur. En cas de différence, aucune source n'est présumée correcte.

## Travail réalisé

Un comptage des éléments OSM portant l'attribut `wheelchair` a été réalisé avec une même requête Overpass appliquée à chaque ville entière (premier comptage, puis revérification le 2026-12-06 : les deux valeurs sont indiquées, « avant → après »).

| Ville | Nodes | Ways | Relations | Total |
|---|---|---|---|---|
| Sherbrooke | 99 → 100 | 59 → 59 | 3 → 3 | 161 → 162 |
| Trois-Rivières | 65 → 73 | 33 → 45 | 1 → 3 | 99 → 121 |
| Québec | 362 → 363 | 361 → 364 | 3 → 3 | 726 → 730 |
| Drummondville | 5 → 5 | 7 → 9 | 0 → 0 | 12 → 14 |

Ces nombres représentent des éléments OSM, et non des établissements distincts. Ils peuvent inclure des doublons entre nodes et ways, des entrées ou d'autres objets. Les écarts entre les deux comptages, notamment à Trois-Rivières, sont documentés dans `docs/data-assessment.md`.

Ces résultats portent sur les villes entières et non sur les centres-villes. Les écarts entre villes peuvent refléter la fréquence à laquelle l'attribut `wheelchair` est renseigné dans OSM. Ils ne permettent donc pas de comparer l'accessibilité des villes.

Drummondville comptant très peu d'éléments (14), Québec est retenue comme troisième ville (décision D-002, confirmée le 2026-12-06).

Extraction des établissements nommés des trois centres-villes (2026-12-06) :

| Secteur | Établissements nommés | Avec attribut `wheelchair` |
|---|---|---|
| Sherbrooke | 358 | 9 |
| Trois-Rivières | 237 | 12 |
| Québec | 741 | 73 |
| Total | 1 336 | 94 |

## Exemple repéré dans OSM

- Établissement : Dépanneur Denault
- Lien OSM : https://www.openstreetmap.org/node/2377034296
- Identifiant OSM : node 2377034296
- Catégorie : `shop=convenience`
- Adresse : 1688, rue Denault
- Attribut d'accessibilité : `wheelchair=yes`
- Date de consultation : 2026-11-18

## Données et reproductibilité

- Le fichier `.gitignore` exclut le contenu du dossier `data/` (extractions brutes, données préparées et résultats produits, dont le tableau comparatif). Seuls les fichiers `.gitkeep` des répertoires `raw/`, `processed/` et `outputs/` préservent la structure du dépôt.
- Ne pas forcer l'ajout de données au dépôt et ne committer aucun jeu de données, même petit.
- Le tableau comparatif final n'est donc pas versionné : il est régénérable avec `src/comparative_table.py`, et ses résultats sont présentés dans le rapport du projet.
- Les données Kéroul relevées à la main (étape 3 de l'exécution) ne sont pas versionnées non plus : le fichier `data/processed/candidats_keroul.csv` se reconstitue à partir de la liste des 20 établissements consignée dans le journal du projet (`docs/project-journal.md`), en recherchant chaque fiche dans le répertoire Kéroul (fiches consultées le 2026-12-06).
- Documenter la provenance, la licence et les étapes permettant d'obtenir les données : requêtes Overpass, date d'extraction et dates de consultation des fiches Kéroul.
- Ne jamais committer de secrets : mots de passe, jetons, clés privées ou fichiers de configuration contenant des identifiants.
- Ne publier que les informations dont la redistribution est autorisée.
- Les informations Kéroul sont utilisées en citation académique limitée aux fiches consultées (nom, cote, dates) : aucune licence ouverte n'a été trouvée pour ces données.
- Conserver les données originales sans les modifier.
- Placer les données préparées et les résultats dans les répertoires correspondants.
- Conserver les informations des deux sources dans des colonnes séparées.
- Noter les versions des outils et les étapes nécessaires pour reproduire les résultats.

## Installation / Exécution du code

### Prérequis

- Python 3.10 ou plus récent (version utilisée : Python 3.12.3).
- Aucune bibliothèque externe n'est requise : les scripts et les tests n'utilisent que la bibliothèque standard de Python (`urllib`, `json`, `csv`, `difflib`, `re`, `unicodedata`, `datetime`, `time`, `unittest`). Le fichier `requirements.txt` documente ce choix ; il n'y a donc rien à installer avec `pip`.
- Une connexion Internet pour les requêtes Overpass (scripts d'extraction seulement).

### Exécution

À lancer depuis la racine du dépôt, dans cet ordre :

1. `python src/overpass_counts.py` — revérifie les comptages `wheelchair` par ville entière ; résultat dans `data/raw/overpass_counts_villes.json`.
2. `python src/overpass_downtown.py` — extrait les établissements nommés des trois centres-villes ; réponses brutes dans `data/raw/`, résumé dans `data/processed/osm_centre_ville_resume.csv`.
3. Consulter les fiches Kéroul des établissements retenus et les relever dans `data/processed/candidats_keroul.csv` (nom, catégorie, adresse, cote, année d'évaluation, URL, date de consultation).
4. `python src/matching.py` — propose un appariement OSM pour chaque établissement Kéroul ; résultat dans `data/processed/appariement_propose.csv`. Vérifier ensuite manuellement chaque appariement en ouvrant le lien OSM et la fiche Kéroul.
5. `python src/comparative_table.py` — produit le tableau comparatif dans `data/outputs/tableau-comparatif.csv` (appariements vérifiés manuellement le 2026-12-06).
6. `python src/wheelchair_query.py` — liste tous les éléments nommés portant l'attribut `wheelchair` dans les trois secteurs ; résultat dans `data/processed/osm_wheelchair_centres_villes.csv`.
7. (Optionnel, après le projet) `python main.py` — actualise les valeurs OSM des 20 établissements de l'échantillon (`src/refresh_osm_sample.py`) ; les évaluations Kéroul ne sont pas modifiées.

Les serveurs Overpass publics peuvent répondre temporairement HTTP 502 : les scripts essaient trois serveurs avec réessais.

### Tests

`python -m unittest discover -s tests` — vérifie la normalisation des noms, le calcul de similarité, les seuils d'appariement et les règles de comparaison (18 tests).

## Travail avec Git

Au début de chaque séance de travail, récupérer les changements du dépôt distant avec :

    git pull --ff-only

Si des modifications locales non enregistrées existent ou si Git signale un conflit, sauvegarder le travail et résoudre la situation avant de poursuivre.

Utiliser des commits comme points de sauvegarde. Un commit devrait contenir un changement cohérent et être accompagné d'un message concis.

Exemple :

    git commit -m "docs: compléter la définition du projet"

## Structure du dépôt

    .
    ├── data/
    │   ├── raw/         # Extractions brutes (non modifiées)
    │   ├── processed/   # Données préparées
    │   └── outputs/     # Résultats produits (tableau comparatif)
    ├── docs/            # Cadrage, données, conception, rapport et journal
    ├── src/             # Scripts Python (requêtes, appariement, tableau)
    ├── tests/           # Tests unitaires
    └── dashboard/       # Tableau de bord de suivi du projet
        ├── index.html
        └── dashboard-data.json

## Suivi du projet

Le dossier `dashboard/` sert à suivre l'avancement du projet : milestones, tâches et décisions.

Pour l'afficher :

- Ouvrir `dashboard/index.html`.
- Utiliser l'extension Live Server de VS Code.
- Cliquer sur Go Live.

Utiliser des identifiants stables :

- M-01 pour une milestone.
- T-001 pour une tâche.
- D-001 pour une décision.

Ne pas réutiliser les identifiants. Modifier `dashboard/dashboard-data.json` pour ajuster les statuts : À faire, En cours ou Terminé.

Les décisions structurantes sont ajoutées au journal du projet avec leur statut : Confirmée, En attente, Reportée, Suspendue.

## Outils

- **Langage** : Python, pour l'extraction OSM, la préparation des données, l'aide à l'appariement des établissements et la production du tableau comparatif.
- **Bibliothèques et logiciels** : bibliothèque standard de Python seulement (aucune bibliothèque externe ; voir `requirements.txt`), Overpass Turbo, tableur (Excel ou LibreOffice Calc), navigateur Web, Git et GitHub. Les bibliothèques géomatiques du cours (geopandas, rasterio, shapely, pyproj) ne sont pas requises : les requêtes par boîte englobante sont exécutées côté serveur par Overpass, et le projet ne calcule ni géométries ni reprojections.

## Documentation du projet

- Définition du projet (`docs/project-definition.md`)
- Analyse des données (`docs/data-assessment.md`)
- Conception de la solution (`docs/solution-design.md`)
- Journal du projet (`docs/project-journal.md`)

## Validation des développements

Après chaque exécution de tests, je vérifie les résultats et je contrôle manuellement les appariements avant de les retenir. Une tâche ou une milestone ne passe au statut Terminé qu'après cette vérification. L'assistant IA m'aide à comprendre les résultats et à préparer les vérifications ; la validation finale reste la mienne.

## Références et remerciements

- OpenStreetMap : Données © contributeurs OpenStreetMap, disponibles sous la licence Open Database License (ODbL). https://www.openstreetmap.org/copyright
- Kéroul : fiches consultées le 2026-12-06 (dates de consultation dans le tableau comparatif). https://www.keroul.qc.ca/fr/voyage/etablissement
- Structure du dépôt et conventions de suivi adaptées du modèle de projet du cours GMQ710 (voirinprof/my_first_gmq_project).
