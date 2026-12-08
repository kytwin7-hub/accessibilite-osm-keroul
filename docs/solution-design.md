# Conception de la solution

## 1. Résultats attendus

*But : préciser les livrables du projet, leur format et leur utilité.*

| Résultat ou livrable | Description et format | Objectif auquel il répond |
| --- | --- | --- |
| Échantillon de 20 établissements | Liste des établissements retenus (6 à Sherbrooke, 6 à Trois-Rivières, 8 à Québec ; répartition confirmée le 2026-12-06, décision D-004 révisée), échantillon stratifié : 10 établissements dont l'élément OSM porte l'attribut `wheelchair`, 10 présents dans OSM sans cet attribut, les 20 présents dans les deux sources. Critères de sélection décrits ci-dessous ; liste consignée dans le journal du projet, fichier de travail `data/processed/candidats_keroul.csv` (non versionné) | Sélectionner 20 établissements selon des critères clairement décrits |
| Extractions OSM et requêtes Overpass | Requêtes documentées dans `src/` (`overpass_counts.py`, `overpass_downtown.py`, `wheelchair_query.py`) avec leur date d'extraction (2026-12-06) ; fichiers de données dans `data/raw/` (non versionnés) | Extraire les informations d'accessibilité disponibles dans OpenStreetMap |
| Relevé des fiches Kéroul | Informations relevées manuellement (nom, catégorie, adresse, cote, année d'évaluation, URL de la fiche), avec dates de consultation (2026-12-06) ; fichier de travail `data/processed/candidats_keroul.csv` (non versionné), reconstituable à partir de la liste des 20 établissements du journal | Consulter les fiches Kéroul et relever les informations disponibles |
| Données préparées et scripts Python simples | Scripts dans `src/` (bibliothèque standard de Python seulement), données préparées dans `data/processed/` (non versionnées) | Préparer les données tout en vérifiant manuellement les correspondances |
| Tableau comparatif | Une ligne par établissement, colonnes séparées pour OSM et Kéroul, résultat de la comparaison et observation ; produit par `src/comparative_table.py` dans `data/outputs/` (non versionné, régénérable) ; résultats présentés dans le rapport | Organiser les informations des deux sources dans un tableau comparatif |
| Sources et dates de collecte | Documentées dans l'analyse des données (`docs/data-assessment.md`) : sources, formats, dates d'extraction et de consultation, licences et conditions | Garantir la traçabilité des informations |
| Court rapport | Document décrivant la sélection de l'échantillon, la méthode, les résultats et les limites ; format à confirmer (Word ou PDF). Prochaine étape du projet | Présenter les ressemblances, les différences et les informations manquantes |
| Carte fixe de localisation (facultatif) | Image ou PDF ; à confirmer avec l'enseignant | Faciliter la présentation, sans être indispensable |

### Critères de sélection de l'échantillon

Je pars des fiches Kéroul, parce que Kéroul évalue les établissements touristiques et culturels et que chaque fiche donne une cote datée (décision D-001, confirmée le 2026-12-06) :

1. L'établissement a une fiche Kéroul avec une cote (« Accessible », « Partiellement accessible » ou « Non accessible » — une cote « Non accessible » est aussi une information comparable).
2. L'établissement est situé dans le secteur du centre-ville défini ci-dessous (adresse ou coordonnées dans la bbox).
3. L'établissement est identifiable sans ambiguïté (nom et adresse).
4. Je répartis l'échantillon entre les catégories présentes dans le secteur (hébergement, culture et patrimoine, saveurs et traditions, parcs et plein air, sports et loisirs, services touristiques), sans forcer une catégorie absente du secteur.
5. Répartition confirmée le 2026-12-06, puis révisée le même jour (décision D-004) : Sherbrooke 6, Trois-Rivières 6, Québec 8. La révision remplace la répartition initiale 7/7/6 pour permettre l'échantillon stratifié 10/10 décrit au critère suivant, les établissements étiquetés avec fiche Kéroul étant trop rares à Sherbrooke et Trois-Rivières pour atteindre 10 établissements avec attribut dans la répartition initiale.
6. **Stratification selon l'information OSM (confirmée le 2026-12-06)** : l'échantillon compte 10 établissements dont l'élément OSM porte l'attribut `wheelchair` et 10 établissements présents dans OSM sans cet attribut ; les 20 établissements sont présents dans les deux sources (élément OSM et fiche Kéroul). Ce rééquilibrage, décidé après un premier échantillon comptant 17 établissements sans attribut, permet de comparer les deux sources là où OSM renseigne l'accessibilité, tout en documentant les informations manquantes. Il surreprésente volontairement les établissements étiquetés par rapport à leur fréquence réelle dans les secteurs (94 sur 1 336 établissements nommés) : les résultats seront donc présentés par strate et dans l'ensemble, sans prétendre représenter tous les établissements des centres-villes. La répartition par strate et par ville (avec attribut / sans attribut : Sherbrooke 1/5, Trois-Rivières 2/4, Québec 7/1) est inégale, ce qui reflète la disponibilité réelle des établissements étiquetés ayant une fiche Kéroul : 11 trouvés après 25 vérifications (Sherbrooke 1, Trois-Rivières 2, Québec 8), dont 10 retenus.

Si un secteur compte moins de fiches Kéroul que le nombre visé, je documente le manque et j'ajuste la répartition dans le journal, sans élargir le secteur en silence.

Cas particulier documenté : à Trois-Rivières, le Musée POP et la Vieille prison partagent la même adresse (200, rue Laviolette) mais ont deux fiches Kéroul avec des cotes différentes (« Accessible » et « Non accessible »). Les deux fiches sont conservées dans l'échantillon : la comparaison montre comment OSM représente ce site (deux éléments distincts), ce qui est un cas concret de différence de granularité entre les sources.

### Secteurs étudiés (confirmés le 2026-12-06, décision D-003)

Je définis chaque centre-ville par une boîte englobante (bbox) utilisée dans les requêtes Overpass.

| Ville | Secteur visé | Bbox confirmée (sud, ouest, nord, est) |
|---|---|---|
| Sherbrooke | Centre-ville (rues Wellington, King, Frontenac) | 45.395, -71.905, 45.412, -71.880 |
| Trois-Rivières | Centre-ville (rue des Forges, boulevard du Saint-Maurice) | 46.335, -72.560, 46.352, -72.525 |
| Québec | Vieux-Québec et Saint-Roch | 46.805, -71.225, 46.820, -71.195 |

Le secteur de Québec reste plus dense en établissements (741 établissements nommés contre 358 à Sherbrooke et 237 à Trois-Rivières), ce qui est signalé comme limite dans l'analyse des données.

### Règles de comparaison

| Résultat | Règle |
|---|---|
| Informations semblables | Même caractéristique et situation compatible |
| Informations différentes | Même caractéristique, mais situations contradictoires |
| Comparaison non possible | Signification insuffisamment proche ou information trop imprécise |
| Information non renseignée | Établissement retrouvé, mais information absente |
| Établissement non retrouvé | Établissement non identifié avec certitude |

L'absence d'information n'est jamais interprétée comme une absence d'accessibilité. Une valeur OSM n'est pas automatiquement équivalente à une cote Kéroul. En cas de différence, aucune source n'est présumée correcte.

Lecture des valeurs (à appliquer avec prudence, cas par cas) :

- OSM `wheelchair=yes` et Kéroul « Accessible » : situations compatibles.
- OSM `wheelchair=limited` et Kéroul « Partiellement accessible » : situations compatibles.
- OSM `wheelchair=no` et Kéroul « Non accessible » : situations compatibles (semblables).
- OSM `wheelchair=no` avec une cote Kéroul « Accessible » ou « Partiellement accessible » : situations contradictoires.
- OSM `wheelchair=yes` et Kéroul « Non accessible » : situations contradictoires (différentes).
- OSM `wheelchair=yes` avec Kéroul « Partiellement accessible » : à examiner — la signification peut ne pas être assez proche (comparaison non possible) ou contradictoire selon ce que décrivent les deux sources.
- OSM `wheelchair=limited` et Kéroul « Accessible » ou « Non accessible » : à examiner.

## 2. Flux de traitement

*But : décrire les principales étapes, des données d'entrée aux résultats.*

| Étape | Données d'entrée | Traitement prévu | Résultat |
| --- | --- | --- | --- |
| 1. Définir les secteurs et les catégories | Exploration préliminaire OSM, fiches Kéroul | Délimiter les trois centres-villes par bbox et retenir les catégories présentes dans les secteurs ; secteurs confirmés le 2026-12-06 (D-003) | Secteurs et catégories retenus |
| 2. Constituer l'échantillon | Liste des établissements Kéroul des secteurs retenus | Appliquer les critères de sélection ; répartition 6 / 6 / 8 et stratification 10/10 (D-004 révisée) | Liste de 20 établissements |
| 3. Extraire les données OSM | Requêtes Overpass, secteurs retenus | Scripts Python simples (`overpass_counts.py`, `overpass_downtown.py`, `wheelchair_query.py`) qui exécutent les requêtes sans imposer l'attribut `wheelchair` | Extraction brute et date d'extraction (2026-12-06) |
| 4. Relever les fiches Kéroul | Fiches Kéroul des établissements retenus | Relevé manuel du nom, de la catégorie, de l'adresse, de la cote, de l'année d'évaluation et de l'URL, si leur utilisation est permise | Relevé Kéroul daté (2026-12-06) |
| 5. Nettoyer et normaliser | Extraction OSM, relevé Kéroul | Uniformiser noms, adresses et valeurs (`yes`, `limited`, `no`, autres valeurs, absent) avec la bibliothèque standard de Python (`csv`, `json`, `re`, `unicodedata`, `difflib`) | Données préparées |
| 6. Apparier les établissements | Données préparées | Proposer des correspondances par script (`matching.py` : nom, adresse, localisation), puis valider manuellement ; trois corrections manuelles documentées dans le code (`MANUAL_CORRECTIONS`) | Correspondances confirmées ou incertaines |
| 7. Classer les résultats | Correspondances confirmées | Appliquer les règles de comparaison (semblables, différentes, comparaison non possible, non renseignée, non retrouvé) dans `comparative_table.py` | Résultat et observation par établissement |
| 8. Produire le tableau comparatif | Résultats classés | Assembler le tableau, sources dans des colonnes séparées, et calculer quelques nombres simples sur l'échantillon (présentés par strate et pour l'ensemble) | Tableau comparatif final : 4 semblables, 1 différentes, 5 à examiner, 10 non renseignées |
| 9. Rédiger le rapport | Tableau, notes sur la méthode | Rédiger la méthode, les résultats et les limites, en définissant explicitement chaque catégorie de comparaison | Court rapport (prochaine étape) |

