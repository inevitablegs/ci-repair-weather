"""Weather report: loads station data and summarises temperature readings."""
from pathlib import Path

import yaml

DATA_FILE = Path(__file__).with_name("stations.yaml")


def load_stations(path=DATA_FILE):
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)["stations"]


def c_to_f(celsius):
    return round(celsius * 9 / 5 + 32, 1)


def summary(station):
    readings = station["readings_c"]
    return {
        "id": station["id"],
        "city": station["city"],
        "min_c": min(readings),
        "max_c": max(readings),
        "avg_c": round(sum(readings) / len(readings), 1),
    }


def hottest(stations):
    return max(stations, key=lambda s: max(s["readings_c"]))["city"]
