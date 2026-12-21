-- Speed up the common support query: one client's shipments on a given day.
-- Before: Parallel Seq Scan, ~178 ms (reads ~2 lakh rows to return 309)
-- After:  Bitmap Index Scan, ~4 ms (~40x faster)
CREATE INDEX IF NOT EXISTS idx_shipments_client_date
    ON core.shipments (client_id, pickup_date);

-- Refresh planner statistics so the new index is used
ANALYZE core.shipments;