# Journal du projet

Journal de bord du projet : travaux réalisés, décisions prises et prochaines étapes. Les entrées sont ajoutées de la plus récente en haut. Je rédige les entrées ; l'assistant IA m'aide à comprendre les étapes et à faciliter le cheminement, et je valide le contenu avant de le consigner.

## 2026-12-13 — Rapport finalisé et codes réécrits

**Personnes impliquées :** Kamelia Chelali

### Travaux réalisés

- Rapport finalisé et relu section par section : problématique, méthode, catégories de comparaison, résultats (avec un tableau des 10 établissements de la strate avec attribut), limites et conclusion. Les résultats reposent sur l'extraction OSM du 2026-12-06 et les fiches Kéroul consultées le même jour.
- Codes réécrits dans mes mots, sans changement de logique : les règles de comparaison et les trois corrections manuelles d'appariement sont inchangées, et les 18 tests unitaires passent.
- Ajout d'un programme d'actualisation (`main.py`, `src/refresh_osm_sample.py`) qui permet de récupérer plus tard les valeurs OSM à jour des 20 établissements, sans modifier les évaluations Kéroul.
- Vérification de l'historique de l'élément OSM de l'hôtel Le Concorde (way 398063767, version 7) : l'attribut `wheelchair=yes` a été ajouté le 2024-11-03, avant l'évaluation Kéroul de 2026.

### Décisions prises et raisons

- Sur les 11 établissements étiquetés dans OSM et évalués par Kéroul, j'en ai retenu 10 (1 à Sherbrooke, 2 à Trois-Rivières, 7 à Québec) afin de garder la répartition 6/6/8 entre les villes.

### Prochaines étapes

- Remise du mini-projet sur Moodle avant le lundi 14 décembre 2026, minuit : rapport, tableau comparatif et codes.

---

## 2026-12-07 — Étape 4 terminée : tableau comparatif finalisé et vérifié

**Personnes impliquées :** Kamelia Chelali

**Identifiants liés :** M-02, M-03, T-020, T-021, T-022

### Travaux réalisés

- J'ai vérifié manuellement les 20 appariements (liens OSM et Kéroul du tableau) et confirmé qu'ils sont tous corrects.
- Tableau comparatif final produit (`data/outputs/tableau-comparatif.csv`, régénérable par `src/comparative_table.py`) : 4 « Informations semblables », 1 « Informations différentes » (Le Concorde), 5 « Comparaison non possible (à examiner) », 10 « Information non renseignée ». Dans la strate avec attribut OSM (10 établissements) : 4 semblables, 1 différentes, 5 à examiner. Cotes Kéroul de l'échantillon : 4 Accessible, 12 Partiellement accessible, 4 Non accessible ; années d'évaluation de 2009 à 2026 (une fiche sans année indiquée).
- J'ai lu les sections mesurées des fiches Kéroul des 5 cas « à examiner » et du cas « différentes » pour comprendre les écarts. Les cas « à examiner » s'expliquent surtout par une différence de granularité : l'attribut `wheelchair` d'OSM décrit l'accès de base, souvent l'entrée, tandis que la cote Kéroul évalue l'ensemble de la visite (entrée, circulation, toilettes, places). Au Palais Montcalm, l'entrée principale a 4 marches et des portes de 75 cm, mais une entrée arrière avec rampe et ascenseur donne accès à tous les étages. Au Théâtre Capitole, l'entrée est bonne, mais un seul étage sur deux est accessible. Au Funiculaire, les portes sont étroites (72 à 78 cm) et les quadriporteurs sont interdits : le `yes` d'OSM semble trop optimiste. Pour Le Concorde, l'entrée est large (104 cm) et tous les étages sont accessibles, mais l'hôtel compte 0 chambre accessible sur 406, ce qui explique la cote « Non accessible ».
- Correction de deux années d'évaluation après lecture des fiches complètes : Théâtre Capitole et Funiculaire du Vieux-Québec sont évalués en 2025 (et non 2024 comme l'indiquaient les résultats de recherche initiaux).
- Dates de consultation consignées : extractions OSM du 2026-12-06 et les 20 fiches Kéroul consultées le 2026-12-06 (la liste des 20 établissements est dans l'entrée « Échantillon final » ci-dessous ; les sources et dates de collecte sont documentées dans l'analyse des données).
- Les trois corrections manuelles d'appariement (Brûlerie FARO, Vieille prison, Funiculaire) sont consignées dans le code (`MANUAL_CORRECTIONS` dans `src/matching.py`, avec la raison de chacune) afin que la reprise du traitement reproduise les appariements que j'ai vérifiés. Reprise vérifiée : le tableau régénéré est identique au tableau final, et les 18 tests automatisés passent.
- Après une discussion avec le professeur, il m'a demandé d'expliquer dans le rapport ce que signifient les catégories de comparaison. J'ai ajouté au rapport une sous-section qui définit chaque catégorie : « semblables » (même caractéristique, situations compatibles), « différentes » (même caractéristique, situations contradictoires), « à examiner » (niveaux de détail différents), « non renseignée » (attribut absent dans OSM) et « non retrouvé » (aucun élément OSM identifié avec certitude).

