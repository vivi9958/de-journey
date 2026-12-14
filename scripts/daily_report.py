import csv
from collections import Counter
from datetime import date
from pathlib import Path

DATA = Path.home() / "de" / "shipments.csv"

def to_float(value):
    try:
        return float(value.replace(",",""))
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
    payment_counts = Counter()
    weights = []
    lost_by_client = Counter()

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
            payment_counts[row["payment_mode"]] += 1
            w = to_float(row["weight_kg"])
            if w is not None:
                weights.append(w)
            if status == "LOST" :
                lost_by_client[row["client"]] +=1

            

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
    print(f"COD  : {payment_counts['COD']}")
    print(f"PREPAID  :{payment_counts['PREPAID']}")
    print(f"Valid weights   : {len(weights)}")
    print(f"Avg weight (kg) : {round(sum(weights) / len(weights), 2)}")
    print("lost_by_client :")
    for client , n in lost_by_client.most_common(3):
        print(f"{n:>7} {client}")


if __name__ == "__main__":
    main()