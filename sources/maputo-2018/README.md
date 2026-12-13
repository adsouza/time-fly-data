# Maputo and Katembe at the end of 2018

The opening-year bridge view uses a single observation from [Geofabrik's Mozambique archive](https://download.geofabrik.de/africa/mozambique.html). Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). The [January 1 extract](https://download.geofabrik.de/africa/mozambique/mozambique-190101.osm.pbf) contains no local edits after December 31, 2018. The source checksum and last local edit are in [the audit](audit.json).

The interval [2018, 2019) represents one year of observation. It gives no construction or demolition dates. Edits can postdate construction and coverage varies by neighbourhood. The database contains 2,098 roads and paths and 38,702 building footprints. Heights and road widths are estimated where tags are absent.

The extraction keeps complete ways, then selects by first vertex inside 32.525–32.591° E and 25.942–25.998° S. It excludes two buildings already covered by dated OSM data and both carriageways of the separately modelled bridge. Adjacent road segments remain. The supplementary ledgers use the same OSM keys as the worldwide collection. Their date fields retain the original tags, including missing values.

## Reproduction

Run from a [Time Fly](https://github.com/adsouza/time-fly) checkout with osmium-tool and the locked bake environment. Set DATA to the absolute path of this data checkout. The script preserves the worldwide index prefixes and appends the six Maputo packs.

```sh
curl -fLO https://download.geofabrik.de/africa/mozambique/mozambique-190101.osm.pbf
PYTHONPATH=packaging uv run --project tools/bake --locked --with orjson python "$DATA/sources/maputo-2018/bake.py" mozambique-190101.osm.pbf "$DATA"
```