### Décisions prises et raisons

- Aucune nouvelle décision méthodologique ; la vérification manuelle valide les appariements proposés, y compris les trois corrections manuelles documentées.
- Décision de documentation, à la demande du professeur : définir explicitement chaque catégorie de comparaison dans le rapport (voir ci-dessus).

### Difficultés et questions ouvertes

- La fiche de la Maison de la culture de Trois-Rivières n'indique pas d'année d'évaluation ; le rapport le signale dans les limites.
- L'échéance et le format exact de la remise restent à confirmer sur Moodle.

### Prochaines étapes

- Finaliser le rapport (relecture et ajustements).
- Rencontre avec le professeur le 8 décembre pour discuter de l'avancement et des questions techniques.
- Dépôt GitHub à jour, puis remise selon l'échéance et le format confirmés.

---

## 2026-12-06 — Échantillon final : 6/6/8 et 10 avec attribut OSM, 10 sans

**Personnes impliquées :** Kamelia Chelali

**Identifiants liés :** M-02, M-03, T-018 à T-021, D-004

### Travaux réalisés

- J'ai exigé que les 20 établissements proposés soient tous présents dans les deux sources (élément OSM et fiche Kéroul), puis choisi la révision de la répartition par ville pour atteindre le 10/10 exact.
- Échantillon final constitué (6/6/8) : Sherbrooke — La Buvette du Centro (avec attribut), Musée des beaux-arts, Théâtre Granada, Musée de la nature et des sciences, Bibliothèque Éva-Senécal, Brûlerie FARO ; Trois-Rivières — Maison de la culture et Le Temps d'une Pinte (avec attribut), Musée POP, Vieille prison, Musée des Ursulines, Hôtel Gouverneur ; Québec — Musée de la civilisation, Hôtel Château Laurier, Palais Montcalm, Théâtre Capitole, Funiculaire du Vieux-Québec, Le Concorde et 3 Brasseurs (avec attribut), Fairmont Le Château Frontenac.
- Appariement régénéré : les 20 établissements ont un élément OSM (10 avec attribut `wheelchair`, 10 sans) ; corrections manuelles réappliquées (FARO, Vieille prison, Funiculaire). Règle de comparaison ajoutée pour `limited` contre « Accessible » ou « Non accessible » (à examiner), avec test.

### Décisions prises et raisons

- **D-004 révisée, confirmée le 2026-12-06** : répartition 6/6/8 au lieu de 7/7/6, pour atteindre l'échantillon stratifié 10/10 avec les 20 établissements présents dans les deux sources, les établissements étiquetés avec fiche Kéroul étant trop rares à Sherbrooke et Trois-Rivières pour y parvenir dans la répartition initiale.

### Difficultés et questions ouvertes

- Les cinq cas « à examiner » (dont 3 Brasseurs : OSM `limited` contre Kéroul « Accessible ») devront être examinés fiche par fiche dans le rapport.

