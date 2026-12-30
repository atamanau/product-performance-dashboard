"""Prepare the two Power BI imports and set the local folder parameter."""

from pathlib import Path

import duckdb


ROOT = Path(__file__).resolve().parent
MODEL = ROOT / "powerbi" / "Travel Extras.SemanticModel" / "definition"
OUTPUT = ROOT / "data" / "model"


def prepare(db):
    db.execute("SET TimeZone='UTC'")
    for name in ("checkouts", "offers", "events"):
        db.read_csv(str(ROOT / "data" / "source" / f"{name}.csv"), header=True).create_view(name)
    db.execute((ROOT / "prepare.sql").read_text(encoding="utf-8"))
    counts = db.execute("""
        SELECT (SELECT count(*) FROM bookings), (SELECT count(DISTINCT checkout_id) FROM bookings),
               (SELECT count(*) FROM offers), count(*), count(DISTINCT (checkout_id, service)),
               (SELECT sum(price_cents*purchased) FROM offers), sum(revenue_cents)
        FROM opportunities
    """).fetchall()[0]
    if counts[0] != counts[1] or not counts[2] == counts[3] == counts[4] or counts[5] != counts[6]:
        raise ValueError("Duplicate keys, missing offers or a revenue mismatch after the join")
    invalid = db.execute("""
        SELECT count(*) FROM opportunities JOIN bookings USING(checkout_id)
        WHERE selected > shown OR shown > tracked OR purchased > paid
    """).fetchall()[0][0]
    if invalid:
        raise ValueError(f"{invalid} inconsistent event sequences or unpaid purchases")
    print(f"{counts[0]:,} checkouts; {counts[3]:,} offers; EUR {counts[6]/100:,.2f} in extras")


if __name__ == "__main__":
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with duckdb.connect() as connection:
        prepare(connection)
        for table in ("bookings", "opportunities"):
            connection.table(table).write_csv(str(OUTPUT / f"{table}.csv"), header=True)

    # Keep machine-specific paths out of the shareable model definition.
    path = str(OUTPUT).replace('"', '""').replace('#(', '#(#)(')
    (MODEL / "expressions.tmdl").write_text(
        f'expression DataFolder = "{path}" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]\n'
        '\tlineageTag: cce47b7c-dce1-4af2-97e7-275ed8d45e67\n',
        encoding="utf-8",
    )
