"""Actualise les balises OSM des 20 établissements déjà validés.

Les identifiants OSM du CSV client servent de clés stables. Les données
Kéroul restent celles du fichier fourni et leur date n'est pas modifiée.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT_CSV = ROOT / "tableau-comparatif.csv"
OUTPUT_DIR = ROOT / "data" / "outputs"
OUTPUT_CSV = OUTPUT_DIR / "tableau-comparatif-frais.csv"
RAW_JSON = ROOT / "data" / "raw" / "osm_20_etablissements_frais.json"

ENDPOINTS = (
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.nchc.org.tw/api/interpreter",
)
USER_AGENT = "Kamelia-Accessibility-Research/1.0 (research comparison)"
TIMEOUT_SECONDS = 100
RETRIES_PER_ENDPOINT = 2

REQUIRED_COLUMNS = (
    "Ville", "Établissement", "OSM : identifiant", "OSM : wheelchair",
    "OSM : date d'extraction", "Kéroul : cote",
    "Kéroul : année d'évaluation", "Kéroul : date de consultation",
    "Appariement", "Résultat de la comparaison", "OSM : lien", "Kéroul : lien",
)

def parse_osm_id(value: str) -> tuple[str, int]:
    parts = (value or "").strip().split()
    if len(parts) != 2 or parts[0] not in {"node", "way", "relation"}:
        raise ValueError(f"Identifiant OSM invalide : {value!r}")
    try:
        osm_id = int(parts[1])
    except ValueError as exc:
        raise ValueError(f"Identifiant OSM invalide : {value!r}") from exc
    if osm_id <= 0:
        raise ValueError(f"Identifiant OSM invalide : {value!r}")
    return parts[0], osm_id

def read_source(path: Path = INPUT_CSV) -> list[dict[str, str]]:
    if not path.is_file():
        raise FileNotFoundError(
            f"CSV client introuvable : {path}. Placez tableau-comparatif.csv "
            "à côté de main.py."
        )
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("Le CSV client est vide ou sans en-tête.")
        missing = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
        if missing:
            raise ValueError("Colonnes requises absentes : " + ", ".join(missing))
        rows = list(reader)
    if not rows:
        raise ValueError("Le CSV client ne contient aucun établissement.")
    for row in rows:
        parse_osm_id(row["OSM : identifiant"])
    return rows

def build_query(rows: list[dict[str, str]]) -> str:
    grouped: dict[str, list[int]] = {"node": [], "way": [], "relation": []}
    for row in rows:
        kind, ident = parse_osm_id(row["OSM : identifiant"])
        if ident not in grouped[kind]:
            grouped[kind].append(ident)
    clauses = []
    for kind in ("node", "way", "relation"):
        if grouped[kind]:
            ids = ",".join(str(i) for i in grouped[kind])
            clauses.append(f"{kind}(id:{ids});")
    return "[out:json][timeout:90];\n(\n  " + "\n  ".join(clauses) + "\n);\nout tags center;"

def fetch_overpass(query: str) -> dict:
    last_error: Exception | None = None
    body = urllib.parse.urlencode({"data": query}).encode("utf-8")
    for endpoint in ENDPOINTS:
        for attempt in range(1, RETRIES_PER_ENDPOINT + 1):
            request = urllib.request.Request(
                endpoint,
                data=body,
                headers={
                    "User-Agent": USER_AGENT,
                    "Content-Type": "application/x-www-form-urlencoded",
                    "Accept": "application/json",
                },
                method="POST",
            )
            try:
                with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                    payload = response.read()
                data = json.loads(payload.decode("utf-8"))
                if not isinstance(data, dict) or not isinstance(data.get("elements"), list):
                    raise ValueError("Réponse Overpass JSON inattendue.")
                return data
            except (urllib.error.URLError, TimeoutError, OSError, ValueError,
                    json.JSONDecodeError) as exc:
                last_error = exc
                print(f"  {endpoint} — tentative {attempt}/{RETRIES_PER_ENDPOINT} : {exc}")
                if attempt < RETRIES_PER_ENDPOINT:
                    time.sleep(2 * attempt)
    raise RuntimeError(
        "Aucun serveur Overpass n'a fourni une réponse exploitable. "
        f"Dernière erreur : {last_error}"
    )

def fetch_official_osm_api(rows: list[dict[str, str]]) -> dict:
    """Repli par l'API officielle OSM, avec une requête espacée par élément."""
    elements = []
    missing = []
    for index, row in enumerate(rows, start=1):
        kind, ident = parse_osm_id(row["OSM : identifiant"])
        url = f"https://api.openstreetmap.org/api/0.6/{kind}/{ident}.json"
        request = urllib.request.Request(
            url,
            headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
            method="GET",
        )
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                payload = json.loads(response.read().decode("utf-8"))
            candidates = payload.get("elements", [])
            element = next(
                (item for item in candidates
                 if item.get("type") == kind and str(item.get("id")) == str(ident)),
                None,
            )
            if element is None:
                raise RuntimeError(f"Réponse API OSM sans élément {kind}/{ident}.")
            elements.append(element)
            print(f"  API OSM officielle : {index}/{len(rows)} récupéré ({kind}/{ident})")
        except urllib.error.HTTPError as exc:
            if exc.code in (404, 410):
                missing.append((kind, str(ident), f"HTTP {exc.code}"))
                print(f"  API OSM officielle : {kind}/{ident} introuvable/supprimé (HTTP {exc.code})")
            else:
                raise RuntimeError(
                    f"API OSM : échec pour {kind}/{ident}, HTTP {exc.code}. "
                    "Actualisation interrompue pour éviter un tableau incomplet."
                ) from exc
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            raise RuntimeError(
                f"API OSM : échec réseau pour {kind}/{ident} : {exc}. "
                "Actualisation interrompue pour éviter un tableau incomplet."
            ) from exc
        if index < len(rows):
            time.sleep(1.0)
    return {
        "elements": elements,
        "missing_elements": missing,
        "source_api": "API officielle OpenStreetMap",
    }


