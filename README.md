# English Top-Flight Football Lights (1888–2027)

An interactive, year-by-year geospatial visualization of every club to play in the English top flight from the inaugural 1888–89 Football League season through the 2026–27 Premier League season.

**▶ Live site:** https://namuan.github.io/english-football/

## Screenshots

![1888–89: the 12 founding clubs](screenshots/01-1888-founding.png)

*1888–89 — the 12 founding clubs*

![1992–93: the first Premier League season, 22 clubs](screenshots/02-premier-league-1992.png)

*1992–93 — the first Premier League season (22 clubs)*

![2026–27: 20 Premier League clubs](screenshots/03-current-2026-27.png)

*2026–27 — the current 20-club Premier League*

<img src="screenshots/04-mobile.png" alt="Mobile view (iPhone)" width="320">

*Mobile (iPhone)*

## Quick Start

This project uses [`uv`](https://docs.astral.sh/uv/) for dependency management.

1. **Install dependencies:**
   ```bash
   uv sync
   ```

2. **Generate the dataset (`clubs.json`):**
   ```bash
   uv run python build_data.py
   ```
   This downloads historical match records from `engsoccerdata` (1888–2025), fills the 2022/23 gap and patches recent seasons (2025/26–2026/27) from `football-data.co.uk`, normalizes historical club names, attaches chronological stadium coordinates, and validates season coverage before writing `clubs.json`.

3. **Start a local web server:**
   ```bash
   uv run python -m http.server 8000
   ```

4. **Open in your browser:**
   Navigate to `http://localhost:8000` and click **Play**.

## Data checks

Run the offline coverage and promotion/relegation regression tests against the checked-in dataset:

```bash
python -m unittest discover -s tests -v
```

The generator rejects missing non-war seasons and incorrect Premier League club counts before replacing the dataset.

## Features
- **Additive Glowing City Lights:** Overlapping clubs in London, Manchester, Liverpool, Birmingham, and Sheffield combine into brighter hotspots and dim upon relegation.
- **Historical Stadium Relocations:** Dots smoothly animate across cities in the exact season clubs moved grounds (e.g., Woolwich → Highbury → Emirates, Hyde Road → Maine Road → Etihad, Goodison Park → Hill Dickinson Stadium).
- **WWI & WWII Suspension States:** Automatically dims the map during 1915–1918 and 1939–1945 with historical banners.
- **Interactive Controls:** Play/pause timeline scrubber, playback speeds (`1x`, `2.5x`, `5x`), era jump shortcuts, hover tooltips, and click-to-isolate club filtering.

## Aston Villa's historic ground

Aston Villa played at Wellington Road in Perry Barr in the inaugural 1888–89 season and officially moved to Villa Park on 17 April 1897. The map shows one venue per season: for this mid-season move, it uses the ground at the start of the season (Wellington Road through 1896–97, Villa Park from 1897–98). The former ground's pin is approximate.

- [Birchfield Heritage Trail](https://birchfield.org.uk/heritage-trail/) — original site, now Leslie and Willmore Roads.
- [Aston Villa's heritage timeline](https://s3.eu-west-1.amazonaws.com/gc-media-assets.gc.avfcservices.co.uk/6450db80-f650-11ec-928d-3b29163abbc6.pdf#page=10) — official move date.
- [Wellington Road location and historic map](https://en.wikipedia.org/wiki/Wellington_Road_(Perry_Barr)) — approximate coordinates.

## Other founding-club grounds

Four more inaugural Football League clubs have their original grounds represented. The ground shown is the primary home for the season; historic sites that have since been redeveloped use approximate coordinates.

| Club | Original ground in the map | First season at later ground |
| --- | --- | --- |
| Wolverhampton Wanderers | Dudley Road (1888–89) | Molineux, 1889–90 |
| Blackburn Rovers | Leamington Road (1888–89 to 1889–90) | Ewood Park, 1890–91 |
| West Bromwich Albion | Stoney Lane (1888–89 to 1899–1900) | The Hawthorns, 1900–01 |
| Notts County | Trent Bridge Cricket Ground (1888–89 to 1909–10) | Meadow Lane, 1910–11 |

Notts County used other venues for some fixtures when cricket was using Trent Bridge; the season-level map shows its main ground rather than every individual fixture.

Sources:
- [Wolves' inaugural match programme](https://www.wolves.co.uk/news/features/20200823-inside-the-museum-first-match-programme/) and [Dudley Road location](https://en.wikipedia.org/wiki/Dudley_Road).
- [Blackburn's Ewood Park history](https://images.gc.roversservices.co.uk/9986d2b0-9fa7-11f0-a3bb-db373b9c8b6e.pdf#page=13) and [Leamington Road location](https://en.wikipedia.org/wiki/Leamington_Road), checked against the [historical ground map](https://oldvelodromes.co.uk/HTML%20tracks/823.html).
- [Black Country derby history](https://www.wolves.co.uk/news/features/20240124-old-gold-ten-moments-that-define-the-black-country-derby/) and [Stoney Lane location](https://en.wikipedia.org/wiki/Stoney_Lane).
- [Trent Bridge history](https://www.trentbridge.co.uk/news/2018/january/when-trent-bridge-hosted-notts-countys-first-ever-football-league-game-and-derby-matches-against-forest.html) and [cricket ground coordinates](https://www.latlong.net/place/trent-bridge-cricket-ground-nottingham-uk-31695.html).

## Data Sources & Acknowledgements

- **Historical Match Data (1888–2025):** [engsoccerdata](https://github.com/jalapic/engsoccerdata) (`england.csv`) — curated historical English football league results.
- **Supplemental Seasons (2022/23, 2025/26–2026/27):** [Football-Data.co.uk](https://www.football-data.co.uk/) — Premier League CSV match datasets.
- **Map Boundaries:** [UK-GeoJSON](https://github.com/martinjc/UK-GeoJSON) (`lad.json`) — local authority district boundaries filtered to England and Wales.
- **Basemap & Visualization:** [MapLibre GL JS](https://maplibre.org/), [Carto Dark Matter](https://carto.com/basemaps/), and [deck.gl](https://deck.gl/).

## License

This project is licensed under the [MIT License](LICENSE).
