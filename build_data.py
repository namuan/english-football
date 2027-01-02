import json
import pandas as pd

from validate_data import validate_season_coverage

# 1. Fetch Historical Data (1888 - 2024/25)
ENG_SOCCER_URL = "https://raw.githubusercontent.com/jalapic/engsoccerdata/master/data-raw/england.csv"
print("Fetching engsoccerdata...")
df = pd.read_csv(ENG_SOCCER_URL, low_memory=False)

top_flight = df[df["tier"] == 1]
seasons_map = {}

for season, group in top_flight.groupby("Season"):
    teams = set(group["home"].dropna().unique()).union(set(group["visitor"].dropna().unique()))
    seasons_map[int(season)] = list(teams)

# 2. Fill the 2022/23 historical gap and patch recent seasons from Football-Data.co.uk
recent_urls = {
    2022: "https://www.football-data.co.uk/mmz4281/2223/E0.csv",
    2025: "https://www.football-data.co.uk/mmz4281/2526/E0.csv",
    2026: "https://www.football-data.co.uk/mmz4281/2627/E0.csv"
}

for yr, url in recent_urls.items():
    try:
        recent_df = pd.read_csv(url)
        teams = set(recent_df["HomeTeam"].dropna().unique()).union(set(recent_df["AwayTeam"].dropna().unique()))
        seasons_map[yr] = list(teams)
        print(f"Patched season {yr}/{yr+1} ({len(teams)} teams)")
    except Exception as e:
        print(f"Warning: Could not fetch {yr} data ({e})")

# 3. Normalize Historical Club Names
NAME_NORMALIZATION = {
    "Newton Heath": "Manchester United",
    "Small Heath": "Birmingham City",
    "Birmingham": "Birmingham City",
    "Woolwich Arsenal": "Arsenal",
    "The Wednesday": "Sheffield Wednesday",
    "glossop": "Glossop North End",
    "Glossop": "Glossop North End",
    "Man United": "Manchester United",
    "Man City": "Manchester City",
    "Nott'm Forest": "Nottingham Forest",
    "Sheffield Weds": "Sheffield Wednesday",
    "Wolves": "Wolverhampton Wanderers",
    "West Brom": "West Bromwich Albion",
    "QPR": "Queens Park Rangers",
    "Brighton": "Brighton & Hove Albion",
    "Accrington F.C.": "Accrington",
    "Bournemouth": "AFC Bournemouth",
    "Coventry": "Coventry City",
    "Hull": "Hull City",
    "Ipswich": "Ipswich Town",
    "Leeds": "Leeds United",
    "Leicester": "Leicester City",
    "Newcastle": "Newcastle United",
    "Tottenham": "Tottenham Hotspur",
    "West Ham": "West Ham United"
}

