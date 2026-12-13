"""Crée le tableau comparatif à partir des correspondances Kéroul–OSM.

Les informations des deux sources restent dans des colonnes séparées.
Les règles de comparaison sont appliquées sans supposer qu’une source est
plus fiable que l’autre.
"""
import csv
from collections import Counter

MATCHING_CSV = "data/processed/appariement_propose.csv"
OUTPUT_CSV = "data/outputs/tableau-comparatif.csv"


def comparison_result(row: dict) -> str:
    """Applique les règles de comparaison à une ligne."""
    status = (row.get("statut_propose") or "")
    if status.startswith("non retrouvé"):
        return "Établissement non retrouvé (à vérifier)"
    if status.startswith("probable"):
        return "À vérifier (appariement probable)"
    wheelchair = (row.get("osm_wheelchair") or "").strip().lower()
    rating = (row.get("keroul_cote") or "").strip()
    if wheelchair == "":
        # Une balise absente ne signifie pas que le lieu est inaccessible.
        return "Information non renseignée"
    if wheelchair == "yes" and rating == "Accessible":
        return "Informations semblables"
    if wheelchair == "limited" and rating == "Partiellement accessible":
        return "Informations semblables"
    if wheelchair == "no" and rating == "Non accessible":
        return "Informations semblables"
    if wheelchair == "no" and rating in ("Accessible", "Partiellement accessible"):
        return "Informations différentes"
    if wheelchair == "yes" and rating == "Non accessible":
        return "Informations différentes"
    if wheelchair == "yes" and rating == "Partiellement accessible":
        return "Comparaison non possible (à examiner)"
    if wheelchair == "limited" and rating in ("Accessible", "Non accessible"):
        return "Comparaison non possible (à examiner)"
    return "À examiner"


def build_row(row: dict) -> dict:
    """Prépare une ligne du tableau en gardant les deux sources séparées."""
    return {
        "Ville": row["ville"],
        "Établissement": row["etablissement_keroul"],
        "OSM : identifiant": f"{row['osm_type']} {row['osm_id']}".strip(),
        "OSM : wheelchair": row["osm_wheelchair"],
        "OSM : date d'extraction": row["date_extraction_osm"],
        "Kéroul : cote": row["keroul_cote"],
        "Kéroul : année d'évaluation": row["keroul_annee_evaluation"],
        "Kéroul : date de consultation": row["date_consultation"],
        "Appariement": row["statut_propose"],
        "Résultat de la comparaison": comparison_result(row),
        "OSM : lien": row["osm_url"],
        "Kéroul : lien": row["keroul_url"],
    }


def main() -> None:
    """Lit les correspondances et crée le tableau comparatif."""
    with open(MATCHING_CSV, encoding="utf-8") as file:
        rows = [build_row(row) for row in csv.DictReader(file)]
    if not rows:
        raise ValueError(f"Aucune donnée trouvée dans : {MATCHING_CSV}")
    from pathlib import Path
    Path(OUTPUT_CSV).parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(Counter(row["Résultat de la comparaison"] for row in rows))
    print(f"Tableau enregistré dans : {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
