# Reproduce the booking data

From the repository root, run the [generator](../generate.py) with Python 3.12. It uses the standard library and doesn't need an account, external dataset or database connection.

```powershell
python .\generate.py
```

The default output is `data/source`. The files are UTF-8 CSVs with headers, commas as separators and empty fields for missing values. The generator won't replace an existing directory. To check reproducibility, run `python .\generate.py --output .\data\repeat`. The default seed is `31704`. A different `--seed` produces a different sample.

## Totals to check after import

The default sample contains 146,674 checkouts, 351,920 eligible offers and 275,123 recorded events. Across both years, with no filters applied:

| Measure | Expected total |
| --- | ---: |
| Paid tickets | 107,010 |
| Paid tickets eligible for at least one extra | 103,373 |
| Paid tickets with at least one extra | 32,977 |
| Units of extras sold | 37,608 |
| Extra revenue | EUR 280,852.50 |

Two differences are worth checking. The 3,637 paid tickets with no eligible offer still belong in the attach rate denominator. The 37,608 units came from 32,977 tickets because some passengers bought several extras. Summing the individual service counts won't give the number of tickets with extras.

## What each file represents

`checkouts.csv` has one row for each visit that reached the extras step, even if nothing was available or the passenger didn't pay.

| Field | Meaning |
| --- | --- |
| `checkout_id` | Unique checkout identifier. Not a customer ID. |
| `started_at` | UTC timestamp when the passenger reached the extras step. |
| `market` | Booking site: DE, ES, FR, IT, NL or PT. Not the passenger's nationality. |
| `device` | Mobile or desktop browser. |
| `fare` | Basic, Standard or Plus. Standard includes flexibility. Plus also includes a second bag. |
| `tracking_available` | 1 if the checkout could send website events, 0 otherwise. Booking records are available in either case. |
| `paid_at` | UTC confirmation time. Blank if the ticket wasn't purchased. |

`offers.csv` has one row for each checkout and service that could be sold separately. An eligible offer doesn't necessarily appear on screen. If a fare already includes a service, it isn't an opportunity to sell that service.

| Field | Meaning |
| --- | --- |
| `checkout_id`, `service` | Unique pair. Service is `Extra legroom`, `Second bag`, `Flexible ticket` or `Bicycle space`. |
| `price_cents` | Quoted price in euro cents. The amount paid equals this price only when `purchased` is 1. |
| `purchased` | 1 if the confirmed booking includes the extra, 0 otherwise. |

`events.csv` contains recorded website interactions. Each checkout and service pair has at most one recorded impression and one recorded selection. The log can be incomplete, so it's not the source of truth for purchases.

| Field | Meaning |
| --- | --- |
| `checkout_id`, `service` | Identifies the eligible offer. |
| `event_time` | UTC timestamp. Use this to check that a selection followed the display. |
| `event_name` | `impression` when the offer became visible, `selection` when the passenger added it. |

## Why separate the files?

A direct join from offers to events can turn a single paid bag into two sales if both its display and selection were recorded. Aggregate events to one row per checkout and service before joining. Keep the checkout population separate so that an inner join doesn't remove tickets without eligible offers.

## Prepare the Power BI model

After generating the source files, run these commands from the repository root with the same Python 3.12 environment:

```powershell
python -m pip install -r requirements.txt
python .\prepare.py
```

The [preparation script](../prepare.py) runs the [SQL transformations](../prepare.sql) in DuckDB. It checks checkout and offer keys, reconciles revenue in cents, and rejects purchases on unpaid tickets. It writes two CSVs to `data/model`:

| Import | Grain | Why it stays separate |
| --- | --- | --- |
| `bookings.csv` | One row per checkout, including unpaid visits | All paid tickets count towards the attach rate denominator, including those without an eligible extra. |
| `opportunities.csv` | One row per eligible checkout and service | A single row holds the amount sold and the recorded display and selection flags. Missing website events don't remove a sale. |

The script also generates the local `DataFolder` parameter in `powerbi/Travel Extras.SemanticModel/definition/expressions.tmdl`. Run it before loading the model and again if the folder moves. The parameter contains a machine-specific path, so it isn't tracked in Git.

## Open the report

After preparation, open [Travel Extras.pbip](<../powerbi/Travel Extras.pbip>) in Power BI Desktop and select **Home > Refresh**. The report opens on 2025. With all other filters cleared, Sales overview should show 56,467 paid tickets and EUR 142,431 in extra revenue. The import totals above cover both years.

The six slicers carry across Sales overview, Availability and purchase, and Checkout funnel. In Desktop, **Ctrl+click Reset filters** to restore 2025 and clear the other selections without leaving the current page. Hover over a KPI card's **?** icon for its definition. PY means the same months in the previous year. The sample starts in 2024, so prior-year comparisons are blank for that year.

### Filter behaviour

The [relationships](<../powerbi/Travel Extras.SemanticModel/definition/relationships.tmdl>) filter from Calendar to Checkouts and from Checkouts and Services to Offers. Selecting a service doesn't filter Checkouts back through Offers. The [DAX measures](<../powerbi/Travel Extras.SemanticModel/definition/tables/Metrics.tmdl>) therefore answer two different questions with the same purchase count.

For example, in 2025 passengers bought 1,703 bicycle spaces. That's 3.02% of all 56,467 paid tickets, but 8.55% of the 19,909 tickets eligible for a bicycle space. Filtering to Flexible ticket and Plus gives zero purchases and no eligible tickets. The attach rate is zero, while the eligible purchase rate is blank.

The funnel uses checkout-service pairs, including unpaid visits. Its stage list is disconnected from the booking tables so that selecting a stage chooses a measure rather than filtering the population. In 2025, 15,033 tracked purchases plus 3,995 purchases outside the recorded sequence reconcile to 19,028 units sold.

## Scope of the simulation

The sample spans January 2024 to December 2025. It varies demand by season, market and day of the week. Fare mix, capacity, device and tracking coverage can change independently. Passengers can see an offer without selecting it, remove a selection or leave before payment. The [measurement notes](measurement.md) explain which records belong in each rate.

These are independent assumptions for a fictional operator, not estimates of real travel behaviour. Each service can be purchased once per checkout. The data doesn't model quantities, exchanges or returns.
