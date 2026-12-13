# Present-day surveys

This snapshot covers 109 approach routes and 116 additional districts in Time Fly. An approach combines overlapping squares around the flight target, the centre and the camera. Of the [116 districts](buildings/districts.json), 92 cover 3 km × 3 km and 24 cover 10 km × 10 km. Roads extend to whole source tiles. The pier survey extends 200 m beyond each district and also includes five port sites.

The game uses the indexes to locate nearby data. [packs.json](packs.json) lists the file length in bytes and the SHA-256 digest of each pack as stored, using paths relative to the repository root. Pin the containing Git commit alongside the manifest. Pack numbers can change after a bake.

## Sources and attribution

Each derived database is distributed separately under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).

- [Buildings](buildings/) use the [Overture Maps Foundation buildings theme](https://docs.overturemaps.org/attribution/#buildings), release 2026-11-18.0. The bake fits oriented rectangles to footprints and parts. Missing heights use floor counts, then the 2018 neighbourhood mean net building height from [GHS-BUILT-H R2023A](https://doi.org/10.2905/85005901-3A49-48DD-9D19-6261354F56FE) by Pesaresi and Politis, European Commission Joint Research Centre, then a default.
- [Streets and paths](roads/) use [OpenFreeMap](https://openfreemap.org/) tiles from November 22, 2026, with the [OpenMapTiles](https://openmaptiles.org/) schema. The bake clips each line to its source tile and estimates widths by class. The MR2 extension stores freeway class, relative layer, direction, ramp status and estimated approach elevations alongside the original MR1 road rows. The [tile list](roads/tiles.json) includes SHA-256 digests.
- [Piers](piers/) use [Overture Maps Foundation](https://docs.overturemaps.org/attribution/) base infrastructure, land, water and buildings from release 2026-11-18.0. The bake merges pier areas, buffers centrelines, clips surveyed shores and retains supported buildings. In Tokyo, OpenFreeMap bridge spans 1572386632, 547864352 and 1572927972 also select the adjoining Overture riverbanks within 800 m of each landing. The [source ledger](piers/sources.jsonl.gz) records feature identifiers. This index addresses individual frames, with up to 32 per pack.

Overture building sources include Microsoft Global ML Building Footprints (ODbL) and USGS 3DEP lidar (public domain). Sources under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) include Esri Community Maps contributors, Google Open Buildings, [Qian Shi et al., East Asian buildings (2023)](https://doi.org/10.5281/zenodo.8174931) and Spain’s Instituto Geográfico Nacional (derived from BTN 2024). Includes data from the City of Vancouver, BC, Canada, under the [Open Government Licence – Vancouver](https://opendata.vancouver.ca/pages/licence/).
