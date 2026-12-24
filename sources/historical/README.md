# OpenHistoricalMap surveys

Geometry, historical names and metadata courtesy of [OpenHistoricalMap contributors](https://www.openhistoricalmap.org/). The default dedication is CC0. The source ledgers preserve individual licence and attribution tags, including CC BY, CC BY-SA, ODbL and Datenlizenz Deutschland where applicable. See the linked import notes for sources, exclusions, date rules and reproduction commands.

| Game directory | Contents | Indexes and source records | Import notes |
| --- | --- | --- | --- |
| `ohm-buildings/` | 346 building packs | [Buildings](buildings/) | [Building import](https://github.com/adsouza/time-fly/tree/5dba9b3d01a35ac731b60fac3659eb9342b288ba/data/landmarks/ohm) |
| `ohm-industry/` | 46 industrial and waterfront packs | [Industry](industry/) | [Industry import](https://github.com/adsouza/time-fly/tree/5dba9b3d01a35ac731b60fac3659eb9342b288ba/data/industry/ohm) |
| `historical-roads/` | 3,540 road and path packs | [Roads](roads/) | [Road import](https://github.com/adsouza/time-fly/tree/5dba9b3d01a35ac731b60fac3659eb9342b288ba/data/roads/historical) |
| `ohm-political/` | 446 caption tiles and the globe overview | [Political geography](political/) | [Political map import](https://github.com/adsouza/time-fly/tree/5dba9b3d01a35ac731b60fac3659eb9342b288ba/data/culture/political) |

Three imports are single tables, listed with the other [world tables](../../tables/). Their source ledgers are here: [settlements](settlements/) ([import notes](https://github.com/adsouza/time-fly/tree/main/data/culture/sites)), [waterways](waterways/) ([import notes](https://github.com/adsouza/time-fly/tree/main/data/hydrology/ohm)) and [land use](landuse/) ([import notes](https://github.com/adsouza/time-fly/tree/main/data/landuse/ohm)). The member credits and audits stay with the import notes.

## Today's districts

`today-districts/` holds 347 packs of present-day districts, and the states and provinces above them, for the caption lines whose place has no local division in OpenHistoricalMap. Pack N is the Nth 10° cell of the [index](districts/index.json); the [audit](districts/audit.json) counts the divisions. This is a separate derived database under the [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), from the [Overture Maps Foundation divisions theme](https://docs.overturemaps.org/attribution/#divisions), release 2026-12-16.0: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) (ODbL 1.0), [geoBoundaries](https://www.geoboundaries.org/) and Esri Community Maps contributors (both [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The bake keeps English or Latin names, simplifies borders by about 500 m and cuts the polygons by cell.

The [pack manifest](packs.json) lists byte lengths and SHA-256 digests relative to the repository root. The three [polygon source files](political-inputs.json) under `political/` are used to bake and test the political map. The game needs only the rendered survey packs.
