-- Transactions demo (run step by step in psql, not as one script)

-- 1) ROLLBACK undoes everything since BEGIN
BEGIN;
UPDATE core.shipments SET status = 'LOST' WHERE awb = 'SF100000041XYZ';
ROLLBACK;  -- status is back to what it was

-- 2) Atomicity: one failed statement aborts the whole transaction
BEGIN;
UPDATE core.shipments SET status = 'DELIVERED' WHERE awb = 'SF100000041XYZ';
UPDATE core.shipments SET cod_amount = -100 WHERE awb = 'SF100000102XYZ';  -- violates CHECK
COMMIT;    -- Postgres answers ROLLBACK: nothing from this transaction is saved

-- 3) Isolation: other sessions can't see uncommitted changes
--    Session A: BEGIN; UPDATE ...;   Session B: SELECT -> still sees the old value
--    Session A: COMMIT;              Session B: SELECT -> now sees the new value