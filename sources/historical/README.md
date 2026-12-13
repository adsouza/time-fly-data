# OpenHistoricalMap surveys

Geometry, historical names and metadata courtesy of [OpenHistoricalMap contributors](https://www.openhistoricalmap.org/). The default dedication is CC0. The source ledgers preserve individual licence and attribution tags, including CC BY, CC BY-SA, ODbL and Datenlizenz Deutschland where applicable. See the linked import notes for sources, exclusions, date rules and reproduction commands.

| Game directory | Contents | Indexes and source records | Import notes |
| --- | --- | --- | --- |
| `ohm-buildings/` | 346 building packs | [Buildings](buildings/) | [Building import](https://github.com/adsouza/time-fly/tree/5dba9b3d01a35ac731b60fac3659eb9342b288ba/data/landmarks/ohm) |
| `ohm-industry/` | 46 industrial and waterfront packs | [Industry](industry/) | [Industry import](https://github.com/adsouza/time-fly/tree/5dba9b3d01a35ac731b60fac3659eb9342b288ba/data/industry/ohm) |
| `historical-roads/` | 3,540 road and path packs | [Roads](roads/) | [Road import](https://github.com/adsouza/time-fly/tree/5dba9b3d01a35ac731b60fac3659eb9342b288ba/data/roads/historical) |
| `ohm-political/` | 446 caption tiles and the globe overview | [Political geography](political/) | [Political map import](https://github.com/adsouza/time-fly/tree/5dba9b3d01a35ac731b60fac3659eb9342b288ba/data/culture/political) |

The [pack manifest](packs.json) lists byte lengths and SHA-256 digests relative to the repository root. The three [polygon source files](political-inputs.json) under `political/` are used to bake and test the political map. The game needs only the rendered survey packs.
