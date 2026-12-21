-- Day 7: raw + core layers for shipments (PostgreSQL 17)
-- Re-runnable: drops and recreates both schemas.

DROP SCHEMA IF EXISTS core CASCADE;
DROP SCHEMA IF EXISTS raw CASCADE;

CREATE SCHEMA raw;
CREATE SCHEMA core;

-- RAW: every column TEXT, so loading never fails
CREATE TABLE raw.shipments (
    awb          TEXT,
    client       TEXT,
    origin_city  TEXT,
    dest_city    TEXT,
    zone         TEXT,
    weight_kg    TEXT,
    payment_mode TEXT,
    cod_amount   TEXT,
    status       TEXT,
    pickup_date  TEXT
);

-- CORE: one row per client
CREATE TABLE core.clients (
    client_id   INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    client_name TEXT NOT NULL UNIQUE
);

-- CORE: one row per shipment, with rules
CREATE TABLE core.shipments (
    awb          TEXT PRIMARY KEY,
    client_id    INT NOT NULL REFERENCES core.clients (client_id),
    origin_city  TEXT NOT NULL,
    dest_city    TEXT NOT NULL,
    zone         TEXT NOT NULL
                 CHECK (zone IN ('INTRACITY', 'METRO', 'WITHIN_ZONE', 'ROI', 'SPECIAL')),
    weight_kg    NUMERIC(6,2) CHECK (weight_kg > 0),
    payment_mode TEXT NOT NULL CHECK (payment_mode IN ('COD', 'PREPAID')),
    cod_amount   INT NOT NULL DEFAULT 0 CHECK (cod_amount >= 0),
    status       TEXT NOT NULL
                 CHECK (status IN ('DELIVERED', 'IN_TRANSIT', 'OUT_FOR_DELIVERY',
                                   'RTO', 'LOST', 'CANCELLED')),
    pickup_date  DATE NOT NULL,
    CONSTRAINT chk_cod_matches_mode CHECK (
        (payment_mode = 'PREPAID' AND cod_amount = 0)
        OR (payment_mode = 'COD' AND cod_amount > 0)
    )
);