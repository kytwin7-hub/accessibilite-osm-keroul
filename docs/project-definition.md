# Définition du projet

## 1. Titre du projet

Comparaison des informations sur l’accessibilité des établissements aux personnes en fauteuil roulant entre OpenStreetMap et Kéroul dans les centres-villes de Sherbrooke, Trois-Rivières et Québec.

L’étude portera sur un échantillon de 20 établissements au total.

**Auteure :** Chelali Kamelia (chek1521@usherbrooke.ca)

## 2. Contexte et besoin

Une personne en fauteuil roulant peut avoir besoin de connaître les conditions d’accès à un établissement avant de s’y rendre. Lorsque les informations sont absentes ou imprécises, il peut être difficile de préparer sa visite.

Dans ce projet, je comparerai les informations disponibles dans OpenStreetMap (OSM) et Kéroul pour 20 établissements situés dans les centres-villes de Sherbrooke, Trois-Rivières et Québec.

Je rechercherai les informations concernant les mêmes établissements dans les deux sources. Je présenterai les ressemblances, les différences et les informations manquantes dans un tableau comparatif.

Les trois centres-villes seront les secteurs d’observation de l’étude. Ils permettront de recueillir des exemples dans plusieurs contextes locaux. Je ne chercherai pas à classer les villes ni à mesurer leur accessibilité globale.

Ce projet sera une étude comparative. Il ne comprendra pas le développement d’une application Web ou mobile, ni d’une interface interactive. Python sera utilisé uniquement pour des scripts simples de préparation des données.

Les résultats porteront sur les informations publiées dans les sources consultées. Ils ne constitueront pas une certification de l’accessibilité réelle des établissements.

## 3. Problématique

Quelles sont les ressemblances, les différences et les informations manquantes sur l’accessibilité en fauteuil roulant de 20 établissements des centres-villes de Sherbrooke, Trois-Rivières et Québec entre OpenStreetMap et Kéroul ?

## 4. Objectifs

### Objectif général

Comparer les informations sur l’accessibilité en fauteuil roulant disponibles dans OpenStreetMap et Kéroul pour 20 établissements répartis entre les trois centres-villes.

### Objectifs spécifiques

* Sélectionner 20 établissements selon des critères clairement décrits.
* Extraire les informations d’accessibilité disponibles dans OpenStreetMap à l’aide de requêtes Overpass documentées.
* Consulter les fiches Kéroul et relever les informations d’accessibilité disponibles.
* Préparer les données à l’aide de scripts Python simples, tout en vérifiant manuellement les correspondances entre établissements.
* Organiser les informations des deux sources dans un tableau comparatif, dans des colonnes séparées.
* Présenter les principales ressemblances, différences et informations manquantes dans un court rapport.

## 5. Périmètre

### Territoire

Je travaillerai dans les centres-villes de Sherbrooke, Trois-Rivières et Québec.

Je préciserai les limites des trois secteurs après une première exploration des données. Je conserverai ensuite les mêmes limites pendant la collecte.

Comme la ville de Québec est plus grande que les deux autres, je définirai son secteur avec attention afin qu’il reste de taille comparable.

Je ne chercherai pas à couvrir l’ensemble des trois villes.

### Période

J’utiliserai les informations disponibles au moment de la collecte.

Je conserverai les dates d’extraction ou de consultation. Je noterai également les dates d’évaluation ou de mise à jour lorsqu’elles seront disponibles.

Dans OSM, je pourrai relever la date de dernière modification de l’objet et son numéro de version. Cette date ne sera pas considérée comme la date de vérification de son accessibilité.

Je ne réaliserai pas d’analyse historique ni de suivi dans le temps.

### Sélection des 20 établissements

Pour simplifier la sélection, je partirai des établissements répertoriés dans Kéroul, puis je les rechercherai dans OpenStreetMap.

Je procéderai de la manière suivante :

1. Définir les limites des trois secteurs.
2. Retenir une catégorie d’établissements présente dans les trois secteurs, ou deux catégories si nécessaire.
3. Dresser la liste des établissements correspondants dans Kéroul.
4. Proposer des critères simples de sélection à partir de l’exploration initiale, puis les confirmer avec l’enseignant avant de choisir les 20 établissements.
5. Rechercher chacun des établissements sélectionnés dans OSM.

Je proposerai une répartition de 7 établissements à Sherbrooke, 7 à Trois-Rivières et 6 à Québec. Cette répartition sera confirmée après l’exploration initiale et avec l’enseignant.

Si les données sont insuffisantes, je discuterai d’un ajustement avant de fixer définitivement l’échantillon.

Je décrirai les critères utilisés dans le rapport. L’échantillon ne sera pas considéré comme représentatif de tous les établissements des trois villes.