def compare(wheelchair: str, rating: str, retrieved: bool) -> str:
    if not retrieved:
        return "OSM non récupéré (à vérifier)"
    w = (wheelchair or "").strip().lower()
    r = (rating or "").strip()
    if not w:
        return "Information non renseignée"
    if (w == "yes" and r == "Accessible") or (
        w == "limited" and r == "Partiellement accessible"
    ) or (w == "no" and r == "Non accessible"):
        return "Informations semblables"
    if (w == "no" and r in ("Accessible", "Partiellement accessible")) or (
        w == "yes" and r == "Non accessible"
    ):
        return "Informations différentes"
    if (w == "yes" and r == "Partiellement accessible") or (
        w == "limited" and r in ("Accessible", "Non accessible")
    ):
        return "Comparaison non possible (à examiner)"
    return "À examiner"

def refresh(rows: list[dict[str, str]], today: str | None = None) -> tuple[list[dict], dict]:
    query = build_query(rows)
    try:
        response = fetch_overpass(query)
        response_source = "Overpass"
    except RuntimeError as overpass_error:
        print(f"Overpass indisponible : {overpass_error}")
        print("Bascule vers l'API officielle OpenStreetMap (requêtes espacées).")
        response = fetch_official_osm_api(rows)
        response_source = response.get("source_api", "API officielle OpenStreetMap")
    elements = {}
    for element in response["elements"]:
        key = (element.get("type"), str(element.get("id")))
        elements[key] = element

    date = today or dt.date.today().isoformat()
    output = []
    missing_keys = {
        (kind, ident) for kind, ident, _reason
        in response.get("missing_elements", [])
    }
    missing_reasons = {
        (kind, ident): reason for kind, ident, reason
        in response.get("missing_elements", [])
    }
    counts = {"récupérés": 0, "introuvables/supprimés": 0, "non récupérés": 0,
              "wheelchair renseigné": 0, "wheelchair absent": 0}
    for original in rows:
        row = dict(original)
        kind, ident = parse_osm_id(row["OSM : identifiant"])
        element = elements.get((kind, str(ident)))
        row["OSM : wheelchair historique"] = row.get("OSM : wheelchair", "")
        row["OSM : date d'extraction historique"] = row.get("OSM : date d'extraction", "")
        row["OSM : date d'extraction"] = date
        if element is None:
            row["OSM : wheelchair"] = ""
            if (kind, str(ident)) in missing_keys:
                reason = missing_reasons[(kind, str(ident))]
                row["OSM : statut de récupération"] = f"introuvable/supprimé ({reason})"
                row["Résultat de la comparaison"] = "Élément OSM introuvable/supprimé"
                counts["introuvables/supprimés"] += 1
            else:
                row["OSM : statut de récupération"] = "non récupéré"
                row["Résultat de la comparaison"] = compare("", row.get("Kéroul : cote", ""), False)
                counts["non récupérés"] += 1
        else:
            tags = element.get("tags") or {}
            wheelchair = tags.get("wheelchair", "")
            row["OSM : wheelchair"] = wheelchair
            row["OSM : statut de récupération"] = "élément récupéré"
            row["Résultat de la comparaison"] = compare(
                wheelchair, row.get("Kéroul : cote", ""), True
            )
            counts["récupérés"] += 1
            if wheelchair:
                counts["wheelchair renseigné"] += 1
            else:
                counts["wheelchair absent"] += 1
        output.append(row)
    return output, {"date_extraction": date, "elements_reçus": len(elements),
                    "source_api": response_source, "résultats": counts, "requête": query,
                    "éléments_osm_récupérés": response["elements"],
                    "éléments_introuvables": response.get("missing_elements", [])}

def write_outputs(rows: list[dict], metadata: dict) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    RAW_JSON.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0].keys())
    # Écrit d'abord des fichiers temporaires, puis remplace les sorties.
    temp_csv = OUTPUT_CSV.with_suffix(".csv.tmp")
    temp_json = RAW_JSON.with_suffix(".json.tmp")
    with temp_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    with temp_json.open("w", encoding="utf-8") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)
    temp_csv.replace(OUTPUT_CSV)
    temp_json.replace(RAW_JSON)

def main() -> int:
    print("Actualisation OSM des 20 établissements du CSV client")
    print("Les évaluations et dates Kéroul restent historiques et inchangées.")
    try:
        rows = read_source()
        print(f"Établissements à actualiser : {len(rows)}")
        output, metadata = refresh(rows)
        write_outputs(output, metadata)
    except (OSError, ValueError, RuntimeError, csv.Error) as exc:
        print(f"ÉCHEC : {exc}")
        print("Aucun nouveau tableau n'a été publié. Le CSV client original reste intact.")
        return 1

    print(f"\nExtraction terminée : {metadata['date_extraction']}")
    for label, count in metadata["résultats"].items():
        print(f"  {label} : {count}")
    print(f"\nNouveau tableau : {OUTPUT_CSV}")
    print(f"Réponse brute et métadonnées : {RAW_JSON}")
    print("Le fichier tableau-comparatif.csv fourni par le client n'a pas été modifié.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
