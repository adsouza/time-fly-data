# World tables

[Time Fly](https://github.com/adsouza/time-fly) loads these 20 baked tables before play starts. Each keeps the path it has under `data/` in the game, which ignores its own copies in Git. The game's [`data/tables/`](https://github.com/adsouza/time-fly/tree/main/data/tables) pins the size and SHA-256 of each one, at a commit of this repository. Keep pinned commits reachable: a published build downloads its own version from here when the deployed game has moved on.

To update a table, bake it in a checkout of the game and follow [Publishing a new bake](https://github.com/adsouza/time-fly/tree/main/data/tables#publishing-a-new-bake).

## Contents, credits and terms

Each table is a separate derived database. The game's [dataset catalogue](https://github.com/adsouza/time-fly/blob/main/data/README.md#dataset-catalogue) describes each source and bake in full.

| Files | Source | Terms |
| --- | --- | --- |
| [`hydrology/harbours.bin`](hydrology/harbours.bin), [`hydrology/islands.bin`](hydrology/islands.bin), [`terrain/shore_ground.bin`](terrain/shore_ground.bin) | © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), via the [Overture Maps](https://docs.overturemaps.org/attribution/) base theme, release 2026-11-18.0 | [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) |
| [`buildings/modern/`](buildings/modern/): parking and pitches, cemeteries, building uses, playgrounds | © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), via the [Overture Maps](https://docs.overturemaps.org/attribution/) themes named in the [import notes](https://github.com/adsouza/time-fly/tree/main/data/buildings/modern) | [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) and the terms in those notes |
| [`hydrology/rivers_hybrid.json`](hydrology/rivers_hybrid.json) | [HydroRIVERS v1](https://www.hydrosheds.org/products/hydrorivers) (Lehner & Grill 2013) with curated courses; see the [hybrid bake](https://github.com/adsouza/time-fly/tree/main/tools/bakers/hybrid) | HydroSHEDS attribution terms |
| [`hydrology/coast_mask.bin`](hydrology/coast_mask.bin) | [Natural Earth](https://www.naturalearthdata.com/) 1:10m land 5.1.1 | Public domain |
| [`terrain/fine_relief.bin`](terrain/fine_relief.bin) | [Copernicus DEM GLO-30](https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model), produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved | Copernicus DEM licence: free use with that attribution |
| [`vegetation/forests.bin`](vegetation/forests.bin) | © ESA Climate Change Initiative - Land Cover led by UCLouvain (2017); Harper et al. 2023, [doi:10.5285/26a0f46c95ee4c29b5c650b129aab788](https://doi.org/10.5285/26a0f46c95ee4c29b5c650b129aab788) | Free for educational and scientific use with that credit |
| [`vegetation/tree_heights.bin`](vegetation/tree_heights.bin) | © Meta and World Resources Institute; Tolan et al. 2024, [doi:10.1016/j.rse.2023.113888](https://doi.org/10.1016/j.rse.2023.113888) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| [`vegetation/mangroves.bin`](vegetation/mangroves.bin) | [ESA WorldCover](https://esa-worldcover.org) 2021 v200, Zanaga et al. 2022, [doi:10.5281/zenodo.7254221](https://doi.org/10.5281/zenodo.7254221), via Overture Maps | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| `culture/cities/ghsl_E*.bin` in [`culture/cities/`](culture/cities/) | European Commission, Joint Research Centre: [GHS-BUILT-S R2023A](https://human-settlement.emergency.copernicus.eu/ghs_buS2023.php), Pesaresi & Politis 2023 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| [`culture/sites/pleiades.json`](culture/sites/pleiades.json) | [Pleiades](https://pleiades.stoa.org/credits) v4.1 creators and contributors | [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) |
| [`culture/sites/ohm.json.zst`](culture/sites/ohm.json.zst), [`hydrology/ohm/waterways.bin`](hydrology/ohm/waterways.bin), [`landuse/ohm/polygons.bin`](landuse/ohm/polygons.bin) | [OpenHistoricalMap contributors](https://www.openhistoricalmap.org/copyright). The ledgers under [`sources/historical/`](../sources/historical/) keep the source and terms of each feature | CC0 by default; feature-specific CC BY, CC BY-SA, ODbL and dl-de/by-2-0 terms apply |
