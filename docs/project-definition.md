# Définition du projet

## 1. Titre du projet

Comparaison des informations sur l'accessibilité des établissements aux personnes en fauteuil roulant entre OpenStreetMap et Kéroul dans les centres-villes de Sherbrooke, Trois-Rivières et Québec.

L'étude porte sur un échantillon de 20 établissements au total.

Auteure : Kamelia Chelali (chek1521@usherbrooke.ca)

L'assistant IA m'aide à comprendre les étapes du projet et à faciliter le cheminement. Les décisions, la vérification des correspondances et la validation des résultats sont les miennes.

## 2. Contexte et besoin

Une personne en fauteuil roulant peut avoir besoin de connaître les conditions d'accès à un établissement avant de s'y rendre. Lorsque les informations sont absentes ou imprécises, il peut être difficile de préparer sa visite.

Dans ce projet, je compare les informations disponibles dans OpenStreetMap (OSM) et Kéroul pour 20 établissements situés dans les centres-villes de Sherbrooke, Trois-Rivières et Québec.

Je recherche les informations concernant les mêmes établissements dans les deux sources. Je présente les ressemblances, les différences et les informations manquantes dans un tableau comparatif.

Les trois centres-villes sont les secteurs d'observation de l'étude. Ils permettent de recueillir des exemples dans plusieurs contextes locaux. Je ne cherche pas à classer les villes ni à mesurer leur accessibilité globale.

Ce projet est une étude comparative. Il ne comprend pas le développement d'une application Web ou mobile, ni d'une interface interactive. Python est utilisé uniquement pour des scripts simples d'extraction et de préparation des données.

Les résultats portent sur les informations publiées dans les sources consultées. Ils ne constituent pas une certification de l'accessibilité réelle des établissements.

## 3. Problématique

Quelles sont les ressemblances, les différences et les informations manquantes sur l'accessibilité en fauteuil roulant de 20 établissements des centres-villes de Sherbrooke, Trois-Rivières et Québec entre OpenStreetMap et Kéroul ?

## 4. Objectifs

### Objectif général

Comparer les informations sur l'accessibilité en fauteuil roulant disponibles dans OpenStreetMap et Kéroul pour 20 établissements répartis entre les trois centres-villes.

### Objectifs spécifiques

1. Sélectionner 20 établissements selon des critères clairement décrits.
2. Extraire les informations d'accessibilité disponibles dans OpenStreetMap à l'aide de requêtes Overpass documentées.
3. Consulter les fiches Kéroul et relever les informations d'accessibilité disponibles.
4. Préparer les données à l'aide de scripts Python simples, tout en vérifiant manuellement les correspondances entre établissements.
5. Organiser les informations des deux sources dans un tableau comparatif, dans des colonnes séparées.
6. Présenter les principales ressemblances, différences et informations manquantes dans un court rapport.

## 5. Périmètre

### Territoire

Je travaille dans les centres-villes de Sherbrooke, Trois-Rivières et Québec.

J'ai précisé les limites des trois secteurs après une première exploration des données, puis je les ai conservées pendant la collecte. Chaque secteur est délimité par une boîte englobante (bbox) confirmée le 2026-12-06 (décision D-003) et documentée dans la conception de la solution.

Comme la ville de Québec est plus grande que les deux autres, j'ai limité son secteur au Vieux-Québec et à Saint-Roch afin d'éviter un secteur disproportionné. Il reste toutefois plus dense en établissements (741 établissements nommés contre 358 à Sherbrooke et 237 à Trois-Rivières), ce qui est signalé comme limite.

Je ne cherche pas à couvrir l'ensemble des trois villes.

### Période

J'utilise les informations disponibles au moment de la collecte.

Je conserve les dates d'extraction ou de consultation. Je note également les dates d'évaluation ou de mise à jour lorsqu'elles sont disponibles. Les extractions OSM et la consultation des fiches Kéroul datent du 2026-12-06 ; les sources et les dates de collecte sont documentées dans l'analyse des données.

Dans OSM, je peux relever la date de dernière modification de l'objet et son numéro de version. Cette date n'est pas considérée comme la date de vérification de son accessibilité.

Je ne réalise pas d'analyse historique ni de suivi dans le temps.

### Sélection des 20 établissements

