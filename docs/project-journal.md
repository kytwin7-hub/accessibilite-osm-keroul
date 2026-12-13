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
