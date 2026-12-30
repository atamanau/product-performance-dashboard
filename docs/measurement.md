# How to read the booking measures

## Start with the ticket, not the extra

Suppose 100 checkouts resulted in a paid ticket. Only 40 of those passengers could book a bicycle space and eight did. Bicycle spaces were available on 40% of paid tickets. Among eligible tickets, 20% included one. Across all paid tickets, the figure was 8%.

If availability drops to 20% while the eligible purchase rate stays at 20%, only 4% of tickets will include a bicycle space. The headline rate has halved without a change in the purchase rate among eligible tickets. These numbers illustrate the calculation, not the dashboard results.

## Commercial measures

Each checkout covers one passenger on one departure and results in at most one ticket. Only confirmed payments count as sales. Commercial measures use booking records, including purchases with no website events.

| Measure | Definition |
| --- | --- |
| Paid tickets | Distinct checkouts with a confirmed ticket payment. |
| Tickets with extras | Distinct paid tickets with at least one purchased extra in the selected set. |
| Attach rate | Tickets with extras divided by all paid tickets. |
| Availability | Distinct paid tickets eligible for at least one selected extra divided by all paid tickets. |
| Purchase rate among eligible tickets | Tickets with extras divided by eligible paid tickets for the same selection. |
| Extra revenue | Sum of prices actually paid for the selected extras. Excludes base fares. |
| Extra revenue per ticket | Extra revenue divided by all paid tickets, including tickets without an extra. |

Selecting an extra changes which offers and purchases count. It doesn't remove passengers who were never eligible from the all-ticket denominator. Date, market, device and fare filters apply to both numerator and denominator.

A ticket with a second bag and extra legroom counts once in the total for tickets with extras, once in each service row and twice in units sold. Its two prices both contribute to revenue. The total attach rate isn't the sum or average of the service rates. With the same filters, availability multiplied by the eligible purchase rate must equal the attach rate whenever both rates are defined.

## Website behaviour

The journey starts before payment. Excluding abandoned checkouts would make it impossible to see how often a passenger selected an extra but never paid for the ticket.

The unit here is an **eligible checkout and service pair**. A passenger eligible for three services contributes three opportunities. These measures describe opportunities, not distinct travellers.

| Measure | Definition |
| --- | --- |
| Tracking coverage | Eligible pairs on checkouts with website tracking available, divided by all eligible pairs. |
| Display rate | Pairs with a recorded impression divided by eligible pairs with tracking available. |
| Selection rate | Pairs with a recorded selection after an impression divided by pairs with an impression. |
| Purchase after selection | Purchased pairs with a recorded selection after an impression divided by pairs with that recorded sequence. |
| Purchases outside the tracked funnel | All purchased pairs minus purchases with the recorded sequence. |

A selection without a recorded impression stays out of the ordered funnel. A paid extra without either event still contributes to sales. A recorded selection that didn't lead to purchase can mean the passenger removed the extra or didn't finish checkout. Neither is automatically a payment failure.

## Comparisons

Report by the UTC date the checkout began, not the travel date. Compare the same calendar months in 2024 and 2025. Rates use totals over the selected period, not averages of daily percentages. Rate changes are in percentage points. Revenue and ticket growth use relative change against the earlier period. A missing or zero denominator gives a blank, not zero.

The data covers web checkout only. It doesn't include refunds, operating costs, repeat traveller identity or purchases after booking. Revenue isn't profit and a difference between markets doesn't establish a price effect.