Pour simplifier la sélection, je pars des établissements répertoriés dans Kéroul, puis je les recherche dans OpenStreetMap (décision D-001, confirmée le 2026-12-06).

Je procède de la manière suivante :

1. Définir les limites des trois secteurs.
2. Dresser la liste des établissements correspondants dans Kéroul, dans les catégories présentes dans les secteurs, sans forcer une catégorie absente d'un secteur.
3. Proposer des critères simples de sélection à partir de l'exploration initiale, puis les confirmer avant de choisir les 20 établissements.
4. Rechercher chacun des établissements sélectionnés dans OSM.

La répartition initialement proposée (7 établissements à Sherbrooke, 7 à Trois-Rivières et 6 à Québec) a été confirmée le 2026-12-06, puis révisée le même jour à 6, 6 et 8 (décision D-004 révisée). Mon premier échantillon comptait 17 établissements sans attribut `wheelchair` dans OSM : la comparaison ne montrait presque que des informations manquantes. Je l'ai donc rééquilibré en échantillon stratifié : 10 établissements dont l'élément OSM porte l'attribut `wheelchair` et 10 présents dans OSM sans cet attribut, les 20 étant présents dans les deux sources. La révision de la répartition était nécessaire parce que les établissements étiquetés ayant aussi une fiche Kéroul sont rares à Sherbrooke (1) et à Trois-Rivières (2), et plus nombreux à Québec (8), après vérification de 25 fiches plausibles.

Je décris les critères utilisés dans le rapport. L'échantillon n'est pas considéré comme représentatif de tous les établissements des trois villes : les établissements avec attribut `wheelchair` y sont volontairement surreprésentés (10 sur 20, contre environ 7 % dans les centres-villes), et les résultats sont présentés par strate et pour l'ensemble.

Comme la sélection commence dans Kéroul, elle ne permet pas d'étudier les établissements présents uniquement dans OSM.

### Éléments inclus

- Un échantillon de 20 établissements ouverts au public, au total pour les trois villes.
- Les catégories d'établissements présentes dans les secteurs.
- La recherche des établissements dans les deux sources.
- Le relevé des informations disponibles et des informations manquantes.
- Des scripts Python simples pour extraire et préparer les données.
- Un tableau comparatif.
- Un court rapport présentant la méthode, les résultats et les limites.

### Éléments exclus

- Le développement d'une application Web ou mobile.
- La création d'une interface interactive, de filtres ou d'un moteur de recherche.
- Une étude exhaustive des établissements des trois villes.
- Un classement des villes selon leur accessibilité.
- Une certification de l'accessibilité des établissements.
- Une vérification systématique sur le terrain.
- Le calcul d'itinéraires accessibles.
- L'analyse détaillée des trottoirs, des pentes et des parcours.
- La modification des données d'OpenStreetMap.
- La collecte de données personnelles.

## 6. Résultats attendus

### Tableau comparatif

Je prépare un tableau comprenant les informations suivantes, lorsqu'elles sont disponibles et que leur utilisation est permise :

- Le nom de l'établissement.
- La ville, l'adresse et la catégorie.
- La référence de l'objet OSM.
- La valeur de l'attribut `wheelchair` et les renseignements utiles dans OSM.
- La référence de la fiche Kéroul.
- La cote et les renseignements utiles sur l'accessibilité dans Kéroul.
- Les dates de collecte et les autres dates disponibles.
- Le résultat de la comparaison.
- Une courte observation justifiant ce résultat.

Je conserve les informations des deux sources dans des colonnes séparées. Le tableau est produit par `src/comparative_table.py` ; il n'est pas versionné dans le dépôt (le contenu de `data/` est exclu), mais il est régénérable et ses résultats sont présentés dans le rapport.

### Identification des établissements

Avant de comparer les informations, je vérifie qu'elles concernent le même établissement à partir du nom, de l'adresse et de la localisation. Les scripts Python proposent des correspondances, mais je les vérifie manuellement.

Si une correspondance reste incertaine, je le signale et je ne la traite pas comme une correspondance confirmée.

Je veille à ne pas confondre un établissement avec une entrée, un bâtiment ou un autre objet voisin.

### Règles de comparaison

J'utilise les règles suivantes pour classer les résultats :

