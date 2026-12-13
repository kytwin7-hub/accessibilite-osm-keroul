Le programme récupère les informations des 20 établissements déjà présents dans le fichier fourni

Il récupère notamment la valeur de la balise `wheelchair` pour chaque établissement, puis la compare avec les anciennes évaluations de Kéroul.

Les données Kéroul restent inchangées.

Après l'actualisation, deux fichiers sont créés :

"data/outputs/tableau-comparatif-frais.csv" : le nouveau tableau comparatif.
"data/raw/osm_20_etablissements_frais.json" : les données récupérées depuis OpenStreetMap.

Le fichier original `tableau-comparatif.csv` reste inchangé.

Structure du projet:

`main.py` : lancement du programme.
`tableau-comparatif.csv` : tableau initial.
`src/` : scripts Python.
`data/outputs/` : nouveaux résultats.
`data/raw/` : données récupérées depuis OSM.
`tests/` : tests du programme.