### Prochaines étapes

- Vérifier manuellement les 20 appariements (liens OSM et Kéroul du tableau).
- Finaliser le tableau comparatif après vérification, puis rédiger le rapport.

---

## 2026-12-06 — Rééquilibrage de l'échantillon : 10 avec attribut OSM, 10 sans

**Personnes impliquées :** Kamelia Chelali

**Identifiants liés :** M-02, T-018, T-019

### Travaux réalisés

- Mon premier échantillon de 20 établissements comptait 17 établissements sans attribut `wheelchair` dans OSM : la comparaison était pauvre, car elle ne montrait presque que des informations manquantes. J'ai donc décidé de rééquilibrer l'échantillon en échantillon stratifié : 10 établissements dont l'élément OSM porte l'attribut `wheelchair`, 10 présents dans OSM sans cet attribut. Le critère est consigné dans la conception de la solution, avec sa limite : les établissements étiquetés sont volontairement surreprésentés, et les résultats seront présentés par strate et dans l'ensemble.
- Établissements étiquetés des trois secteurs listés (Sherbrooke 9, Trois-Rivières 12, Québec 73). J'ai vérifié les fiches Kéroul des établissements étiquetés plausibles des trois secteurs (25 vérifications) : les établissements à la fois étiquetés dans OSM et évalués par Kéroul sont rares — 1 à Sherbrooke (La Buvette du Centro), 2 à Trois-Rivières (Maison de la culture, Le Temps d'une Pinte) et 8 à Québec (dont Musée de la civilisation, Hôtel Château Laurier, Palais Montcalm, Théâtre Capitole, Funiculaire, Le Concorde, 3 Brasseurs). Cette rareté, surtout à Sherbrooke, fait partie des résultats du projet.
- Appariement régénéré pour les 20 établissements ; corrections manuelles documentées après vérification dans les données brutes : Brûlerie FARO retrouvée à son adresse exacte (180, rue Wellington Nord, node 560635268) ; Vieille prison appariée à son élément OSM propre (way 100252158), distinct du Musée POP ; Funiculaire apparié à l'élément de la rue du Petit-Champlain. Règles de comparaison complétées pour les cas `no`/`Non accessible` (semblables) et `yes`/`Non accessible` (différentes), avec tests ajoutés.

### Décisions prises et raisons

- **Stratification 10/10 confirmée le 2026-12-06** : elle permet d'observer les ressemblances et les différences là où OSM renseigne l'accessibilité, tout en conservant la mesure des informations manquantes.

### Difficultés et questions ouvertes

- La fiche de la Maison de la culture de Trois-Rivières n'indique pas d'année d'évaluation (ancien format) : à documenter dans le tableau et le rapport.

### Prochaines étapes

- Confirmer l'échantillon rééquilibré final (6/6/8), puis vérifier manuellement les 20 appariements.
- Finaliser le tableau comparatif après vérification, puis rédiger le rapport.

---

## 2026-12-06 — Confirmation des décisions D-001 à D-004

**Personnes impliquées :** Kamelia Chelali

**Identifiants liés :** M-01, T-005, D-001 à D-004

### Travaux réalisés

- J'ai confirmé les quatre décisions structurantes du projet. Le tableau de bord les présente maintenant au statut « Confirmée ».
- Mise à jour des documents : secteurs et répartition présentés comme confirmés dans la définition du projet, la conception de la solution et le README.
- Précision dans la conception : une cote Kéroul « Non accessible » est aussi une information comparable ; le cas Musée POP / Vieille prison (même adresse, deux cotes) est documenté comme cas de différence de granularité entre les sources.

### Décisions prises et raisons