Comme la sélection commencera dans Kéroul, elle ne permettra pas d’étudier les établissements présents uniquement dans OSM.

### Éléments inclus

* Un échantillon de 20 établissements ouverts au public, au total pour les trois villes.
* Une catégorie d’établissements, ou deux si nécessaire.
* La recherche des établissements dans les deux sources.
* Le relevé des informations disponibles et des informations manquantes.
* Des scripts Python simples pour extraire et préparer les données.
* Un tableau comparatif.
* Un court rapport présentant la méthode, les résultats et les limites.

### Éléments exclus

* Le développement d’une application Web ou mobile.
* La création d’une interface interactive, de filtres ou d’un moteur de recherche.
* Une étude exhaustive des établissements des trois villes.
* Un classement des villes selon leur accessibilité.
* Une certification de l’accessibilité des établissements.
* Une vérification systématique sur le terrain.
* Le calcul d’itinéraires accessibles.
* L’analyse détaillée des trottoirs, des pentes et des parcours.
* La modification des données d’OpenStreetMap.
* La collecte de données personnelles.

## 6. Résultats attendus

### Tableau comparatif

Je préparerai un tableau comprenant les informations suivantes, lorsqu’elles seront disponibles et que leur utilisation sera permise :

* Le nom de l’établissement.
* La ville, l’adresse et la catégorie.
* La référence de l’objet OSM.
* La valeur de l’attribut `wheelchair` et les renseignements utiles dans OSM.
* La référence de la fiche Kéroul.
* La cote et les renseignements utiles sur l’accessibilité dans Kéroul.
* Les dates de collecte et les autres dates disponibles.
* Le résultat de la comparaison.
* Une courte observation justifiant ce résultat.

Je conserverai les informations des deux sources dans des colonnes séparées.

### Identification des établissements

Avant de comparer les informations, je vérifierai qu’elles concernent le même établissement à partir du nom, de l’adresse et de la localisation. Les scripts Python pourront proposer des correspondances, mais je les vérifierai manuellement.

Si une correspondance reste incertaine, je le signalerai et je ne la traiterai pas comme une correspondance confirmée.

Je veillerai à ne pas confondre un établissement avec une entrée, un bâtiment ou un autre objet voisin.

### Règles de comparaison

J’utiliserai les règles suivantes pour classer les résultats :

| Résultat | Règle |
|---|---|
| Informations semblables | Les renseignements concernent la même caractéristique et décrivent une situation compatible. |
| Informations différentes | Les renseignements concernent la même caractéristique, mais décrivent des situations contradictoires. |
| Comparaison non possible | Les renseignements n’ont pas une signification suffisamment proche ou ne sont pas assez précis pour conclure. |
| Information non renseignée | L’établissement est retrouvé dans la source, mais l’information recherchée est absente. |
| Établissement non retrouvé | Je n’ai pas pu identifier avec certitude l’établissement dans la source consultée. |

Je ne considérerai pas automatiquement une valeur OSM comme équivalente à une cote Kéroul.

Je comparerai uniquement les renseignements qui portent sur la même caractéristique. Par exemple, je ne comparerai pas directement une information concernant seulement l’entrée avec une appréciation globale de l’établissement.

Si la comparaison ne peut pas être justifiée, je retiendrai « Comparaison non possible ».

L’absence d’information ne sera jamais interprétée comme une absence d’accessibilité.

En cas de différence, je présenterai les informations des deux sources sans décider automatiquement que l’une est correcte et l’autre erronée.

### Étapes de réalisation

1. Consulter les conditions d’utilisation des sources.
2. Définir les secteurs et les catégories.
3. Préciser les critères de sélection et constituer l’échantillon de 20 établissements.
4. Rechercher et relever les informations dans OSM et Kéroul.
5. Préparer les données avec des scripts Python simples et vérifier manuellement les correspondances.
6. Remplir le tableau comparatif selon les règles définies.
7. Vérifier le tableau et les références.
8. Rédiger une synthèse des résultats et des limites.

### Outils envisagés

J’utiliserai Python (avec la bibliothèque pandas) pour des scripts simples : exécuter les requêtes Overpass, nettoyer les données et proposer des correspondances entre établissements. Je vérifierai manuellement ces correspondances.

J’utiliserai un tableur, comme Excel ou LibreOffice Calc, pour organiser les informations et préparer les tableaux.

J’utiliserai GitHub pour conserver la documentation du projet et les fichiers dont la publication est autorisée.

Le projet ne nécessitera ni développement d’application ni programmation complexe : les scripts resteront courts et simples.

### Livrables

À la fin du projet, je fournirai :

