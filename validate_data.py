"""Validate the season coverage promised by the interactive timeline."""

from collections import Counter

FIRST_SEASON = 1888
LAST_SEASON = 2026
WAR_SEASONS = set(range(1915, 1919)) | set(range(1939, 1946))


def validate_season_coverage(clubs):
    # Check the final, normalized map data (not just the source rows).
    counts = Counter(year for club in clubs for year in set(club["seasons"]))
    problems = []
    for year in range(FIRST_SEASON, LAST_SEASON + 1):
        if year in WAR_SEASONS:
            continue
        count = counts[year]
        if not count:
            problems.append(f"{year}/{year + 1}: missing season")
        elif year >= 1992:
            expected = 22 if year <= 1994 else 20
            if count != expected:
                problems.append(f"{year}/{year + 1}: expected {expected} clubs, found {count}")
    if problems:
        raise ValueError("Incomplete top-flight season coverage: " + "; ".join(problems))
