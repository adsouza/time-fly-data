# Railway tiles

The 604 tiles here hold the world's railways, past and present, as [Time Fly](https://github.com/adsouza/time-fly) draws them. A build of the game copies them in with [`packaging/fetch_railways.py`](https://github.com/adsouza/time-fly/blob/main/packaging/fetch_railways.py), so no build has to ask OpenHistoricalMap's Overpass server for them. The game's [`data/railways/`](https://github.com/adsouza/time-fly/tree/main/data/railways) pins the size and SHA-256 of each tile, at a commit of this repository. Keep pinned commits reachable.

Each `N.rail` is one 5-degree tile, uncompressed. [`railways-web/`](../railways-web/) has each as one Zstandard frame under the same name, with the index of the tiles there are: the browser game loads those, and an installed game the ones here. The game's [railway notes](https://github.com/adsouza/time-fly/blob/main/data/README.md#railway-tracks) describe the format, the selection rules and the bake.

The tracks are not a copy of the sources. The bake joins tracks that the sources break, so that trains can run on, and rounds the corners between them. The added track is a guess.

## Credits and terms

The tiles are a derived database under the [Open Database Licence 1.0](https://opendatacommons.org/licenses/odbl/1-0/).

- **Today's track:** © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), from [RailGlobe](https://cartobaldrica.github.io/RailGlobe/) via Protomaps, [snapshot of December 5, 2026](https://github.com/cartobaldrica/RailGlobe/blob/03113874fdd15e89bf1588860d6f485b0e7a3f67/data/processing/railroads.parquet).
- **Today's city railways:** © OpenStreetMap contributors, from the [Geofabrik](https://download.geofabrik.de/) and [BBBike](https://download.bbbike.org/osm/bbbike/) extracts that the game's [railway notes](https://github.com/adsouza/time-fly/blob/main/data/README.md#railway-tracks) list.
- **Earlier years:** [OpenHistoricalMap contributors](https://www.openhistoricalmap.org/copyright), snapshot 2026-12-06T03:13:05Z. Only ways under the default CC0 terms, or marked CC0, public domain or ODbL.
- **Lines over old bridges:** today's track, from the year the bridge opened, where the past has none. Bridges and years from [Wikidata](https://www.wikidata.org) (CC0), fetched December 30, 2026.

## Publishing a new bake

1. In a checkout of the game, run `uv run --script tools/bakers/bake_railways.py`, following its [railway notes](https://github.com/adsouza/time-fly/blob/main/data/README.md#railway-tracks), then `python3 packaging/fetch_railways.py crates/timefly/assets/railways --write-pins`.
2. Replace the `.rail` files here with the new ones and correct the credits above. Remove `railways-web/` and make it anew with the game's `uv run --script packaging/stage_railways.py crates/timefly/assets/railways <this checkout>/railways-web`. Merge that with a merge commit.
3. In the game's pull request, put that commit in `data/railways/revision.txt` beside the new pins.
