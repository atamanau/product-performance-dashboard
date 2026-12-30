# Travel Extras | Power BI Desktop

Open [Travel Extras.pbip](<Travel Extras.pbip>) in Power BI Desktop. If you're starting from the source files, [prepare the imports](#refresh-locally) first.

The three tabs share the year, month, market, device, fare and service selections. In Desktop, **Ctrl+click Reset filters** to restore 2025 and clear the other selections without changing pages. Hover over a KPI card and then the **?** in its header for the definition.

The monthly charts show the years being compared. PY means the same months in the previous year. The sample starts in 2024, so comparisons with 2023 are blank. Green and red highlight increases and decreases, respectively. The signs still show the direction without colour. Revenue totals are displayed in whole euros, but the calculations use cents.

[Read the business analysis](../docs/findings.md) for the comparison between ticket growth, eligibility and website tracking.

## Monthly performance review

I'd start with the last complete month and the same month a year earlier. The report uses the date checkout began, so a promotion that moved from one month to another can change the comparison. Reset the filters before moving to a different question.

| Who needs the answer? | Where to look | What to do with it |
| --- | --- | --- |
| Commercial lead | Sales overview: growth in tickets and extra revenue, then revenue per ticket | If revenue per ticket falls, identify the services behind the change before discussing price. Check base fare margin separately for bundled services. |
| Product manager and operations planner | Availability and purchase: compare availability with purchase rate among eligible tickets | If fewer passengers qualified, check fare rules and departure capacity. If eligibility held up, inspect the offer and the step where people left. |
| Market manager and analyst | Checkout funnel: compare tracking coverage by device and market with the previous year | If coverage changes abruptly, identify the affected dates and devices. Don't rank markets on tracked conversion while their coverage isn't comparable. |

### When the figures disagree

The first check is whether **tracked purchases + purchases outside the funnel = units sold** for the same filters. In 2025, 15,033 + 3,995 = 19,028. That checks the split, not the source. Before circulating a monthly report, the analyst should also reconcile paid tickets and revenue in cents against the independent booking records.

If booking totals disagree, pause the affected commercial figures and check the refresh, join keys and date filters. If sales reconcile but tracking coverage changes, keep the sales figures and flag the affected funnel comparison. In this case, the first follow-up belongs with the mobile tracking team for Spain and Portugal.

I'd keep a short record of each exception: **market and period, decision affected, person following up, evidence needed to close it**. Product and Commercial should agree any change to eligibility rules before Analytics changes the measure. If a fare starts including an extra, record the effective date so that next year's comparison can be explained.

## Three questions to explore

**Sales overview.** Extra revenue rose from EUR 138,421.50 in 2024 to EUR 142,431 in 2025. Paid ticket volume grew by 11.7%, but extra revenue grew by only 2.9%. Each paid ticket brought in EUR 2.52 in extras on average, down from EUR 2.74. I'd look at what passengers could buy before changing the offers.

**Availability and purchase.** Select Bicycle space. In 2025, 19,909 of the 56,467 paid tickets were eligible. Passengers bought 1,703 spaces. That's 8.55% of eligible tickets and 3.02% of all paid tickets. Availability fell by 6.12 percentage points, whereas the purchase rate among eligible tickets fell by 0.21 points. I'd check which departures still had capacity.

Try Flexible ticket with the Plus fare. Flexibility is already included. The attach rate for the separate extra is zero, but the purchase rate among eligible tickets is blank because no tickets qualify. Clear the fare and service selections before moving on.

**Checkout funnel.** In 2025 the booking system recorded 19,028 paid extras. Only 15,033 had both a recorded display and a subsequent selection. The other 3,995 are real sales in the synthetic bookings, not abandoned purchases. Filter to Mobile and compare Spain and Portugal with other markets. The website data alone can't establish why tracking coverage changed.

## Refresh locally

The project uses local CSV imports. No cloud account, gateway or Databricks connection is needed. Close the project before rebuilding the source files or moving it to a different folder.

From the repository root, use Python 3.12 with the [pinned dependency](../requirements.txt) installed:

```powershell
py -3.12 -m venv .venv
& '.\.venv\Scripts\python.exe' -m pip install -r requirements.txt
& '.\.venv\Scripts\python.exe' .\generate.py
& '.\.venv\Scripts\python.exe' .\prepare.py
```

Skip `generate.py` if `data\source` is already populated. [prepare.py](../prepare.py) runs the [SQL](../prepare.sql), checks keys and totals, writes the two imports to `data\model` and sets the local Power Query `DataFolder` parameter. Run it again after moving the project. The generated parameter, CSVs and Desktop cache are local files, not part of the shareable report definition.

Reopen the project and select **Home > Refresh**. Save the project locally to keep the refreshed model. The full-period [source totals](../docs/data.md) cover both years, not just the opening view.

## Model

The calendar filters checkouts by UTC start date. Each checkout filters its eligible offers, and the service selector filters offers only. That one-way relationship keeps passengers without an eligible offer in the paid-ticket denominator. The event log is reduced to one sequence per checkout and service before joining to offers, so a second event can't duplicate a sale.

The disconnected stage list orders the funnel. The [measures](<Travel Extras.SemanticModel/definition/tables/Metrics.tmdl>) count distinct tickets on the first two pages and checkout-service pairs on the third. See the [measurement notes](../docs/measurement.md) for the denominators.