# 4. Clubs with Historical Stadium Relocations (Chronological Venues)
STADIUM_HISTORY = {
    "Arsenal": [
        {"from": 1888, "to": 1912, "lat": 51.4881, "lng": 0.0886, "stadium": "Manor Ground, Plumstead"},
        {"from": 1913, "to": 2005, "lat": 51.5550, "lng": -0.1086, "stadium": "Highbury"},
        {"from": 2006, "to": 2099, "lat": 51.5549, "lng": -0.1084, "stadium": "Emirates Stadium"}
    ],
    # Villa moved on 17 April 1897. The season-level map uses Wellington Road
    # through 1896/97 and Villa Park from the first full season, 1897/98.
    # Approximate historic ground location (see README for sources).
    "Aston Villa": [
        {"from": 1888, "to": 1896, "lat": 52.5149, "lng": -1.9039, "stadium": "Wellington Road, Perry Barr"},
        {"from": 1897, "to": 2099, "lat": 52.5092, "lng": -1.8848, "stadium": "Villa Park"}
    ],
    "Blackburn Rovers": [
        {"from": 1888, "to": 1889, "lat": 53.7536, "lng": -2.5042, "stadium": "Leamington Road"},
        {"from": 1890, "to": 2099, "lat": 53.7286, "lng": -2.4892, "stadium": "Ewood Park"}
    ],
    "Bolton Wanderers": [
        {"from": 1888, "to": 1894, "lat": 53.5714, "lng": -2.4186, "stadium": "Pike's Lane"},
        {"from": 1895, "to": 1996, "lat": 53.5683, "lng": -2.4164, "stadium": "Burnden Park"},
        {"from": 1997, "to": 2099, "lat": 53.5806, "lng": -2.5356, "stadium": "Toughsheet Community Stadium"}
    ],
    "Brentford": [
        {"from": 1888, "to": 2019, "lat": 51.4882, "lng": -0.3026, "stadium": "Griffin Park"},
        {"from": 2020, "to": 2099, "lat": 51.4907, "lng": -0.2886, "stadium": "Gtech Community Stadium"}
    ],
    "Brighton & Hove Albion": [
        {"from": 1888, "to": 1996, "lat": 50.8428, "lng": -0.1714, "stadium": "Goldstone Ground"},
        {"from": 2011, "to": 2099, "lat": 50.8616, "lng": -0.0837, "stadium": "Amex Stadium"}
    ],
    "Coventry City": [
        {"from": 1888, "to": 2004, "lat": 52.4119, "lng": -1.4900, "stadium": "Highfield Road"},
        {"from": 2005, "to": 2099, "lat": 52.4481, "lng": -1.4956, "stadium": "Coventry Building Society Arena"}
    ],
    "Derby County": [
        {"from": 1888, "to": 1894, "lat": 52.9278, "lng": -1.4606, "stadium": "County Ground"},
        {"from": 1895, "to": 1996, "lat": 52.9094, "lng": -1.4647, "stadium": "Baseball Ground"},
        {"from": 1997, "to": 2099, "lat": 52.9150, "lng": -1.4472, "stadium": "Pride Park"}
    ],
    "Everton": [
        {"from": 1888, "to": 1891, "lat": 53.4308, "lng": -2.9608, "stadium": "Anfield"},
        {"from": 1892, "to": 2024, "lat": 53.4388, "lng": -2.9663, "stadium": "Goodison Park"},
        {"from": 2025, "to": 2099, "lat": 53.4272, "lng": -3.0031, "stadium": "Hill Dickinson Stadium"}
    ],
    "Huddersfield Town": [
        {"from": 1888, "to": 1993, "lat": 53.6531, "lng": -1.7636, "stadium": "Leeds Road"},
        {"from": 1994, "to": 2099, "lat": 53.6542, "lng": -1.7683, "stadium": "John Smith's Stadium"}
    ],
    "Hull City": [
        {"from": 1888, "to": 2001, "lat": 53.7519, "lng": -0.3711, "stadium": "Boothferry Park"},
        {"from": 2002, "to": 2099, "lat": 53.7461, "lng": -0.3678, "stadium": "MKM Stadium"}
    ],
    "Leicester City": [
        {"from": 1888, "to": 2001, "lat": 52.6231, "lng": -1.1406, "stadium": "Filbert Street"},
        {"from": 2002, "to": 2099, "lat": 52.6204, "lng": -1.1422, "stadium": "King Power Stadium"}
    ],
    "Manchester City": [
        {"from": 1888, "to": 1922, "lat": 53.4686, "lng": -2.2014, "stadium": "Hyde Road"},
        {"from": 1923, "to": 2002, "lat": 53.4511, "lng": -2.2353, "stadium": "Maine Road"},
        {"from": 2003, "to": 2099, "lat": 53.4831, "lng": -2.2004, "stadium": "Etihad Stadium"}
    ],
    "Manchester United": [
        {"from": 1888, "to": 1892, "lat": 53.4956, "lng": -2.2039, "stadium": "North Road"},
        {"from": 1893, "to": 1909, "lat": 53.4792, "lng": -2.1856, "stadium": "Bank Street"},
        {"from": 1910, "to": 2099, "lat": 53.4631, "lng": -2.2913, "stadium": "Old Trafford"}
    ],
    "Middlesbrough": [
        {"from": 1888, "to": 1902, "lat": 54.5639, "lng": -1.2456, "stadium": "Linthorpe Road"},
        {"from": 1903, "to": 1994, "lat": 54.5631, "lng": -1.2469, "stadium": "Ayresome Park"},
        {"from": 1995, "to": 2099, "lat": 54.5783, "lng": -1.2169, "stadium": "Riverside Stadium"}
    ],
    "Millwall": [
        {"from": 1888, "to": 1992, "lat": 51.4839, "lng": -0.0558, "stadium": "The Old Den"},
        {"from": 1993, "to": 2099, "lat": 51.4859, "lng": -0.0509, "stadium": "The Den"}
    ],
    "Notts County": [
        {"from": 1888, "to": 1909, "lat": 52.9368, "lng": -1.1332, "stadium": "Trent Bridge Cricket Ground"},
        {"from": 1910, "to": 2099, "lat": 52.9425, "lng": -1.1372, "stadium": "Meadow Lane"}
    ],
    "Reading": [
        {"from": 1888, "to": 1997, "lat": 51.4561, "lng": -0.9961, "stadium": "Elm Park"},
        {"from": 1998, "to": 2099, "lat": 51.4222, "lng": -0.9828, "stadium": "Select Car Leasing Stadium"}
    ],
    "Southampton": [
        {"from": 1888, "to": 2000, "lat": 50.9147, "lng": -1.4131, "stadium": "The Dell"},
        {"from": 2001, "to": 2099, "lat": 50.9058, "lng": -1.3911, "stadium": "St Mary's Stadium"}
    ],
    "Stoke City": [
        {"from": 1888, "to": 1996, "lat": 53.0003, "lng": -2.1811, "stadium": "Victoria Ground"},
        {"from": 1997, "to": 2099, "lat": 52.9883, "lng": -2.1756, "stadium": "bet365 Stadium"}
    ],
    "Sunderland": [
        {"from": 1888, "to": 1897, "lat": 54.9189, "lng": -1.3753, "stadium": "Newcastle Road"},
        {"from": 1898, "to": 1996, "lat": 54.9211, "lng": -1.3756, "stadium": "Roker Park"},
        {"from": 1997, "to": 2099, "lat": 54.9144, "lng": -1.3883, "stadium": "Stadium of Light"}
    ],
    "Swansea City": [
        {"from": 1888, "to": 2004, "lat": 51.6131, "lng": -3.9531, "stadium": "Vetch Field"},
        {"from": 2005, "to": 2099, "lat": 51.6422, "lng": -3.9351, "stadium": "Swansea.com Stadium"}
    ],
    "West Bromwich Albion": [
        {"from": 1888, "to": 1899, "lat": 52.5237, "lng": -1.9902, "stadium": "Stoney Lane"},
        {"from": 1900, "to": 2099, "lat": 52.5092, "lng": -1.9639, "stadium": "The Hawthorns"}
    ],
    "West Ham United": [
        {"from": 1888, "to": 2015, "lat": 51.5319, "lng": 0.0394, "stadium": "Boleyn Ground (Upton Park)"},
        {"from": 2016, "to": 2099, "lat": 51.5387, "lng": -0.0166, "stadium": "London Stadium"}
    ],
    "Wigan Athletic": [
        {"from": 1888, "to": 1998, "lat": 53.5414, "lng": -2.6258, "stadium": "Springfield Park"},
        {"from": 1999, "to": 2099, "lat": 53.5478, "lng": -2.6539, "stadium": "Brick Community Stadium"}
    ],
    "Wimbledon": [
        {"from": 1888, "to": 1990, "lat": 51.4342, "lng": -0.1867, "stadium": "Plough Lane"},
        {"from": 1991, "to": 2003, "lat": 51.3983, "lng": -0.0856, "stadium": "Selhurst Park"}
    ],
    "Wolverhampton Wanderers": [
        {"from": 1888, "to": 1888, "lat": 52.5684, "lng": -2.1254, "stadium": "Dudley Road"},
        {"from": 1889, "to": 2099, "lat": 52.5903, "lng": -2.1303, "stadium": "Molineux"}
    ]
}