| Résultat | Règle |
| --- | --- |
| Informations semblables | Les renseignements concernent la même caractéristique et décrivent une situation compatible. |
| Informations différentes | Les renseignements concernent la même caractéristique, mais décrivent des situations contradictoires. |
| Comparaison non possible | Les renseignements n'ont pas une signification suffisamment proche ou ne sont pas assez précis pour conclure. |
| Information non renseignée | L'établissement est retrouvé dans la source, mais l'information recherchée est absente. |
| Établissement non retrouvé | Je n'ai pas pu identifier avec certitude l'établissement dans la source consultée. |

Je ne considère pas automatiquement une valeur OSM comme équivalente à une cote Kéroul.

Je compare uniquement les renseignements qui portent sur la même caractéristique. Par exemple, je ne compare pas directement une information concernant seulement l'entrée avec une appréciation globale de l'établissement.

Si la comparaison ne peut pas être justifiée, je retiens « Comparaison non possible ».

L'absence d'information n'est jamais interprétée comme une absence d'accessibilité.

En cas de différence, je présente les informations des deux sources sans décider automatiquement que l'une est correcte et l'autre erronée.

### Étapes de réalisation

1. Consulter les conditions d'utilisation des sources.
2. Définir les secteurs et les catégories.
3. Préciser les critères de sélection et constituer l'échantillon de 20 établissements.
4. Rechercher et relever les informations dans OSM et Kéroul.
5. Préparer les données avec des scripts Python simples et vérifier manuellement les correspondances.
6. Remplir le tableau comparatif selon les règles définies.
7. Vérifier le tableau et les références.
8. Rédiger une synthèse des résultats et des limites.

Avancement au 2026-12-07 : **étape 4 terminée — le tableau comparatif est constitué et vérifié** (échantillon confirmé, appariements vérifiés manuellement, résultats : 4 informations semblables, 1 différente, 5 comparaisons non possibles à examiner, 10 informations non renseignées). Prochaine étape : rédiger le rapport (méthode, résultats, limites).

### Outils envisagés

J'utilise Python pour des scripts simples : exécuter les requêtes Overpass, nettoyer les données et proposer des correspondances entre établissements. Je vérifie manuellement ces correspondances. Les scripts n'utilisent que la bibliothèque standard de Python (aucune bibliothèque externe) : le projet ne demande ni traitement géométrique ni reprojection, car les requêtes par boîte englobante sont exécutées côté serveur par Overpass.

J'utilise un tableur, comme Excel ou LibreOffice Calc, pour organiser les informations et préparer les tableaux.

J'utilise GitHub pour conserver la documentation du projet et les fichiers dont la publication est autorisée.

Le projet ne nécessite ni développement d'application ni programmation complexe : les scripts restent courts et simples.

### Livrables

À la fin du projet, je fournis :

