-- Transform raw -> core: clean, cast, deduplicate

INSERT INTO core.clients (client_name)
SELECT DISTINCT client
FROM raw.shipments
ORDER BY client;

-- Keep one row per AWB (Postgres has no QUALIFY, so filter rn = 1 in a subquery)
INSERT INTO core.shipments (awb, client_id, origin_city, dest_city, zone, weight_kg,
                            payment_mode, cod_amount, status, pickup_date)
SELECT awb, client_id, origin_city, dest_city, zone, weight_kg,
       payment_mode, cod_amount, status, pickup_date
FROM (
    SELECT r.awb,
           c.client_id,
           r.origin_city,
           r.dest_city,
           r.zone,
           r.weight_kg::NUMERIC(6,2)   AS weight_kg,
           r.payment_mode,
           r.cod_amount::INT           AS cod_amount,
           UPPER(TRIM(r.status))       AS status,
           r.pickup_date::DATE         AS pickup_date,
           ROW_NUMBER() OVER (PARTITION BY r.awb ORDER BY r.pickup_date) AS rn
    FROM raw.shipments r
    JOIN core.clients c ON c.client_name = r.client
) t
WHERE rn = 1;

-- Reconciliation: raw 200,800 - 800 duplicates = core 200,000
SELECT
    (SELECT COUNT(*) FROM raw.shipments)  AS raw_rows,
    (SELECT COUNT(*) FROM core.clients)   AS clients,
    (SELECT COUNT(*) FROM core.shipments) AS core_rows;