# Which extras do travellers buy with their tickets?

A passenger can't book a bicycle space on a coach that doesn't carry bicycles. If the operator adds more departures without bike racks, the share of tickets sold with a bicycle space can fall even if passengers are just as likely to buy one when it's available.

That's the problem behind this Power BI case study. A fictional European coach operator sells four optional services during checkout. The product team needs to decide where to investigate availability, where to change how an offer is presented and where to check the tracking before drawing conclusions.

## What happens during checkout?

The passenger chooses a departure and a fare, then sees the extras available for that trip. They can select several extras, remove one before payment or leave without buying a ticket. The booking system records what was paid for. Website events tell us which offers were displayed and selected, but those events aren't always available.

| Extra | When it can be sold separately |
| --- | --- |
| Extra legroom | A suitable seat is still available. |
| Second bag | The fare includes only one bag and the coach has luggage capacity. |
| Flexible ticket | The passenger chose a fare that doesn't already allow changes. |
| Bicycle space | The coach has a rack with a free space. |

## What should the report help someone decide?

| Question | Comparison | Decision |
| --- | --- | --- |
| Are extras contributing more to ticket sales? | Paid tickets, tickets with an extra and extra revenue per ticket against the same months last year | Choose which services and markets to review. |
| Is an extra selling less because fewer passengers can buy it? | Availability on paid tickets and purchase rate among eligible tickets | Check capacity and fare mix before changing the offer. |
| Where do customers leave the journey? | Recorded displays, selections and purchases, alongside tracking coverage | Identify a screen to investigate or a measurement gap to fix. |

The [measurement notes](docs/measurement.md) explain why these questions need different denominators. The [data guide](docs/data.md) covers the synthetic source files and how to reproduce them.

## About this case study

This project is inspired by my work bringing product performance measures together in Power BI. The travel scenario, booking rules and data were created for this case study with AI assistance. No employer code, customer records or company results are included.