Le cheminement, des données brutes jusqu'au résultat :

```mermaid
flowchart TD
    A[Requêtes Overpass<br/>comptages et extraction des centres-villes] --> B[Données OSM brutes<br/>data/raw/]
    B --> C[Résumé des établissements<br/>osm_centre_ville_resume.csv]
    D[Fiches Kéroul consultées<br/>cote, année, date] --> E[Échantillon stratifié de 20<br/>candidats_keroul.csv]
    C --> F[Appariement par nom et adresse<br/>matching.py]
    E --> F
    F --> G[Vérification manuelle<br/>des 20 appariements]
    G --> H[Règles de comparaison<br/>comparative_table.py]
    H --> I[Tableau comparatif final<br/>tableau-comparatif.csv]
    I --> J[Rapport<br/>méthode, résultats, limites]
```

Aucune bibliothèque externe n'est utilisée : le projet ne demande ni traitement géométrique ni reprojection (les requêtes par boîte englobante sont exécutées côté serveur par Overpass), donc la bibliothèque standard de Python suffit et reste entièrement maîtrisable. Les bibliothèques géomatiques vues au cours (geopandas, rasterio, shapely, pyproj) deviendraient nécessaires si le projet devait calculer des géométries ou produire des cartes, ce qui n'est pas le cas ici.

