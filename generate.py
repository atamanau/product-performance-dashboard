"""Generate synthetic checkouts, eligible services and web events for a coach operator."""

import argparse
import csv
from datetime import datetime, timedelta, timezone
from math import cos, pi
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory


START = datetime(2024, 1, 1, tzinfo=timezone.utc)
END = datetime(2026, 1, 1, tzinfo=timezone.utc)
MARKETS = ("DE", "ES", "FR", "IT", "NL", "PT")


def generate(folder, seed):
    demand = Random(seed)
    booking = Random(seed + 1)
    tracking = Random(seed + 2)
    checkout_id = 0
    with ((folder / "checkouts.csv").open("w", encoding="utf-8", newline="") as checkouts,
          (folder / "offers.csv").open("w", encoding="utf-8", newline="") as offers,
          (folder / "events.csv").open("w", encoding="utf-8", newline="") as events):
        tickets, extras, log = (csv.writer(f) for f in (checkouts, offers, events))
        tickets.writerow(["checkout_id", "started_at", "market", "device", "fare", "tracking_available", "paid_at"])
        extras.writerow(["checkout_id", "service", "price_cents", "purchased"])
        log.writerow(["checkout_id", "service", "event_time", "event_name"])
        for day in range((END - START).days):
            date = START + timedelta(days=day)
            summer = (1 + cos((date.month - 7) * pi / 6)) / 2
            volume = 145 + 75 * summer + 25 * (date.weekday() in (4, 6)) + 22 * (date.year == 2025)
            for _ in range(round(demand.gauss(volume, 14))):
                checkout_id += 1
                start = date + timedelta(seconds=demand.randrange(86400))
                market = demand.choices(MARKETS, weights=(24, 20, 19, 16, 12, 9))[0]
                mobile = demand.random() < (.57 + .06 * (date.year == 2025) + .07 * (market in ("ES", "PT")))
                device = "Mobile" if mobile else "Desktop"
                bundled = date.year == 2025 and market in ("DE", "FR", "IT")
                fare = demand.choices(("Basic", "Standard", "Plus"),
                                      weights=(42, 37, 21) if bundled else (58, 30, 12))[0]
                paid = booking.random() < .78 - .09 * mobile + .04 * (fare == "Plus")
                paid_at = start + timedelta(seconds=booking.randint(150, 900)) if paid else None
                coverage = .88 - .06 * mobile
                if mobile and market in ("ES", "PT") and date >= datetime(2025, 5, 1, tzinfo=timezone.utc):
                    coverage -= .19
                tracked = tracking.random() < coverage
                tickets.writerow([checkout_id, start.isoformat(), market, device, fare, int(tracked),
                                  paid_at.isoformat() if paid else None])

                rack = .58 if market in ("NL", "DE") else .32
                if date.year == 2025 and market in ("NL", "DE"):
                    rack -= .17
                # Eligibility is a booking rule. Visibility and tracking are separate steps.
                options = [
                    ("Extra legroom", booking.random() < .77 - .13 * summer, 650, .94, .19),
                    ("Second bag", fare != "Plus" and booking.random() < .93, 900, .83, .16 + .09 * summer),
                    ("Flexible ticket", fare == "Basic", 450, .79, .21),
                    ("Bicycle space", booking.random() < rack, 1200, .68, .07 + .14 * summer),
                ]
                for position, (service, eligible, price, visibility, interest) in enumerate(options):
                    if not eligible:
                        continue
                    visible = booking.random() < visibility - .035 * position * mobile
                    selected = visible and booking.random() < interest
                    purchased = selected and paid and booking.random() < .93
                    extras.writerow([checkout_id, service, price, int(purchased)])
                    if tracked and visible:
                        viewed_at = start + timedelta(seconds=position * 10 + tracking.randint(1, 8))
                        if tracking.random() >= .016:
                            log.writerow([checkout_id, service, viewed_at.isoformat(), "impression"])
                        if selected and tracking.random() >= .022:
                            clicked_at = viewed_at + timedelta(seconds=tracking.randint(2, 55))
                            log.writerow([checkout_id, service, clicked_at.isoformat(), "selection"])
    print(f"Generated {checkout_id:,} checkouts")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=31704)
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "data" / "source")
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Output directory already exists. Choose a new path with --output.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.output.parent) as tmp:
        folder = Path(tmp) / "source"
        folder.mkdir()
        generate(folder, args.seed)
        folder.rename(args.output)
