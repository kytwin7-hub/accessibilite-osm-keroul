"""Propose des correspondances entre les fiches Kéroul et les éléments OSM.

Le nom, la rue et la catégorie servent à calculer un score. Les corrections
manuelles documentées sont conservées. Chaque résultat doit être vérifié.
"""
import csv
import difflib
import re
import unicodedata

KEROUL_CSV = "data/processed/candidats_keroul.csv"
OSM_CSV = "data/processed/osm_centre_ville_resume.csv"
OUTPUT_CSV = "data/processed/appariement_propose.csv"

CITY_KEY = {"Sherbrooke": "sherbrooke", "Trois-Rivières": "trois-rivieres", "Québec": "quebec"}

# Corrections manuelles vérifiées le 2026-12-06.
MANUAL_CORRECTIONS = {
    "Brûlerie FARO Wellington Nord": {
        "osm_type": "node",
        "osm_id": "560635268",
        "reason": "Variante du nom non reconnue par le score ; élément trouvé à l’adresse "
                  "exacte de l’établissement.",
    },
    "Vieille prison de Trois-Rivières (Musée POP)": {
        "osm_type": "way",
        "osm_id": "100252158",
        "reason": "La vieille prison possède son propre élément OSM, distinct de celui du "
                  "Musée POP proposé automatiquement.",
    },
    "Funiculaire du Vieux-Québec": {
        "osm_type": "node",
        "osm_id": "12987832690",
        "reason": "Le nom OSM court a obtenu un score incertain ; élément situé à l’adresse "
                  "indiquée sur la fiche Kéroul.",
    },
}

# Catégories Kéroul et valeurs OSM compatibles.
CATEGORY_FAMILIES = [
    ("musée", ["museum", "attraction", "gallery"]),
    ("bibliothèque", ["library"]),
    ("restaurant", ["restaurant", "cafe", "fast_food", "bar"]),
    ("café", ["cafe", "restaurant"]),
    ("hôtel", ["hotel", "hostel", "guest_house"]),
    ("théâtre", ["theatre", "arts_centre", "cinema"]),
    ("spectacle", ["theatre", "arts_centre", "cinema"]),
]


def normalize_text(text: str) -> str:
    """Met le texte en minuscules et retire accents et ponctuation."""
    decomposed = unicodedata.normalize("NFKD", text or "")
    without_accents = "".join(c for c in decomposed if not unicodedata.combining(c))
    lowered = re.sub(r"[^a-z0-9 ]", " ", without_accents.lower())
    return re.sub(r"\s+", " ", lowered).strip()


def street_of(address: str) -> str:
    """Extrait et normalise le nom de la rue."""
    parts = (address or "").split(",", 1)
    return normalize_text(parts[1] if len(parts) > 1 else address)


def name_score(first: str, second: str) -> float:
    """Calcule la similarité entre deux noms, de 0 à 1."""
    name_a, name_b = normalize_text(first), normalize_text(second)
    if not name_a or not name_b:
        return 0.0
    ratio = difflib.SequenceMatcher(None, name_a, name_b).ratio()
    tokens_a, tokens_b = set(name_a.split()), set(name_b.split())
    union = tokens_a | tokens_b
    jaccard = len(tokens_a & tokens_b) / len(union) if union else 0.0
    # Le nom court doit contenir au moins deux mots.
    shorter, longer = (tokens_a, tokens_b) if len(tokens_a) <= len(tokens_b) else (tokens_b, tokens_a)
    containment = 0.95 if len(shorter) >= 2 and shorter <= longer else 0.0
    return max(ratio, jaccard, containment)


def category_bonus(keroul_category: str, osm_category: str) -> float:
    """Ajoute un bonus si les catégories sont compatibles."""
    keroul_norm = normalize_text(keroul_category)
    osm_norm = normalize_text(osm_category)
    for keyword, values in CATEGORY_FAMILIES:
        if normalize_text(keyword) in keroul_norm and any(v in osm_norm for v in values):
            return 0.10
    return 0.0


def best_match(keroul_row: dict, osm_rows: list[dict]) -> tuple[dict | None, float, bool]:
    """Trouve le meilleur élément OSM pour une fiche Kéroul."""
    keroul_street = street_of(keroul_row["adresse"])
    best: dict | None = None
    best_score = 0.0
    best_street_match = False
    for osm_row in osm_rows:
        score = name_score(keroul_row["etablissement"], osm_row["nom"])
        street_match = bool(keroul_street) and keroul_street in normalize_text(osm_row["adresse"])
        effective = score
        if street_match and score >= 0.5:
            effective += 0.15
        if score >= 0.4:
            effective += category_bonus(keroul_row["categorie"], osm_row["categorie"])
        if effective > best_score:
            best, best_score, best_street_match = osm_row, effective, street_match
    return best, best_score, best_street_match


