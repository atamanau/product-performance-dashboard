-- One checkout can have several eligible extras, or none at all.
CREATE TEMP TABLE bookings AS
SELECT checkout_id, CAST(started_at AS DATE) AS booking_date, market, device, fare,
       CAST(paid_at IS NOT NULL AS INTEGER) AS paid
FROM checkouts;

-- Collapse the event log before joining it to quoted prices.
CREATE TEMP TABLE opportunities AS
WITH sequences AS (
    SELECT checkout_id, service,
           min(CASE WHEN event_name = 'impression' THEN event_time END) AS shown_at,
           min(CASE WHEN event_name = 'selection' THEN event_time END) AS selected_at
    FROM events
    GROUP BY checkout_id, service
)
SELECT o.checkout_id, o.service, o.purchased, o.price_cents * o.purchased AS revenue_cents,
       c.tracking_available AS tracked,
       CASE WHEN s.shown_at IS NOT NULL THEN 1 ELSE 0 END AS shown,
       CASE WHEN s.selected_at > s.shown_at THEN 1 ELSE 0 END AS selected
FROM offers o
JOIN checkouts c ON o.checkout_id = c.checkout_id
LEFT JOIN sequences s ON o.checkout_id = s.checkout_id AND o.service = s.service;
