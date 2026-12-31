# Monthly performance review

A suggested way to use the [report](../powerbi/README.md) each month. It follows from the [findings](findings.md): sales, eligibility and tracking coverage need different owners and different checks.

I'd start with the last complete month and the same month a year earlier. The report uses the date checkout began, so a promotion that moved from one month to another can change the comparison. Reset the filters before moving to a different question.

| Who needs the answer? | Where to look | What to do with it |
| --- | --- | --- |
| Commercial lead | Sales overview: growth in tickets and extra revenue, then revenue per ticket | If revenue per ticket falls, identify the services behind the change before discussing price. Check base fare margin separately for bundled services. |
| Product manager and operations planner | Availability and purchase: compare availability with purchase rate among eligible tickets | If fewer passengers qualified, check fare rules and departure capacity. If eligibility held up, inspect the offer and the step where people left. |
| Market manager and analyst | Checkout funnel: compare tracking coverage by device and market with the previous year | If coverage changes abruptly, identify the affected dates and devices. Don't rank markets on tracked conversion while their coverage isn't comparable. |

## When the figures disagree

The first check is whether **tracked purchases + purchases outside the funnel = units sold** for the same filters. In 2025, 15,033 + 3,995 = 19,028. That checks the split, not the source. Before circulating a monthly report, the analyst should also reconcile paid tickets and revenue in cents against the independent booking records.

If booking totals disagree, pause the affected commercial figures and check the refresh, join keys and date filters. If sales reconcile but tracking coverage changes, keep the sales figures and flag the affected funnel comparison. In this case, the first follow-up belongs with the mobile tracking team for Spain and Portugal.

I'd keep a short record of each exception: **market and period, decision affected, person following up, evidence needed to close it**. Product and Commercial should agree any change to eligibility rules before Analytics changes the measure. If a fare starts including an extra, record the effective date so that next year's comparison can be explained.
