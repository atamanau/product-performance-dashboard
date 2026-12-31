# Travel Extras | Power BI performance dashboard

A fictional European coach operator sold **11.7% more tickets** in 2025, but revenue from extras grew by only **2.9%**. The first page shows where the two figures diverged. The other two help a product manager decide whether to look at capacity, the offer itself or the tracking.

[Download the report](<powerbi/Travel Extras.pbix>) · [Open the project locally](powerbi/README.md#refresh-locally) · [Read the business analysis](docs/findings.md) · [Run a monthly review](docs/monthly-review.md)

![Sales overview for 2025. The operator sold 56,467 tickets and earned EUR 142,431 from extras, or EUR 2.52 per paid ticket.](figures/sales-overview.png)

## Explore the report

These are exports from Power BI Desktop with 2025 selected. The [interactive report](<powerbi/Travel Extras.pbip>) shares six filters across the three pages. On a new machine, [prepare the local files](powerbi/README.md#refresh-locally) before opening it.

<details>
<summary>02 · Availability and purchase | Did fewer passengers have the option to buy?</summary>

![Availability, eligible purchase rate and attach rate by service. The share of tickets eligible for a separate flexibility purchase fell by 9.99 percentage points.](figures/availability.png)

Select **Flexible ticket**, then **Plus**. The attach rate is zero, but the eligible purchase rate is blank. Flexibility is already included in Plus, so nobody on that fare could buy it separately. A zero purchase rate would imply that passengers turned down an offer.

</details>

<details>
<summary>03 · Checkout funnel | Why do recorded purchases differ from sales?</summary>

![Checkout funnel. Of 19,028 paid extras, 15,033 had a complete display and selection sequence and 3,995 did not.](figures/checkout-funnel.png)

Select **Mobile**, then **ES** and **PT**. Tracking coverage fell from 82.08% in April to 62.12% in May. The sales figures still include paid bookings without web events. I'd use those figures for the commercial review and investigate the tracking break separately.

</details>

## What happens during checkout?

The operator sells four extras. A passenger can select several, remove one before payment or leave without buying a ticket. The booking system records what was paid for. Website events tell us which offers were displayed and selected, but those events aren't always available.

| Extra | When it can be sold separately |
| --- | --- |
| Extra legroom | A suitable seat is still available. |
| Second bag | The fare includes only one bag and the coach has luggage capacity. |
| Flexible ticket | The passenger chose a fare that doesn't already allow changes. |
| Bicycle space | The coach has a rack with a free space. |

## How the model keeps ticket counts intact

One ticket can include several extras. The [SQL preparation](prepare.sql) reduces the event log to one sequence per checkout and service before joining it to the offers. Otherwise, recording both a display and a selection could double the revenue for a single bag.

In Power BI, selecting Bicycle space filters the offers, not the checkout table. The [DAX measures](<powerbi/Travel Extras.SemanticModel/definition/tables/Metrics.tmdl>) can therefore show both the share of all tickets with a bicycle space and the purchase rate among tickets where one was available.

The [measurement notes](docs/measurement.md) define the denominators. The [data guide](docs/data.md) includes the expected import totals and a guide to the source files.

The report's logic is in the [SQL preparation](prepare.sql) and the [DAX measures](<powerbi/Travel Extras.SemanticModel/definition/tables/Metrics.tmdl>). The Python generates the fictional bookings and runs the SQL preparation locally to create the two files Power BI imports.

## About this case study

In my work with product teams, I've defined KPIs, prepared reporting tables in SQL and built Power BI dashboards and their semantic models. One question that comes up when comparing products is who actually had the option to use each one.

I used that question as the starting point for this case study. The coach operator, booking rules and results are fictional. I used AI assistance to generate the data, build the report and prepare the analysis. No employer code or customer records are included.
