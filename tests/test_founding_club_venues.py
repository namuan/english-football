import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "clubs.json"

# Club, first season at the later ground, original and later venue records.
HISTORIES = (
    ("Wolverhampton Wanderers", 1889, ("Dudley Road", 52.5684, -2.1254),
     ("Molineux", 52.5903, -2.1303)),
    ("Blackburn Rovers", 1890, ("Leamington Road", 53.7536, -2.5042),
     ("Ewood Park", 53.7286, -2.4892)),
    ("West Bromwich Albion", 1900, ("Stoney Lane", 52.5237, -1.9902),
     ("The Hawthorns", 52.5092, -1.9639)),
    ("Notts County", 1910, ("Trent Bridge Cricket Ground", 52.9368, -1.1332),
     ("Meadow Lane", 52.9425, -1.1372)),
)


class FoundingClubVenueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        clubs = json.loads(DATA.read_text(encoding="utf-8"))
        cls.clubs = {club["club"]: club for club in clubs}

    def test_inaugural_season_preserves_founders(self):
        self.assertEqual(sum(1888 in c["seasons"] for c in self.clubs.values()), 12)
        for name, *_ in HISTORIES:
            self.assertIn(1888, self.clubs[name]["seasons"])

    def test_original_and_later_ground_cover_each_active_season(self):
        for name, change, old, new in HISTORIES:
            club = self.clubs[name]
            with self.subTest(club=name):
                self.assertIn(change - 1, club["seasons"])
                self.assertIn(change, club["seasons"])
                self.assertEqual(len(club["venues"]), 2)
            for year in club["seasons"]:
                with self.subTest(club=name, season=year):
                    venues = [v for v in club["venues"] if v["from"] <= year <= v["to"]]
                    self.assertEqual(len(venues), 1)
                    venue = venues[0]
                    self.assertEqual((venue["stadium"], venue["lat"], venue["lng"]),
                                     old if year < change else new)

    def test_venue_intervals_are_contiguous_and_nonoverlapping(self):
        for name, change, *_ in HISTORIES:
            with self.subTest(club=name):
                venues = self.clubs[name]["venues"]
                self.assertEqual([(v["from"], v["to"]) for v in venues],
                                 [(1888, change - 1), (change, 2099)])


if __name__ == "__main__":
    unittest.main()
