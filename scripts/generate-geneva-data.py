"""Génère les sources déterministes du TP Genève dans sandbox-livraison/data."""

import csv
import json
from datetime import datetime, timedelta
from pathlib import Path
from random import Random
from zoneinfo import ZoneInfo


DATA_DIR = Path(__file__).resolve().parents[1] / "sandbox-livraison" / "data"
TIME_ZONE = ZoneInfo("Europe/Zurich")
START = datetime(2026, 9, 1, 6, tzinfo=TIME_ZONE)
OBSERVED_AT = datetime(2026, 12, 10, 12, tzinfo=TIME_ZONE)
DELIVERY_COUNT = 80_000


def write_csv(name: str, rows: list[dict[str, str]]) -> None:
    with (DATA_DIR / name).open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def generate() -> None:
    rng = Random(20261210)
    municipalities = (
        "Genève", "Carouge", "Lancy", "Meyrin", "Vernier", "Onex", "Thônex",
        "Le Grand-Saconnex", "Chêne-Bourg", "Bernex", "Plan-les-Ouates", "Versoix",
    )
    zones = [{"zone_id": f"Z{i:02d}", "municipality": municipality}
             for i, municipality in enumerate(municipalities, 1)]
    routes = [
        {"route_id": f"T{i:02d}", "depot": depot, "vehicle": vehicle}
        for i, (depot, vehicle) in enumerate(
            ((depot, vehicle) for depot in ("Carouge", "Satigny")
             for vehicle in ("Van", "Electric van", "Cargo bike") for _ in range(4)),
            1,
        )
    ]
    no_tracking = set(rng.sample(range(DELIVERY_COUNT), 60))
    deliveries = []
    events = []

    for i in range(DELIVERY_COUNT):
        delivery_id = f"L{i + 1:06d}"
        zone_index = rng.choices(range(len(zones)), weights=[20, 12, 11, 10, 10, 8, 6, 6, 5, 5, 4, 3])[0]
        route_index = 2 * zone_index + rng.randrange(2)
        if i < 1_600:
            shipped_at = OBSERVED_AT - timedelta(minutes=rng.randint(5, 15 * 60))
        else:
            day = START + timedelta(days=rng.randrange((OBSERVED_AT - START).days))
            shipped_at = day + timedelta(minutes=rng.randrange(9 * 60))

        promised_at = shipped_at + timedelta(hours=rng.choice((4, 6, 8, 24)))
        distance = rng.randint(40, 350 + 135 * (zone_index + 1))
        cost = 350 + distance * 2 + rng.randint(0, 390)
        deliveries.append({
            "delivery_id": delivery_id,
            "customer_id": f"C{rng.randint(1, 1_200):04d}",
            "zone_id": zones[zone_index]["zone_id"],
            "route_id": routes[route_index]["route_id"],
            "shipped_at": shipped_at.isoformat(timespec="seconds"),
            "promised_at": promised_at.isoformat(timespec="seconds"),
            "cost_chf": f"{cost / 100:.2f}",
            "distance_km": f"{distance / 100:.2f}",
        })

        if i in no_tracking:
            continue

        steps = [
            (shipped_at, "PICKED_UP"),
            (shipped_at + timedelta(minutes=rng.randint(35, 95)), "OUT_FOR_DELIVERY"),
        ]
        if rng.random() < 0.035:
            steps.append((shipped_at + timedelta(hours=2), "CANCELLED"))
        else:
            delay = rng.randint(-110, 0)
            if rng.random() < 0.09 + 0.018 * zone_index + 0.02 * (route_index % 2):
                delay = rng.randint(10, 210)
                if rng.random() < 0.25:
                    steps.append((promised_at, "DELIVERY_ATTEMPTED"))
            steps.append((promised_at + timedelta(minutes=delay), "DELIVERED"))

        for event_at, status in steps:
            if event_at <= OBSERVED_AT:
                events.append({
                    "event_id": f"E{len(events) + 1:07d}",
                    "delivery_id": delivery_id,
                    "event_at": event_at.isoformat(timespec="seconds"),
                    "status": status,
                })

    # Les défauts occupent des lignes distinctes. Les copies et les versions
    # contradictoires sont ajoutées après génération des données normales.
    delivery_anomalies = (
        ("cost_chf", "unreadable"), ("cost_chf", ""), ("distance_km", "-2.50"),
        ("promised_at", "unknown date"), ("zone_id", "Z99"), ("route_id", "T99"),
        ("customer_id", " "), ("promised_at", "2026-08-31T12:00:00+02:00"),
    )
    selected = rng.sample(range(DELIVERY_COUNT), 480)
    for j, (column, value) in enumerate(delivery_anomalies):
        for i in selected[j * 35:(j + 1) * 35]:
            deliveries[i][column] = value
    deliveries.extend(deliveries[i].copy() for i in selected[280:440])
    for i in selected[440:]:
        changed_cost = float(deliveries[i]["cost_chf"]) + 5
        deliveries.append({**deliveries[i], "cost_chf": f"{changed_cost:.2f}"})

    event_anomalies = (
        ("delivery_id", "L999999"), ("event_at", "unreadable"),
        ("event_at", "2026-08-31T12:00:00+02:00"), ("status", "UNKNOWN"),
    )
    selected = rng.sample(range(len(events)), 320)
    for j, (column, value) in enumerate(event_anomalies):
        for i in selected[j * 30:(j + 1) * 30]:
            events[i][column] = value
    events.extend(events[i].copy() for i in selected[120:280])
    for i in selected[280:]:
        other_status = "DELIVERED" if events[i]["status"] == "CANCELLED" else "CANCELLED"
        events.append({**events[i], "status": other_status})

    rng.shuffle(deliveries)
    rng.shuffle(events)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    write_csv("deliveries.csv", deliveries)
    write_csv("tracking_events.csv", events)
    for name, records in (("zones", zones), ("routes", routes)):
        (DATA_DIR / f"{name}.json").write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(deliveries):,} lignes de livraison et {len(events):,} événements")


if __name__ == "__main__":
    generate()