- Les résultats de la comparaison des 20 établissements, présentés dans le rapport ; le tableau est régénérable avec `src/comparative_table.py` (il n'est pas versionné dans le dépôt).
- Les sources et les dates de collecte, documentées dans l'analyse des données.
- Les requêtes OSM utilisées.
- Les scripts Python utilisés, dans les limites des droits de redistribution.
- Un court rapport présentant la sélection de l'échantillon, la méthode, les résultats et les limites.
- Un fichier README présentant le contenu du dépôt GitHub.

Je peux présenter quelques nombres simples, comme le nombre de cas comparables ou d'informations manquantes. Chaque nombre concerne uniquement l'échantillon et est accompagné du nombre total de cas considéré.

### Vérification du travail

Je vérifie :

- Que l'échantillon contient 20 établissements distincts dans les secteurs retenus.
- Que les informations relevées correspondent aux bons établissements.
- Que les valeurs originales et les références ont été correctement notées.
- Que les scripts ne transforment pas une information manquante en valeur négative et ne comptent pas deux fois le même établissement.
- Que les règles de comparaison sont appliquées de manière cohérente.
- Que les informations absentes et les cas incertains sont signalés.
- Que les conclusions correspondent aux observations du tableau.

Cette vérification concerne la qualité du relevé et de la comparaison. Elle ne constitue pas une vérification sur le terrain de l'accessibilité réelle. Des tests automatisés (18 tests) vérifient la normalisation des noms, les seuils d'appariement et les règles de comparaison.

## 7. Contraintes et questions ouvertes

### Conditions d'utilisation et publication

Je respecte les conditions d'utilisation des sources et je publie uniquement les informations dont la redistribution est autorisée.

Je distingue les informations utilisées pour l'analyse de celles qui peuvent être publiées sur GitHub. Les données OpenStreetMap sont sous licence ODbL. Pour Kéroul, aucune licence ouverte n'a été trouvée : les informations des fiches consultées sont utilisées en citation académique limitée (nom, cote, année d'évaluation, dates), sans redistribution de la base, et aucune donnée n'est committée dans le dépôt.

### Autres contraintes

- Mon temps est limité, je suis débutante en programmation et je souhaite conserver une méthode simple.
- Les informations peuvent être absentes, imprécises ou anciennes (une fiche Kéroul de l'échantillon date de 2009 et une n'indique aucune année d'évaluation).
- Les classifications des deux sources peuvent être difficiles à comparer.
- Certains établissements peuvent ne pas être retrouvés avec certitude dans OSM.
- Le choix de partir de Kéroul influence les résultats.
- Les résultats ne peuvent pas être généralisés à tous les établissements des trois villes.
- Je ne peux pas garantir les conditions réelles d'accès au moment d'une visite.

### Travail préliminaire déjà réalisé

Lors d'une première exploration, j'ai compté dans OSM les éléments portant l'attribut `wheelchair` dans quatre villes, à l'aide de la même requête Overpass appliquée à la ville entière. Ces comptages ont été revérifiés le 2026-12-06 avec la même requête (valeurs initiales → valeurs revérifiées) :

| Ville | Nodes | Ways | Relations | Total |
| --- | --- | --- | --- | --- |
| Sherbrooke | 99 → 100 | 59 → 59 | 3 → 3 | 161 → 162 |
| Trois-Rivières | 65 → 73 | 33 → 45 | 1 → 3 | 99 → 121 |
| Québec | 362 → 363 | 361 → 364 | 3 → 3 | 726 → 730 |
| Drummondville | 5 → 5 | 7 → 9 | 0 → 0 | 12 → 14 |

Ces nombres représentent des éléments OSM, et non des établissements distincts. Ils peuvent inclure des doublons, par exemple un même établissement représenté par un node et un way, des entrées ou d'autres objets. Les écarts entre les deux comptages, notamment à Trois-Rivières, s'expliquent par les ajouts continus des contributeurs OSM ; la requête est restée identique.

Ils portent sur l'ensemble de chaque ville et non sur les centres-villes. Ils ne permettent pas de comparer l'accessibilité des villes : les écarts peuvent refléter la fréquence à laquelle l'attribut est renseigné dans OSM.

Drummondville ne comptait que 12 éléments portant cet attribut dans la première extraction (14 à la revérification). Ce résultat préliminaire m'a amenée à retenir Québec comme troisième ville (décision D-002, confirmée le 2026-12-06). Il ne suffit toutefois pas à déterminer le nombre d'établissements réellement comparables entre les deux sources.

Cette exploration ne constitue pas l'échantillon de la présente étude.

Je conserve la requête et la date d'extraction, et je prépare une collecte adaptée aux secteurs et aux catégories retenus. Lors de la recherche des établissements dans OSM, je n'impose pas la présence de l'attribut `wheelchair`.

### Points confirmés et questions restantes

Confirmés le 2026-12-06 :

- Le choix de Québec comme troisième ville (D-002).
- Les limites des trois secteurs (D-003).
- Le départ de Kéroul pour constituer l'échantillon (D-001).
- Les critères de sélection et la répartition des 20 établissements, révisée à 6/6/8 avec échantillon stratifié 10/10 (D-004 révisée).
- La réalisation du projet sous la forme d'un tableau comparatif et d'un court rapport, sans développement d'application, avec des scripts Python simples pour préparer les données.

Questions restantes :

- L'échéance et le format exact de la remise, à confirmer sur Moodle.
- La nécessité éventuelle d'une carte fixe pour répondre aux attentes géographiques du cours.

Ma priorité est de réaliser une étude comparative simple, claire et limitée à 20 établissements, en respectant les conditions d'utilisation des sources et sans développer d'application.
