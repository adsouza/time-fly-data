# Time Fly survey data

This repository distributes historical building, street and path geometry for [Time Fly](https://github.com/adsouza/time-fly). The game requests nearby packs by commit. Full desktop installations include the complete dataset.

## Attribution and licence

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). The derived databases, indexes and date ledgers are available under the [Open Database Licence 1.0](https://opendatacommons.org/licenses/odbl/1-0/). The source is the [December 7, 2026 planet](https://planet.openstreetmap.org/pbf/planet-261207.osm.pbf).

## Contents

- `osm-buildings/` contains 2,625 independently downloadable building packs.
- `osm-roads/` contains 1,164 road and path packs.
- `sources/buildings/` and `sources/roads/` contain the spatial and temporal indexes, selection counts and compressed ledgers of original date tags.

See the [selection rules, pack format and reproduction instructions](https://github.com/adsouza/time-fly/tree/main/data/osm/history) in the game repository. A feature's date does not guarantee that its modern shape matches the historical one.
