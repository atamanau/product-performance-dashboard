# Why did extra revenue grow more slowly than ticket sales?

The operator sold 5,924 more tickets in 2025, but earned only EUR 4,009.50 more from extras. Extra revenue per ticket fell from **EUR 2.74 to EUR 2.52**, a decrease of 7.9%.

I'd check the fare mix and bicycle capacity before changing prices. I'd also investigate mobile tracking in Spain and Portugal. The website funnel and the booking records give different answers to a basic question: did passengers buy more extras?

## Sales overview

| Measure | 2024 | 2025 | Change |
| --- | ---: | ---: | ---: |
| Paid tickets | 50,543 | 56,467 | +11.7% |
| Tickets with at least one extra | 16,204 | 16,773 | +3.5% |
| Share of tickets with an extra | 32.06% | 29.70% | -2.36 pp |
| Extras sold | 18,580 | 19,028 | +2.4% |
| Extra revenue | EUR 138,421.50 | EUR 142,431.00 | +2.9% |

The operator sold 569 more tickets with extras, but ticket sales grew faster. The distinction between tickets and units matters here. A passenger buying a second bag and extra legroom adds two units to sales but only one ticket to the attach rate numerator.

Extra legroom brought in an additional EUR 4,836 and second bags another EUR 2,961. Flexible tickets and bicycle spaces went the other way, down EUR 2,227.50 and EUR 1,560 respectively. Together those four changes reconcile to the revenue increase.

## Availability and purchase

**Flexible tickets.** Only Basic passengers can buy flexibility separately. Standard and Plus already include it. The share of paid tickets on Basic fell from 57.73% to 47.74%. Among passengers who could buy flexibility, the purchase rate fell much less, from 14.87% to 14.26%.

| Flexible ticket calculation | Share of all paid tickets |
| --- | ---: |
| 2024: 4,340 purchases / 50,543 tickets | 8.59% |
| 2025 fare mix at the 2024 eligible purchase rate | 7.10% |
| 2025: 3,845 purchases / 56,467 tickets | 6.81% |

I multiplied the 2025 Basic share by the unrounded 2024 purchase rate among Basic passengers. With that ordering, the change in fare mix accounts for 1.49 percentage points of the 1.78 point drop. The remaining 0.29 points come from the lower purchase rate among eligible passengers.

The report excludes base fares. We can't tell whether the operator lost money overall when more passengers bought fares that included flexibility. I'd ask for fare revenue and margins before recommending a discount.

**Bicycle spaces.** On the second page, select Bicycle space and compare Germany and the Netherlands together with the other markets. In those two markets, paid tickets rose from 18,232 to 20,395, but eligible tickets fell from 10,529 to 8,417. Availability fell from 57.75% to 41.27%. The purchase rate among eligible passengers barely moved, from 8.78% to 8.67%.

Those markets sold 194 fewer spaces, while the other four sold 64 more. The data doesn't distinguish a coach without a rack from one with a full rack. I'd check capacity by departure and when the last space sold before adding more vehicles or changing the offer.

## Checkout funnel

The booking system recorded **448 more paid extras**. The website recorded **105 fewer purchases** with both a display and a subsequent selection. Both counts are correct.

| Purchased extras | 2024 | 2025 | Change |
| --- | ---: | ---: | ---: |
| Recorded display followed by selection | 15,138 | 15,033 | -105 |
| Outside that sequence | 3,442 | 3,995 | +553 |
| All paid extras | 18,580 | 19,028 | +448 |

Of the 3,995 purchases outside the 2025 funnel, 3,423 came from checkouts where tracking was unavailable. The other 572 came from trackable checkouts without a complete sequence. These are paid extras, not abandoned sales.

On the third page, select Mobile, ES and PT. Across those two markets, tracking coverage fell from 82.08% in April 2025 to 62.12% in May. For the full year, mobile purchases outside the funnel increased from 639 to 1,358. That's 719 more, partly offset by 166 fewer elsewhere.

I'd check what changed in May for those mobile sites, starting with tracking availability and the order in which events are recorded. The data doesn't identify the cause. Until that's clear, I'd use booking records to report sales and the tracked funnel to investigate behaviour only where coverage is comparable. The [monthly review guide](../powerbi/README.md#monthly-performance-review) sets out how the team could handle this type of discrepancy.

## How to check the figures

The [Power BI report](<../powerbi/Travel Extras.pbip>) opens on 2025. Reset the filters between examples and switch the year to 2024 to see the earlier counts. The comparison uses all months unless stated otherwise. Changes are calculated before rounding; pp means percentage points.

The [prepared offers](../prepare.sql) retain one row per eligible checkout and service. For the additional split of purchases outside the funnel, count rows with `purchased = 1` and `selected = 0`, grouped by `tracked`. The booking and event data are synthetic. The [measurement notes](measurement.md) explain the different denominators and what the report excludes.
