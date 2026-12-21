-- Bulk-load the CSV into raw (run inside psql; file copied into the container first:
--   docker cp shipments.csv pg:/tmp/shipments.csv)
\copy raw.shipments FROM '/tmp/shipments.csv' WITH (FORMAT csv, HEADER true)