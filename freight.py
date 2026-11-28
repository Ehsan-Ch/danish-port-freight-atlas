"""Summarize quarterly Statbank freight by full year without imputing missing ports."""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
YEARS = tuple(range(2019, 2026))
GOODS = {"100": "All goods", "970": "Goods in containers", "1002": "Goods transported by ferries"}
TOTAL = "00000"


def read_cube(data):
    dimension = data["dimension"]
    axes = dimension["id"]
    if axes != ["HAVN", "RET", "GODS", "ContentsCode", "Tid"]:
        raise ValueError("Unexpected freight cube axes")
    labels = [sorted(dimension[axis]["category"]["index"],
                     key=dimension[axis]["category"]["index"].get) for axis in axes]
    if [len(axis) for axis in labels] != dimension["size"]:
        raise ValueError("Unexpected category counts")
    entries = list(itertools.product(*labels))
    if len(entries) != len(data["value"]) or labels[1] != ["1184"] or labels[3] != ["SKIB72"]:
        raise ValueError("Unexpected freight cube scope")
    result = {}
    for (port, _, goods, _, quarter), value in zip(entries, data["value"]):
        if value is not None and (type(value) is not int or value < 0):
            raise ValueError(f"Unexpected freight amount: {port} {goods} {quarter}")
        result[(port, goods, quarter)] = value
    return result


def annual(cube, port, goods, year):
    quarters = [cube[(port, goods, f"{year}K{i}")] for i in range(1, 5)]
    return sum(quarters) if all(v is not None for v in quarters) else None


def summarize(cube, ports, goods, year):
    official = annual(cube, TOTAL, goods, year)
    rows = []
    for code, name in ports.items():
        yearly_total = annual(cube, code, "100", year)
        # A zero-filled year in the all-goods series does not establish port coverage.
        value = annual(cube, code, goods, year) if yearly_total is not None and yearly_total > 0 else None
        rows.append({"code": code, "name": name, "value": value})
    reported = sorted((r for r in rows if r["value"] is not None),
                      key=lambda r: (-r["value"], r["code"]))
    named = sum(r["value"] for r in reported)
    return {
        "official": official, "named": named, "complete": len(reported),
        "missing": len(rows)-len(reported),
        "top3": round(100*sum(r["value"] for r in reported[:3])/named, 6) if named else None,
        "rows": reported + [r for r in rows if r["value"] is None],
    }


def experiment():
    data = json.loads((ROOT / "data/freight.json").read_text(encoding="utf-8-sig"))["dataset"]
    cube = read_cube(data)
    port_labels = data["dimension"]["HAVN"]["category"]["label"]
    ports = {code: name for code, name in sorted(port_labels.items()) if code != TOTAL}
    return {
        "goods": GOODS, "years": YEARS, "updated": data["updated"], "ports": ports,
        "series": {goods: {year: summarize(cube, ports, goods, year) for year in YEARS}
                   for goods in GOODS},
    }
