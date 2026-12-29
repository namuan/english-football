import copy
import json
import unittest
from pathlib import Path

from validate_data import validate_season_coverage

DATA = Path(__file__).resolve().parents[1] / "clubs.json"


def roster(clubs, year):
    return {club["club"] for club in clubs if year in club["seasons"]}


class SeasonCoverageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.clubs = json.loads(DATA.read_text(encoding="utf-8"))

    def test_all_non_war_seasons_are_present_and_premier_league_counts_match(self):
        validate_season_coverage(self.clubs)

    def test_2022_23_promotion_and_relegation(self):
        before, restored, after = (roster(self.clubs, year) for year in (2021, 2022, 2023))
        self.assertEqual(len(restored), 20)
        # Official annual general meeting transition records:
        # https://www.premierleague.com/en/news/2641586
        self.assertEqual(restored - before, {"AFC Bournemouth", "Fulham", "Nottingham Forest"})
        self.assertEqual(before - restored, {"Burnley", "Norwich City", "Watford"})
        # https://www.premierleague.com/en/news/3537056
        self.assertEqual(after - restored, {"Burnley", "Luton Town", "Sheffield United"})
        self.assertEqual(restored - after, {"Leeds United", "Leicester City", "Southampton"})

    def test_missing_season_is_rejected(self):
        clubs = copy.deepcopy(self.clubs)
        for club in clubs:
            club["seasons"] = [year for year in club["seasons"] if year != 2021]
        with self.assertRaisesRegex(ValueError, "2021/2022: missing season"):
            validate_season_coverage(clubs)

    def test_partial_premier_league_season_is_rejected(self):
        clubs = copy.deepcopy(self.clubs)
        next(club for club in clubs if 2021 in club["seasons"])["seasons"].remove(2021)
        with self.assertRaisesRegex(ValueError, "2021/2022: expected 20 clubs, found 19"):
            validate_season_coverage(clubs)


if __name__ == "__main__":
    unittest.main()