- **D-001 — Partir des fiches Kéroul pour constituer l'échantillon, puis apparier avec OSM.** Confirmée : chaque fiche donne une cote d'évaluation datée ; le biais de départ est documenté comme limite.
- **D-002 — Retenir Québec comme troisième ville.** Confirmée : Drummondville compte trop peu d'éléments OSM (14) pour un échantillon.
- **D-003 — Délimiter les centres-villes par des boîtes englobantes.** Confirmée : limites documentées dans la conception de la solution.
- **D-004 — Répartir l'échantillon Sherbrooke 7, Trois-Rivières 7, Québec 6.** Confirmée (révisée ensuite en 6/6/8, voir l'entrée sur l'échantillon final).

### Difficultés et questions ouvertes

- La date exacte de remise et le format attendu restent à vérifier dans Moodle.

### Prochaines étapes

- Rééquilibrer l'échantillon et vérifier manuellement les appariements.

---

## 2026-12-06 — Premiers résultats : extractions OSM et appariements proposés

**Personnes impliquées :** Kamelia Chelali

**Identifiants liés :** M-01, M-02, M-03, T-008 à T-026, D-001 à D-004

### Travaux réalisés

- Alignement du dépôt sur le modèle de projet du cours (voirinprof/my_first_gmq_project) : noms des documents (`project-definition.md`, `data-assessment.md`, `solution-design.md`, `project-journal.md`), `AGENTS.md`, `.gitignore`, tableau de bord et schéma de `dashboard-data.json`, sections du README.
- README complété : titre, objectifs, méthodologie, données à jour, section « Installation / Exécution du code », vérification des bibliothèques (bibliothèque standard de Python seulement, aucune dépendance externe ; voir `requirements.txt`).
- Code organisé en scripts Python dans `src/` (`overpass_counts.py`, `overpass_downtown.py`, `wheelchair_query.py`, `matching.py`, `comparative_table.py`), conventions du modèle (identifiants et docstrings en anglais), et tests unitaires dans `tests/test_matching.py`.
- Comptages OSM par ville entière revérifiés le 2026-12-06 avec la même requête que le comptage initial : Sherbrooke 162, Trois-Rivières 121, Québec 730, Drummondville 14 éléments avec l'attribut `wheelchair` (écarts documentés dans l'analyse des données).
- Extraction des établissements nommés des trois centres-villes : Sherbrooke 358 (9 avec `wheelchair`), Trois-Rivières 237 (12), Québec 741 (73). Une requête directe de tous les éléments nommés portant l'attribut donne 115 éléments (Sherbrooke 9, Trois-Rivières 12, Québec 94), car elle inclut aussi des éléments non commerciaux (bâtiments, entrées).
- Premiers appariements proposés et premier brouillon du tableau comparatif : 1 « Informations semblables », 17 « Information non renseignée », 2 « Établissement non retrouvé (à vérifier) ». Ce premier résultat montre que l'attribut `wheelchair` est peu renseigné dans les centres-villes : la comparaison portera surtout sur les informations manquantes, ce qui fait partie de la problématique.
- Correction manuelle de trois propositions du script, après vérification dans les données brutes : Brûlerie FARO appariée à l'élément OSM exact (node 560635268, même adresse) que le script avait manqué à cause d'une variante de nom ; Bureau d'information touristique et Bibliothèque Gabrielle-Roy classés « non retrouvé (proposé) », car aucun élément OSM nommé ne leur correspond dans l'extraction de leur secteur (les propositions automatiques initiales pointaient vers d'autres établissements et ont été écartées).
- Précision sur la Vieille prison de Trois-Rivières : sa fiche Kéroul la présente comme faisant partie du complexe muséal du Musée POP, avec sa propre cote « Non accessible » ; les deux fiches restent dans l'échantillon comme cas de différence de granularité entre les sources.

### Décisions prises et raisons

- Aucune décision structurante confirmée à cette étape ; D-001 à D-004 restent « En attente » (voir le tableau de bord).

### Difficultés et questions ouvertes

- Les serveurs Overpass publics ont répondu HTTP 502 lors des premières exécutions ; les scripts essaient maintenant trois serveurs avec réessais.
- Deux fiches Kéroul datent de 2009 (une seule reste dans l'échantillon final) : limite d'actualité à documenter dans le rapport.
- Date exacte de remise et format attendu : à vérifier dans Moodle.

### Prochaines étapes

- Confirmer les secteurs et la répartition de l'échantillon (D-001 à D-004).
- Rééquilibrer l'échantillon pour observer aussi les cas où OSM renseigne l'accessibilité, puis vérifier manuellement les appariements.

---

## 2026-12-06 — Exploration du répertoire Kéroul

**Personnes impliquées :** Kamelia Chelali

**Identifiants liés :** M-01, T-008, T-009

### Travaux réalisés

- Répertoire Kéroul localisé : https://www.keroul.qc.ca/fr/voyage/etablissement (4 103 établissements). Recherche par texte + filtre région : Sherbrooke 54, Trois-Rivières 46, Québec 232 fiches.
- Cotes relevées : Accessible / Partiellement accessible / Non accessible ; chaque fiche donne l'année d'évaluation et des sections mesurées (entrée, stationnement, toilettes...).
- Premiers candidats de centre-ville relevés avec cote, adresse et URL de fiche (`data/processed/candidats_keroul.csv`, consultation du 2026-12-06).
- Conditions d'utilisation Kéroul consultées : aucune licence ouverte trouvée pour les données du répertoire. Les informations des fiches consultées (nom, cote, année d'évaluation, dates) sont utilisées en citation académique limitée dans les fichiers de travail et le tableau comparatif ; aucune donnée Kéroul brute n'est committée dans le dépôt (le contenu de `data/` est exclu par le `.gitignore`) et la base Kéroul n'est pas redistribuée.

### Décisions prises et raisons

- Aucune décision structurante confirmée ; le point sur les conditions d'utilisation est consigné dans l'analyse des données.

### Difficultés et questions ouvertes

- Il reste à compléter l'échantillon vers 20 établissements à partir des listes complètes des villes, et à relever l'année d'évaluation de chaque fiche retenue.

### Prochaines étapes

- Extraire les établissements OSM des trois centres-villes et apparier les candidats Kéroul.

---

## 2026-12-06 — Démarrage et cadrage

**Personnes impliquées :** Kamelia Chelali

**Identifiants liés :** M-01, T-001 à T-007, D-001 à D-004

### Travaux réalisés

- Sujet choisi : accessibilité en fauteuil roulant, comparaison entre OpenStreetMap et Kéroul (20 établissements, centres-villes de Sherbrooke, Trois-Rivières et Québec).
- Définition du projet, analyse des données et conception de la solution rédigées à partir du cadrage du cours 11.
- Comptages préliminaires OSM par ville entière repris dans l'analyse des données (Sherbrooke 161, Trois-Rivières 99, Québec 726, Drummondville 12) ; revérification lancée avec `src/overpass_counts.py`.
- Création de la structure du dépôt (data/raw, data/processed, data/outputs, docs, src, tests, dashboard) et du tableau de bord de suivi.

### Décisions prises et raisons

- Aucune décision structurante confirmée ; quatre points structurants sont consignés « En attente » : D-001 (partir de Kéroul), D-002 (Québec comme troisième ville), D-003 (secteurs par bbox provisoires), D-004 (répartition 7/7/6).

### Difficultés et questions ouvertes

- Les limites exactes des secteurs, la répartition de l'échantillon, la date de remise et le format attendu restent à confirmer.

### Prochaines étapes

- Confirmer les secteurs et la répartition de l'échantillon.
- Explorer le répertoire Kéroul et extraire les établissements OSM des centres-villes.

---

## Modèle d’entrée

## [AAAA-MM-JJ] — [Séance ou étape]

**Personnes impliquées :** [Noms, si projet en équipe]

**Identifiants liés :** [M-01, T-001, D-001 ou « Aucun »]

### Travaux réalisés

- [Travail ou avancement réalisé]

### Décisions prises et raisons

- [D-001 — Décision confirmée et raison, ou « Aucune »]

### Difficultés et questions ouvertes

- [Problème rencontré, question ouverte ou décision à suivre, ou « Aucune »]

### Prochaines étapes

- [Action à réaliser — responsable — échéance, si utile]
