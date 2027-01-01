# Time Fly data

This repository distributes historical and present-day survey geometry, railways and the baked world tables for [Time Fly](https://github.com/adsouza/time-fly). The game requests nearby historical packs by commit. The present-day packs have their own [manifest and credits](sources/modern/).

## Attribution and licence

Dated OpenStreetMap data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). The derived databases, indexes and date ledgers are available under the [Open Database Licence 1.0](https://opendatacommons.org/licenses/odbl/1-0/). The worldwide source is the [December 7, 2026 planet](https://planet.openstreetmap.org/pbf/planet-261207.osm.pbf).

## Present-day surveys

- `modern-buildings/` contains 3,652 building packs.
- `modern-roads/` contains 9,195 street and path packs.
- `modern-streets/` contains 9,195 street detail packs, one for each street pack.
- `modern-piers/` contains 227 waterfront packs.
- `modern-golf/` contains 482 golf course packs.
- `modern-power/` contains 806 power line packs.
- [Modern sources](sources/modern/) includes the indexes, source records, checksums and attribution for these six separate databases.

## OpenHistoricalMap surveys

The [OpenHistoricalMap inventory and credits](sources/historical/) cover buildings, industrial sites, roads and political geography. Feature-specific terms apply. The game pins these files separately from the dated OpenStreetMap surveys. [Today's districts](sources/historical/README.md#todays-districts), from Overture Maps, are pinned with them.

## Railways

`railways/` holds the 604 baked tiles of the world's railways, past and present, and `railways-web/` the same tiles compressed for the browser game. The [railway notes](railways/) list their sources and terms.

## World tables

`tables/` holds the 28 baked tables the game loads before play: shores, rivers, glaciers, forests, relief, land use, settlements and city outlines. The [table inventory](tables/) lists the source and terms of each one.

## Visual references

The [screenshot index](screenshots/) links to 370 review images organized by their original test folders. The game does not download these images during play.

## Dated OpenStreetMap surveys

- `osm-buildings/` contains 2,647 independently downloadable building packs.
- `osm-roads/` contains 1,168 road and path packs.
- `sources/buildings/` and `sources/roads/` contain the spatial and temporal indexes, worldwide selection counts and compressed ledgers of original date tags.
- [Maputo in 2018](sources/maputo-2018/) contributes one additional road pack and five building packs to those totals, with separate observation ledgers and source attribution.
- [Old Paris](sources/old-paris/) contributes 17 building packs and three road packs: today's buildings by the year they were built, from Apur, and the streets and houses of the Vasserot atlas.

See the [selection rules, pack format and reproduction instructions](https://github.com/adsouza/time-fly/tree/main/data/osm/history) in the game repository. A feature's date does not guarantee that its modern shape matches the historical one.