* Un tableau présentant les résultats de la comparaison des 20 établissements, dans les limites des droits de redistribution.
* Une liste des sources et des dates de collecte.
* Les requêtes OSM utilisées, si je réalise une extraction.
* Les scripts Python utilisés, dans les limites des droits de redistribution.
* Un court rapport présentant la sélection de l’échantillon, la méthode, les résultats et les limites.
* Un fichier README présentant le contenu du dépôt GitHub.

Je pourrai ajouter une carte fixe de localisation si elle facilite la présentation. Elle ne sera pas un livrable indispensable, sous réserve des attentes de l’enseignant.

Je pourrai présenter quelques nombres simples, comme le nombre de cas comparables ou d’informations manquantes. Chaque nombre concernera uniquement l’échantillon et sera accompagné du nombre total de cas considéré.

### Vérification du travail

Je vérifierai :

* Que l’échantillon contient 20 établissements distincts dans les secteurs retenus.
* Que les informations relevées correspondent aux bons établissements.
* Que les valeurs originales et les références ont été correctement notées.
* Que les scripts ne transforment pas une information manquante en valeur négative et ne comptent pas deux fois le même établissement.
* Que les règles de comparaison sont appliquées de manière cohérente.
* Que les informations absentes et les cas incertains sont signalés.
* Que les conclusions correspondent aux observations du tableau.

Cette vérification concernera la qualité du relevé et de la comparaison. Elle ne constituera pas une vérification sur le terrain de l’accessibilité réelle.

## 7. Contraintes et questions ouvertes

### Conditions d’utilisation et publication

Je respecterai les conditions d’utilisation des sources et je publierai uniquement les informations dont la redistribution est autorisée.

Je distinguerai les informations utilisées pour l’analyse de celles qui pourront être publiées sur GitHub.

Si les conditions ne permettent pas l’utilisation prévue des informations, je discuterai d’un ajustement du projet avec l’enseignant.

### Autres contraintes

* Mon temps est limité, je suis débutante en programmation et je souhaite conserver une méthode simple.
* Les informations peuvent être absentes, imprécises ou anciennes.
* Les classifications des deux sources peuvent être difficiles à comparer.
* Certains établissements peuvent ne pas être retrouvés avec certitude dans OSM.
* Le choix de partir de Kéroul influencera les résultats.
* Les résultats ne pourront pas être généralisés à tous les établissements des trois villes.
* Je ne pourrai pas garantir les conditions réelles d’accès au moment d’une visite.

### Travail préliminaire déjà réalisé

Lors d’une première exploration, j’ai compté dans OSM les éléments portant l’attribut `wheelchair` dans quatre villes, à l’aide de la même requête Overpass appliquée à la ville entière :

| Ville | Nodes | Ways | Relations | Total |
|---|---:|---:|---:|---:|
| Sherbrooke | 99 | 59 | 3 | 161 |
| Trois-Rivières | 65 | 33 | 1 | 99 |
| Québec | 362 | 361 | 3 | 726 |
| Drummondville | 5 | 7 | 0 | 12 |

Ces nombres représentent des éléments OSM, et non des établissements distincts. Ils peuvent inclure des doublons, par exemple un même établissement représenté par un node et un way, des entrées ou d’autres objets.

Ils portent sur l’ensemble de chaque ville et non sur les centres-villes. Ils ne permettent pas de comparer l’accessibilité des villes : les écarts peuvent refléter la fréquence à laquelle l’attribut est renseigné dans OSM.

Drummondville ne comptait que 12 éléments portant cet attribut dans cette extraction. Ce résultat préliminaire m’amène à proposer Québec comme troisième ville, sous réserve de l’avis de l’enseignant et de la disponibilité des fiches Kéroul. Il ne suffit toutefois pas à déterminer le nombre d’établissements réellement comparables entre les deux sources.

Cette exploration ne constitue pas l’échantillon de la présente étude.

Je conserverai la requête et la date d’extraction, et je préparerai une collecte adaptée aux secteurs et aux catégories retenus. Lors de la recherche des établissements dans OSM, je n’imposerai pas la présence de l’attribut `wheelchair`.

### Points à confirmer avec l’enseignant

* Le choix de Québec comme troisième ville.
* Les limites des trois secteurs.
* La catégorie, ou les deux catégories, à retenir.
* Les critères de sélection et la répartition des 20 établissements.
* La réalisation du projet sous la forme d’un tableau comparatif et d’un court rapport, sans développement d’application, avec des scripts Python simples pour préparer les données.
* La nécessité éventuelle d’une carte fixe pour répondre aux attentes géographiques du cours.

Ma priorité sera de réaliser une étude comparative simple, claire et limitée à 20 établissements, en respectant les conditions d’utilisation des sources et sans développer d’application.
