"""Append the end-of-2018 Maputo observation to the dated OSM survey."""

import argparse
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from bake_osm_history import _buildings, _roads, _ledger
from select_dated_osm import STREETS, PATHS, _members, _token, loads, dumps

SHA256 = "16361fe3f32d483d87df307ced2dc9adcd7f07ddaca61354d9442026d237d718"
BOX = "32.520,-25.999,32.598,-25.927"
# Two footprints already dated in the worldwide database.
DATED = {1027876481, 1027876501}
# Both directions of the custom suspended deck and its viaducts.
MODEL = {378386159, 529725302}
FIRST = {"buildings": 2625, "roads": 1164}


def select(path, tmp):
    city = tmp / "city.osm.pbf"
    subprocess.run(["osmium", "extract", "--bbox", BOX, path, "-o", city], check=True)
    last = subprocess.check_output(
        ["osmium", "fileinfo", "-e", "-g", "data.timestamp.last", city], text=True
    ).strip()
    if not last.startswith("2018-"):
        raise ValueError(last)
    parents, outers = _members(city)
    cmd = [
        "osmium",
        "export",
        "-i",
        "sparse_mem_array",
        "-a",
        "type,id",
        "-f",
        "geojsonseq",
        city,
    ]
    with (
        subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc,
        _ledger(tmp / "buildings.zst") as buildings,
        _ledger(tmp / "roads.zst") as roads,
    ):
        for line in proc.stdout:
            f = loads(line[1:])
            g, t = f["geometry"], f["properties"]
            typ, i = t["@type"][0], t["@id"]
            key = _token(typ, i)
            if g["type"] == "LineString":
                if (
                    typ != "w"
                    or t.get("highway") not in STREETS | PATHS
                    or t.get("area") == "yes"
                    or i in MODEL
                ):
                    continue
                dest = roads
            elif g["type"] in ("Polygon", "MultiPolygon"):
                if typ == "w" and i in parents:
                    t = parents[i] | t
                if t.get("building", "no") == "no" or key in DATED:
                    continue
                dest = buildings
            else:
                continue
            p = g["coordinates"]
            while isinstance(p[0], list):
                p = p[0]
            if not (32.525 <= p[0] <= 32.591 and -25.998 <= p[1] <= -25.942):
                continue
            members = outers.get(i, []) if typ == "r" else []
            dest.write(dumps(["Maputo", key, [2018, 2019], t, g, members]) + b"\n")
        if proc.wait():
            raise RuntimeError("osmium export failed")
    return last


def bake(path, root):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA256:
        raise ValueError("Wrong Mozambique snapshot")
    with TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        last = select(path, tmp)
        audit = {"last_edit": last, "sha256": SHA256, "bbox": BOX}
        for layer, ext, make in [
            ("roads", "rds", _roads),
            ("buildings", "ohb", _buildings),
        ]:
            assets = tmp / layer
            assets.mkdir()
            out = root / "sources" / "maputo-2018" / layer
            out.mkdir(parents=True, exist_ok=True)
            stats = make(tmp / (layer + ".zst"), out, assets, ":memory:", io.BytesIO())
            bounds = loads((out / "index.json").read_bytes())
            start = FIRST[layer]
            idx = root / "sources" / layer / "index.json"
            old = loads(idx.read_bytes())
            assert len(old) == start or old[start:] == bounds
            idx.write_bytes(dumps(old[:start] + bounds) + b"\n")
            target = root / ("osm-" + layer)
            target.mkdir(exist_ok=True)
            for j, b in enumerate(bounds):
                assert b[4:] == [2018, 2019]
                shutil.copyfile(assets / f"{j}.{ext}", target / f"{j + start}.{ext}")
            audit[layer] = dict(stats, first=start, packs=len(bounds))
        s = json.dumps(audit, indent=2, sort_keys=True) + "\n"
        (root / "sources" / "maputo-2018" / "audit.json").write_text(s)
        print(s)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("planet", type=Path)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    bake(args.planet, args.root)
