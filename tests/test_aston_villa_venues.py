import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "clubs.json"


class AstonVillaVenueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        clubs = json.loads(DATA.read_text(encoding="utf-8"))
        cls.villa = next(club for club in clubs if club["club"] == "Aston Villa")

    def test_wellington_road_at_start_of_each_early_season(self):
        # Villa moved in April 1897, near the end of 1896/97.
        for year in range(1888, 1897):
            with self.subTest(year=year):
                self.assertIn(year, self.villa["seasons"])
                venues = [v for v in self.villa["venues"] if v["from"] <= year <= v["to"]]
                self.assertEqual(len(venues), 1)
                self.assertEqual(venues[0]["stadium"], "Wellington Road, Perry Barr")
                self.assertEqual((venues[0]["lat"], venues[0]["lng"]), (52.5149, -1.9039))

    def test_first_full_season_and_current_villa_park(self):
        for year in (1897, 1898, 2026):
            with self.subTest(year=year):
                self.assertIn(year, self.villa["seasons"])
                venues = [v for v in self.villa["venues"] if v["from"] <= year <= v["to"]]
                self.assertEqual(len(venues), 1)
                self.assertEqual(venues[0]["stadium"], "Villa Park")
                self.assertEqual((venues[0]["lat"], venues[0]["lng"]), (52.5092, -1.8848))


if __name__ == "__main__":
    unittest.main()
