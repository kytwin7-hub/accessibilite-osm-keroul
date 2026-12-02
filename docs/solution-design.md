# Conception de la solution

## 1. Résultats attendus

**But :** préciser les livrables du projet, leur format et leur utilité.

| Résultat ou livrable | Description et format | Objectif auquel il répond |
|---|---|---|
| Échantillon de 20 établissements | Liste des établissements retenus (7 à Sherbrooke, 7 à Trois-Rivières, 6 à Québec, à confirmer), avec les critères de sélection décrits ; tableur (.xlsx ou .csv) | Sélectionner 20 établissements selon des critères clairement décrits |
| Extractions OSM et requêtes Overpass | Requêtes documentées avec leur date d’extraction ; fichiers de données dans `data/raw/` (non versionnés) | Extraire les informations d’accessibilité disponibles dans OpenStreetMap |
| Relevé des fiches Kéroul | Informations relevées manuellement, avec dates de consultation ; tableur | Consulter les fiches Kéroul et relever les informations disponibles |
| Données préparées et scripts Python simples | Scripts dans `src/`, données préparées dans `data/processed/` (non versionnées) | Préparer les données tout en vérifiant manuellement les correspondances |
| Tableau comparatif | Une ligne par établissement, colonnes séparées pour OSM et Kéroul, résultat de la comparaison et observation ; tableur (.xlsx ou .csv) | Organiser les informations des deux sources dans un tableau comparatif |
| Liste des sources et des dates de collecte | Tableau ou section du rapport | Garantir la traçabilité des informations |
| Court rapport | Document décrivant la sélection de l’échantillon, la méthode, les résultats et les limites ; format à préciser (Word ou PDF) | Présenter les ressemblances, les différences et les informations manquantes |
| Carte fixe de localisation (facultatif) | Image ou PDF ; à confirmer avec l’enseignant | Faciliter la présentation, sans être indispensable |

## 2. Flux de traitement

**But :** décrire les principales étapes, des données d’entrée aux résultats.

```mermaid
flowchart TD
    A[Kéroul : liste d'établissements] --> B[Sélection de 20 établissements]
    B --> C[Extraction OSM avec Overpass et Python]
    C --> D[Nettoyage et normalisation]
    D --> E[Appariement OSM / Kéroul : proposition par script]
    E --> F[Validation manuelle des correspondances]
    F --> G[Classement manuel selon les règles de comparaison]
    G --> H[Tableau comparatif]
    H --> I[Court rapport]
```

| Étape | Données d’entrée | Traitement prévu | Résultat |
|---|---|---|---|
| 1. Définir les secteurs et les catégories | Exploration préliminaire OSM, fiches Kéroul | Délimiter les trois centres-villes et retenir une ou deux catégories, puis confirmer avec l’enseignant | Secteurs et catégories retenus |
| 2. Constituer l’échantillon | Liste des établissements Kéroul des secteurs retenus | Appliquer des critères simples de sélection ; répartition proposée 7 / 7 / 6 | Liste de 20 établissements |
| 3. Extraire les données OSM | Requêtes Overpass, secteurs retenus | Script Python simple qui exécute les requêtes sans imposer l’attribut `wheelchair` | Extraction brute et date d’extraction |
| 4. Relever les fiches Kéroul | Fiches Kéroul des établissements retenus | Relevé manuel du nom, de l’adresse, de la cote et des renseignements sur l’entrée, si leur utilisation est permise | Relevé Kéroul daté |
| 5. Nettoyer et normaliser | Extraction OSM, relevé Kéroul | Uniformiser noms, adresses et valeurs (`yes`, `limited`, `no`, autres valeurs, absent) avec pandas | Données préparées |
| 6. Apparier les établissements | Données préparées | Proposer des correspondances par script (nom, adresse, localisation), puis valider manuellement | Correspondances confirmées ou incertaines |
| 7. Classer les résultats | Correspondances confirmées | Appliquer manuellement les règles de comparaison (semblables, différentes, comparaison non possible, non renseignée, non retrouvé) | Résultat et observation par établissement |
| 8. Produire le tableau comparatif | Résultats classés | Assembler le tableau dans un tableur, sources dans des colonnes séparées, et calculer quelques nombres simples sur l’échantillon | Tableau comparatif |
| 9. Rédiger le rapport | Tableau, notes sur la méthode | Rédiger la méthode, les résultats et les limites | Court rapport |

## 3. Tests et vérifications

**But :** prévoir comment vérifier que les traitements fonctionnent et que les résultats sont cohérents.

| Élément à vérifier | Vérification prévue | Résultat attendu |
|---|---|---|
| Traitement des valeurs `wheelchair` | Petit jeu de données de test dont les résultats sont connus (`yes`, `limited`, `no`, autre valeur, absent) | Chaque valeur est conservée telle quelle ; une valeur absente n’est jamais transformée en `no` |
| Doublons | Test sur un établissement représenté par un node et un way | Un établissement n’est compté qu’une fois |
| Échantillon | Comptage et contrôle des identifiants | 20 établissements distincts dans les secteurs retenus |
| Système de coordonnées | Vérifier le CRS des coordonnées extraites d’OSM | Coordonnées en WGS 84 (EPSG:4326), documentées ; aucune reprojection nécessaire car aucune distance n’est calculée |
| Emprise des secteurs | Vérifier que chaque établissement se situe dans le secteur défini | Tous les établissements sont à l’intérieur des limites retenues |
| Géométries et type d’objet | Distinguer node, way, relation, entrée et bâtiment | Un établissement n’est pas confondu avec une entrée ou un objet voisin |
| Correspondance OSM / Kéroul | Vérification manuelle du nom, de l’adresse et de la localisation | Correspondances confirmées ; cas incertains signalés et non traités comme confirmés |
| Valeurs et références notées | Relire un échantillon de lignes en les comparant aux sources | Valeurs originales, liens et dates correspondent aux sources |
| Application des règles de comparaison | Relire le classement de chaque ligne selon les cinq catégories | Règles appliquées de manière cohérente |
| Informations absentes et incertaines | Contrôler le tableau | Elles sont signalées et jamais interprétées comme une absence d’accessibilité |
| Conclusions du rapport | Comparer le rapport au tableau | Les conclusions correspondent aux observations du tableau |
| Données et secrets non versionnés | Examiner les fichiers indexés avant chaque commit | Aucun jeu de données ni secret dans le dépôt |
| Validation des résultats | Présenter les résultats des vérifications | Résultats validés par l’étudiante avant de marquer une tâche `Terminé` |
