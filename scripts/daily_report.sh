#!/bin/bash
set -euo pipefail

DATA=~/de/shipments.csv
OUT_DIR=~/de/reports
TODAY=$(date +%F)
OUT=$OUT_DIR/report_$TODAY.txt

mkdir -p "$OUT_DIR"

{
  echo "===== Daily Shipment Report: $TODAY ====="
  echo "Total shipments : $(tail -n +2 "$DATA" | wc -l)"
  echo "Delivered       : $(grep -ic ',delivered,' "$DATA")"
  echo "Lost            : $(grep -ic ',lost,' "$DATA")"
  echo "RTO             : $(grep -ic ',rto,' "$DATA")"
  echo "Total COD (Rs)  : $(awk -F, 'NR>1 {s+=$8} END {print s}' "$DATA")"  echo "Total COD (Rs)  : $(awk -F, 'NR>1 {s+=$8} END {print s}' "$DATA")"  echo "Total COD (Rs)  : $(awk -F, 'NR>1 {s+=$8} END {print s}' "$DATA")"
  echo "Top 3 clients   :"
  tail -n +2 "$DATA" | cut -d, -f2 | sort | uniq -c | sort -rn | head -3
} > "$OUT"

echo "Report saved: $OUT"

