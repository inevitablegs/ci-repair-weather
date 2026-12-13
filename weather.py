"""Weather report: summarises temperature readings per station."""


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
