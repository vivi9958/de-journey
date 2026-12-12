import csv
from collections import Counter
from datetime import date
from pathlib import Path

DATA = Path.home() / "de" / "shipments.csv"

def to_float(value):
    try:
        return float(value)
    except ValueError:
        return None


def main():
    total = 0
    status_counts = Counter()
    client_counts = Counter()
    zone_counts = Counter()
    cod_total = 0
    blank_weights = 0
    seen_awb = set()
    duplicate_awbs = 0

    with open(DATA , newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total = total+1
            status = row["status"].strip().upper()
            status_counts[status] +=1
            client_counts[row["client"]] +=1
            zone_counts[row["zone"]] +=1
            cod_total += int(row["cod_amount"])

            if to_float(row["weight_kg"]) is None:
                blank_weights +=1
            awb = row["awb"]

            if awb in seen_awb:
                duplicate_awbs +=1
            else:
                seen_awb.add(awb)

        print(f"===== Daily Shipment Report (Python): {date.today()} =====")
        print(f"Total shipments : {total}")
        print(f"Delivered       : {status_counts['DELIVERED']}")
        print(f"Lost            : {status_counts['LOST']}")
        print(f"RTO             : {status_counts['RTO']}")
        print(f"Total COD (Rs)  : {cod_total}")
        print(f"Blank weights   : {blank_weights}")
        print(f"Duplicate AWBs  : {duplicate_awbs}")
        print("Top 3 clients   :")
        for client, n in client_counts.most_common(3):
            print(f"  {n:>7} {client}")
    print("Shipments by zone:")
    for zone, n in zone_counts.most_common():
        print(f"  {n:>7} {zone}")


if __name__ == "__main__":
    main()