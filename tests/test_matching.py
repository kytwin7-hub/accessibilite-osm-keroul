"""Tests unitaires pour les fonctions de matching et de comparaison."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from comparative_table import comparison_result  # Import effectué après l’ajout du dossier src au chemin Python.
from matching import (  # Import effectué après l’ajout du dossier src au chemin Python.
    MANUAL_CORRECTIONS,
    manual_correction,
    name_score,
    normalize_text,
    proposed_status,
    street_of,
)


class TestNormalizeText(unittest.TestCase):
    def test_strips_accents_and_punctuation(self):
        self.assertEqual(normalize_text("Bibliothèque Éva-Senécal"), "bibliotheque eva senecal")

    def test_empty_input(self):
        self.assertEqual(normalize_text(""), "")


class TestNameScore(unittest.TestCase):
    def test_identical_names(self):
        self.assertEqual(name_score("Théâtre Granada", "Théâtre Granada"), 1.0)

    def test_contained_name_scores_high(self):
        score = name_score("Musée de la nature et des sciences de Sherbrooke",
                           "Musée de la nature et des sciences")
        self.assertGreaterEqual(score, 0.85)

    def test_single_letter_name_does_not_match_everything(self):
        # Vérifie qu’un nom d’une seule lettre ne crée pas de faux résultat.
        self.assertLess(name_score("Bibliothèque municipale Éva-Senécal", "B"), 0.5)

    def test_city_name_alone_is_not_a_match(self):
        self.assertLess(name_score("Hilton Québec", "Québec"), 0.85)


class TestStreetOf(unittest.TestCase):
    def test_extracts_street(self):
        self.assertEqual(street_of("241, rue Dufferin"), "rue dufferin")


class TestProposedStatus(unittest.TestCase):
    def test_thresholds(self):
        self.assertEqual(proposed_status(0.9), "certain (à vérifier)")
        self.assertEqual(proposed_status(0.6), "probable (à vérifier)")
        self.assertEqual(proposed_status(0.2), "non retrouvé (proposé)")


class TestManualCorrections(unittest.TestCase):
    def osm_row(self, osm_type, osm_id, nom="Élément", adresse=""):
        return {"osm_type": osm_type, "osm_id": osm_id, "nom": nom, "adresse": adresse}

    def test_three_documented_corrections(self):
        self.assertEqual(len(MANUAL_CORRECTIONS), 3)
        for correction in MANUAL_CORRECTIONS.values():
            self.assertTrue(correction["osm_id"].isdigit())
            self.assertTrue(correction["reason"])

    def test_correction_returns_the_verified_element(self):
        keroul = {"etablissement": "Funiculaire du Vieux-Québec", "adresse": "16, rue du Petit-Champlain"}
        rows = [self.osm_row("node", "12987832690", "Funiculaire", "16, rue du Petit-Champlain"),
                self.osm_row("node", "1", "Autre élément")]
        corrected = manual_correction(keroul, rows)
        self.assertIsNotNone(corrected)
        best, _score, street_match = corrected
        self.assertEqual(best["osm_id"], "12987832690")
        self.assertTrue(street_match)

    def test_no_correction_for_other_establishments(self):
        keroul = {"etablissement": "Théâtre Granada", "adresse": "53, rue Wellington Nord"}
        self.assertIsNone(manual_correction(keroul, []))


class TestComparisonResult(unittest.TestCase):
    def row(self, wheelchair, rating, status="certain (à vérifier)"):
        return {"statut_propose": status, "osm_wheelchair": wheelchair, "keroul_cote": rating}

    def test_missing_tag_is_missing_information(self):
        self.assertEqual(comparison_result(self.row("", "Accessible")),
                         "Information non renseignée")

    def test_yes_and_accessible_agree(self):
        self.assertEqual(comparison_result(self.row("yes", "Accessible")),
                         "Informations semblables")

    def test_no_against_accessible_differs(self):
        self.assertEqual(comparison_result(self.row("no", "Partiellement accessible")),
                         "Informations différentes")

    def test_no_and_non_accessible_agree(self):
        self.assertEqual(comparison_result(self.row("no", "Non accessible")),
                         "Informations semblables")

    def test_yes_against_non_accessible_differs(self):
        self.assertEqual(comparison_result(self.row("yes", "Non accessible")),
                         "Informations différentes")

    def test_limited_against_accessible_to_examine(self):
        self.assertEqual(comparison_result(self.row("limited", "Accessible")),
                         "Comparaison non possible (à examiner)")

    def test_unmatched_is_flagged(self):
        self.assertTrue(comparison_result(
            self.row("", "Accessible", "non retrouvé (proposé)")).startswith("Établissement non retrouvé"))


if __name__ == "__main__":
    unittest.main()
