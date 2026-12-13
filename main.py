
import argparse
import sys


def main() -> int:
    #parser = argparse.ArgumentParser(
    #    description="Actualisation des données OSM et comparaison avec Kéroul."
    #)

    #parser.add_argument(
    #    "--historique",
    #    action="store_true",
    #    help="Afficher les résultats historiques."
    #)

    #parser.add_argument(
    #    "--rafraichir",
    #    action="store_true",
    #    help="Actualiser les données OSM."
    #)

    #args = parser.parse_args()

    #if args.historique:
    #    from src.historical_results import main as historical_main
    #    return historical_main()

    print("=" * 68)
    print("ACTUALISATION DES DONNÉES OPENSTREETMAP")
    print("=" * 68)
    print("Les évaluations Kéroul historiques seront conservées.")
    print()

    try:
        from src.refresh_osm_sample import main as refresh_main
        return refresh_main()

    except ImportError as exc:
        print(f"Erreur de chargement : {exc}")
        return 1

    except Exception as exc:
        print(f"Erreur inattendue : {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