def proposed_status(score: float) -> str:
    """Associe un statut au score. Une vérification manuelle reste nécessaire."""
    if score < 0.5:
        return "non retrouvé (proposé)"
    if score >= 0.85:
        return "certain (à vérifier)"
    return "probable (à vérifier)"


def manual_correction(keroul_row: dict, osm_rows: list[dict]) -> tuple[dict, float, bool] | None:
    """Retourne la correction manuelle si l'élément existe dans les données."""
    correction = MANUAL_CORRECTIONS.get(keroul_row["etablissement"])
    if correction is None:
        return None
    for osm_row in osm_rows:
        if osm_row["osm_type"] == correction["osm_type"] and osm_row["osm_id"] == correction["osm_id"]:
            score = name_score(keroul_row["etablissement"], osm_row["nom"])
            keroul_street = street_of(keroul_row["adresse"])
            street_match = bool(keroul_street) and keroul_street in normalize_text(osm_row["adresse"])
            return osm_row, score, street_match
    return None


def main() -> None:
    """Propose une correspondance pour chaque fiche et crée le fichier CSV."""
    with open(KEROUL_CSV, encoding="utf-8") as file:
        keroul_rows = list(csv.DictReader(file))
    with open(OSM_CSV, encoding="utf-8") as file:
        osm_rows = list(csv.DictReader(file))
    osm_by_city: dict[str, list[dict]] = {}
    for row in osm_rows:
        osm_by_city.setdefault(row["ville"], []).append(row)

    if not keroul_rows:
        raise ValueError(f"Aucune fiche trouvée dans : {KEROUL_CSV}")
    if not osm_rows:
        raise ValueError(f"Aucun élément OSM trouvé dans : {OSM_CSV}")

    output_rows = []
    for keroul_row in keroul_rows:
        city_key = CITY_KEY.get(keroul_row.get("ville", ""))
        if city_key is None:
            print(f"Avertissement : ville inattendue « {keroul_row.get('ville', '')} » pour "
                  f"« {keroul_row.get('etablissement', '')} » ; aucun élément OSM ne sera proposé.")
        city_rows = osm_by_city.get(city_key, [])
        corrected = manual_correction(keroul_row, city_rows)
        if corrected is not None:
            best, score, street_match = corrected
            matched = True
            status = "certain (correction manuelle documentée, à vérifier)"
        else:
            if keroul_row.get("etablissement") in MANUAL_CORRECTIONS:
                print(f"Avertissement : correction manuelle introuvable dans les données OSM pour "
                      f"« {keroul_row['etablissement']} » ; proposition automatique ci-dessous, à vérifier.")
            best, score, street_match = best_match(keroul_row, city_rows)
            matched = best is not None and score >= 0.5
            status = proposed_status(score)
        output_rows.append({
            "ville": keroul_row["ville"],
            "etablissement_keroul": keroul_row["etablissement"],
            "keroul_cote": keroul_row["keroul_cote"],
            "keroul_annee_evaluation": keroul_row["keroul_annee_evaluation"],
            "keroul_url": keroul_row["keroul_url"],
            "date_consultation": keroul_row["date_consultation"],
            "osm_nom": best["nom"] if matched else "",
            "osm_type": best["osm_type"] if matched else "",
            "osm_id": best["osm_id"] if matched else "",
            "osm_wheelchair": best["wheelchair"] if matched else "",
            "osm_url": f"https://www.openstreetmap.org/{best['osm_type']}/{best['osm_id']}" if matched else "",
            "score_nom": f"{score:.2f}",
            "rue_correspond": "oui" if street_match else "non",
            "statut_propose": status,
            "date_extraction_osm": best["date_extraction"] if matched else "",
        })
        print(f"{keroul_row['ville']:15} {keroul_row['etablissement'][:45]:45} -> "
              f"{(best['nom'][:40] if matched else '—'):40} score={score:.2f} "
              f"wheelchair={best['wheelchair'] if matched else ''} [{status}]")

    from pathlib import Path
    Path(OUTPUT_CSV).parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(output_rows[0].keys()))
        writer.writeheader()
        writer.writerows(output_rows)
    print(f"\n{len(output_rows)} lignes enregistrées dans : {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