Avancement au 2026-12-07 : **étape 4 terminée — le tableau comparatif est constitué et vérifié** (étapes 1 à 8 du flux ci-dessus réalisées) ; l'étape 9, le rapport, est la prochaine étape.

## 3. Tests et vérifications

*But : prévoir comment vérifier que les traitements fonctionnent et que les résultats sont cohérents.*

| Élément à vérifier | Vérification prévue | Résultat attendu |
| --- | --- | --- |
| Traitement des valeurs `wheelchair` | Tests automatisés (`tests/test_matching.py`, 18 tests) sur les valeurs `yes`, `limited`, `no` et l'absence d'attribut | Chaque valeur est conservée telle quelle ; une valeur absente n'est jamais transformée en `no` |
| Doublons | Test sur un établissement représenté par un node et un way ; contrôle des identifiants OSM du tableau | Un établissement n'est compté qu'une fois |
| Échantillon | Comptage et contrôle des identifiants | 20 établissements distincts dans les secteurs retenus (6 / 6 / 8 ; 10 avec attribut OSM, 10 sans) |
| Système de coordonnées | Vérifier le CRS des coordonnées extraites d'OSM | Coordonnées en WGS 84 (EPSG:4326), documentées ; aucune reprojection nécessaire car aucune distance n'est calculée |
| Emprise des secteurs | Vérifier que chaque établissement se situe dans le secteur défini | Tous les établissements sont à l'intérieur des limites retenues |
| Géométries et type d'objet | Distinguer node, way, relation, entrée et bâtiment | Un établissement n'est pas confondu avec une entrée ou un objet voisin |
| Correspondance OSM / Kéroul | Vérification manuelle du nom, de l'adresse et de la localisation (liens OSM et Kéroul ouverts un à un) | Correspondances confirmées ; cas incertains signalés et non traités comme confirmés |
| Valeurs et références notées | Relire un échantillon de lignes en les comparant aux sources | Valeurs originales, liens et dates correspondent aux sources |
| Application des règles de comparaison | Relire le classement de chaque ligne selon les cinq catégories ; tests sur les règles dans `tests/test_matching.py` | Règles appliquées de manière cohérente |
| Informations absentes et incertaines | Contrôler le tableau | Elles sont signalées et jamais interprétées comme une absence d'accessibilité |
| Conclusions du rapport | Comparer le rapport au tableau | Les conclusions correspondent aux observations du tableau |
| Données et secrets non versionnés | Examiner les fichiers indexés avant chaque commit | Aucun jeu de données ni secret dans le dépôt |
| Validation des résultats | Présenter les résultats des vérifications | Résultats validés par l'étudiante avant de marquer une tâche Terminé |

État des vérifications au 2026-12-07 : les 20 appariements ont été vérifiés manuellement et confirmés corrects ; la reprise du traitement reproduit le tableau final à l'identique ; les 18 tests automatisés passent.