# 5. Single-Ground Clubs (1888 - Present)
SINGLE_VENUES = {
    "Accrington": {"lat": 53.7586, "lng": -2.3711, "stadium": "Thorneyholme Road"},
    "AFC Bournemouth": {"lat": 50.7352, "lng": -1.8383, "stadium": "Dean Court"},
    "Barnsley": {"lat": 53.5522, "lng": -1.4675, "stadium": "Oakwell"},
    "Birmingham City": {"lat": 52.4756, "lng": -1.8682, "stadium": "St Andrew's"},
    "Blackpool": {"lat": 53.8047, "lng": -3.0481, "stadium": "Bloomfield Road"},
    "Bradford City": {"lat": 53.8042, "lng": -1.7590, "stadium": "Valley Parade"},
    "Bradford Park Avenue": {"lat": 53.7819, "lng": -1.7711, "stadium": "Park Avenue"},
    "Bristol City": {"lat": 51.4400, "lng": -2.6203, "stadium": "Ashton Gate"},
    "Burnley": {"lat": 53.7892, "lng": -2.2302, "stadium": "Turf Moor"},
    "Bury": {"lat": 53.5806, "lng": -2.2947, "stadium": "Gigg Lane"},
    "Cardiff City": {"lat": 51.4728, "lng": -3.2031, "stadium": "Cardiff City Stadium"},
    "Carlisle United": {"lat": 54.8956, "lng": -2.9136, "stadium": "Brunton Park"},
    "Charlton Athletic": {"lat": 51.4864, "lng": 0.0364, "stadium": "The Valley"},
    "Chelsea": {"lat": 51.4817, "lng": -0.1910, "stadium": "Stamford Bridge"},
    "Crystal Palace": {"lat": 51.3983, "lng": -0.0856, "stadium": "Selhurst Park"},
    "Darwen": {"lat": 53.7042, "lng": -2.4739, "stadium": "Barley Bank"},
    "Fulham": {"lat": 51.4749, "lng": -0.2217, "stadium": "Craven Cottage"},
    "Glossop North End": {"lat": 53.4450, "lng": -1.9469, "stadium": "North Road"},
    "Grimsby Town": {"lat": 53.5703, "lng": -0.0464, "stadium": "Blundell Park"},
    "Ipswich Town": {"lat": 52.0544, "lng": 1.1447, "stadium": "Portman Road"},
    "Leeds United": {"lat": 53.7778, "lng": -1.5722, "stadium": "Elland Road"},
    "Leyton Orient": {"lat": 51.5601, "lng": -0.0126, "stadium": "Brisbane Road"},
    "Liverpool": {"lat": 53.4308, "lng": -2.9608, "stadium": "Anfield"},
    "Luton Town": {"lat": 51.8842, "lng": -0.4316, "stadium": "Kenilworth Road"},
    "Newcastle United": {"lat": 54.9756, "lng": -1.6217, "stadium": "St James' Park"},
    "Northampton Town": {"lat": 52.2353, "lng": -0.9333, "stadium": "County Ground"},
    "Norwich City": {"lat": 52.6222, "lng": 1.3092, "stadium": "Carrow Road"},
    "Nottingham Forest": {"lat": 52.9400, "lng": -1.1328, "stadium": "City Ground"},
    "Oldham Athletic": {"lat": 53.5553, "lng": -2.1286, "stadium": "Boundary Park"},
    "Oxford United": {"lat": 51.7164, "lng": -1.2081, "stadium": "Manor Ground"},
    "Portsmouth": {"lat": 50.7964, "lng": -1.0639, "stadium": "Fratton Park"},
    "Preston North End": {"lat": 53.7722, "lng": -2.6881, "stadium": "Deepdale"},
    "Queens Park Rangers": {"lat": 51.5092, "lng": -0.2322, "stadium": "Loftus Road"},
    "Sheffield United": {"lat": 53.3703, "lng": -1.4708, "stadium": "Bramall Lane"},
    "Sheffield Wednesday": {"lat": 53.4114, "lng": -1.5006, "stadium": "Hillsborough"},
    "Swindon Town": {"lat": 51.5644, "lng": -1.7706, "stadium": "County Ground"},
    "Tottenham Hotspur": {"lat": 51.6042, "lng": -0.0662, "stadium": "White Hart Lane / THS"},
    "Watford": {"lat": 51.6499, "lng": -0.4015, "stadium": "Vicarage Road"},
}

# 6. Aggregate Seasons & Venues per Club
clubs_dict = {}
missing_coords = set()

for season, teams in sorted(seasons_map.items()):
    for raw_team in teams:
        team = NAME_NORMALIZATION.get(raw_team, raw_team)

        if team not in clubs_dict:
            if team in STADIUM_HISTORY:
                venues = STADIUM_HISTORY[team]
            elif team in SINGLE_VENUES:
                v = SINGLE_VENUES[team]
                venues = [{"from": 1888, "to": 2099, "lat": v["lat"], "lng": v["lng"], "stadium": v["stadium"]}]
            else:
                missing_coords.add(team)
                continue

            clubs_dict[team] = {
                "club": team,
                "venues": venues,
                "seasons": []
            }
        if season not in clubs_dict[team]["seasons"]:
            clubs_dict[team]["seasons"].append(season)

for team in sorted(missing_coords):
    print(f"MISSING COORDS FOR: {team}")

output = sorted(list(clubs_dict.values()), key=lambda x: x["club"])
validate_season_coverage(output)

with open("clubs.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2)

print(f"Success! Exported {len(output)} top-flight clubs with historical venues to clubs.json.")
