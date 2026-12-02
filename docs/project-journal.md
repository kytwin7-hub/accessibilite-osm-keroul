# Journal du projet

L’étudiant ou l’assistant IA peut rédiger les entrées. L’assistant ne consigne que les travaux réellement réalisés ; il distingue les décisions confirmées des propositions, questions ouvertes et décisions à suivre. Ajoutez les entrées de la plus récente en haut et copiez le modèle en fin de document pour chaque nouvelle entrée.

## 2026-12-02 — Mise à jour du README et des documents du dossier docs

**Rédigé par :** Assistant IA, à partir des informations fournies par l’étudiante
**Personnes impliquées :** Chelali Kamelia (projet individuel)
**Identifiants liés :** M-01, T-002, T-003, D-001, D-002, D-003, D-004

### Travaux réalisés

* Complétion du `README.md` : présentation, problématique, objectifs, périmètre et limites, équipe, méthode, règles de comparaison, travail préliminaire, outils et exécution.
* Complétion de `docs/project-definition.md` pour le projet de comparaison entre OpenStreetMap et Kéroul.
* Rédaction d’une première version de `docs/data-assessment.md` et de `docs/solution-design.md`. Le contenu reste à valider : les conditions d’utilisation de Kéroul n’ont pas encore été consultées et les champs de Kéroul sont à confirmer.
* Mise à jour du présent journal selon le modèle.

### Décisions prises et raisons

* D-001 — Réaliser une étude comparative OSM / Kéroul sur 20 établissements, sans développement d’application : périmètre réaliste pour un projet individuel.
* D-002 — Utiliser Python (pandas) pour des scripts simples de préparation des données et un tableur pour la vérification : reproductibilité, sans programmation complexe, tout en gardant une vérification manuelle des correspondances.
* D-003 — Partir des établissements répertoriés dans Kéroul, puis les rechercher dans OSM : simplifie la sélection de l’échantillon, en acceptant que les établissements présents seulement dans OSM ne soient pas étudiés.
* D-004 — Ne versionner aucun jeu de données dans GitHub : respect des licences et des consignes du dépôt.

### Difficultés et questions ouvertes

* À suivre : choix de Québec comme troisième ville (avis de l’enseignant et disponibilité des fiches Kéroul).
* À suivre : limites des trois secteurs et catégorie(s) d’établissements à retenir.
* À suivre : critères de sélection et répartition proposée (7 à Sherbrooke, 7 à Trois-Rivières, 6 à Québec).
* À suivre : droits d’utilisation et de publication des informations de Kéroul.
* À suivre : nécessité éventuelle d’une carte fixe.
* Les commentaires de l’enseignant dans l’onglet Issues et les consignes du cours du 1er décembre restent à intégrer.

### Prochaines étapes

* Consulter l’onglet Issues et répondre aux commentaires — Chelali Kamelia.
* Intégrer les consignes du cours du 1er décembre dans les documents — Chelali Kamelia.
* Consulter les conditions d’utilisation d’OSM et de Kéroul — Chelali Kamelia.
* Définir les secteurs et les catégories, puis confirmer l’échantillon avec l’enseignant — Chelali Kamelia.

## 2026-11-28 — Exploration préliminaire des données OSM

**Rédigé par :** Chelali Kamelia
**Personnes impliquées :** Chelali Kamelia (projet individuel)
**Identifiants liés :** M-02, T-009

### Travaux réalisés

* Comptage des éléments OSM portant l’attribut `wheelchair`, avec une même requête Overpass appliquée à la ville entière :

| Ville | Nodes | Ways | Relations | Total |
|---|---:|---:|---:|---:|
| Sherbrooke | 99 | 59 | 3 | 161 |
| Trois-Rivières | 65 | 33 | 1 | 99 |
| Québec | 362 | 361 | 3 | 726 |
| Drummondville | 5 | 7 | 0 | 12 |

* Repérage d’un exemple dans OSM : Dépanneur Denault (node 2377034296, `shop=convenience`, 1688 rue Denault, `wheelchair=yes`), consulté le 18 novembre 2026.

### Décisions prises et raisons

* Aucune.

### Difficultés et questions ouvertes

* Ces nombres représentent des éléments OSM, et non des établissements distincts (doublons node/way, entrées, autres objets).
* Ils portent sur les villes entières et non sur les centres-villes ; les écarts peuvent refléter la fréquence à laquelle l’attribut est renseigné.
* À suivre : Drummondville compte très peu d’éléments, ce qui amène à proposer Québec comme troisième ville (non confirmé).

### Prochaines étapes

* Définir les limites des centres-villes et les catégories — Chelali Kamelia.
* Réaliser une extraction qui n’impose pas la présence de l’attribut `wheelchair` — Chelali Kamelia.

## 2026-11-16 — Création du modèle de dépôt de projet

**Rédigé par :** Assistant IA
**Personnes impliquées :** À préciser
**Identifiants liés :** Aucun — création du modèle

### Travaux réalisés

* Création de la structure de dépôt pour les données brutes, les données préparées, les résultats, le code, les tests, la documentation et le tableau de bord.
* Ajout de fichiers `.gitkeep` dans les répertoires qui doivent être présents dès le démarrage.
* Ajout du `.gitignore` pour exclure les données et les secrets courants du suivi Git tout en conservant les répertoires avec leurs `.gitkeep`, et consigne à l’agent de bloquer les commits de données ou de secrets.
* Création de modèles Markdown pour la définition du projet, l’analyse des données, la conception de la solution et le présent journal.
* Rédaction du README pour guider le démarrage d’un projet individuel ou en équipe, le travail avec Git et la gestion reproductible des données, puis ajout des consignes de synchronisation avant le travail et de publication par commits structurés.
* Rédaction de `AGENTS.md` pour encadrer l’accompagnement par l’IA, les vérifications géomatiques, les normes de code, les identifiants de suivi et la validation des tests par le développeur.
* Création d’un tableau de bord HTML alimenté par `dashboard-data.json`, avec milestones repliables, sous-étapes et suivi des décisions structurantes. Le modèle comprend des exemples de décisions fictives à remplacer ou supprimer.
* Vérification de la validité du JSON et du chargement du tableau de bord avec un serveur local.

### Décisions prises et raisons

* Aucune décision propre à un projet étudiant n’a été confirmée : ce dépôt est un modèle à adapter.
* Le tableau de bord utilise une page HTML simple qui charge un fichier JSON, afin que les étudiants puissent modifier les données sans dépendance logicielle supplémentaire.

### Difficultés et questions ouvertes

* Les étudiants devront adapter la structure, les sous-étapes et les outils à leur projet et à leurs données.

### Prochaines étapes

* Renseigner la définition du projet, analyser les données disponibles et concevoir une approche adaptée.
* Remplacer les exemples fictifs du tableau de bord par les décisions structurantes réellement confirmées, le cas échéant.

## Modèle d’entrée

### [AAAA-MM-JJ] — [Séance ou étape]

**Rédigé par :** [Nom(s) ou assistant IA]
**Personnes impliquées :** chelali kamelia
**Identifiants liés :** [M-01, T-001, D-001 ou « Aucun »]

#### Travaux réalisés

* [Travail ou avancement réalisé]

#### Décisions prises et raisons

* [D-001 — Décision confirmée et raison, ou « Aucune »]

#### Difficultés et questions ouvertes

* [Problème rencontré, question ouverte ou décision à suivre, ou « Aucune »]

#### Prochaines étapes

* [Action à réaliser — responsable — échéance, si utile]
