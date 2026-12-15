from datetime import date
from pathlib import Path

import pandas as pd
DATA = Path.home() / "de" / "shipments.csv"

def main():
    df = pd.read_csv(DATA)

    df["status"] = df["status"].str.strip().str.upper()
    status = df["status"].value_counts()

    print(f"====Daily shipments report (pandas) : {date.today()}====")
    print(f"total shipments : {len(df)}")
    print(f"Delivered : {status.get('DELIVERED',0)}")
    print(f"Lost            : {status.get('LOST', 0)}")
    print(f"RTO             : {status.get('RTO', 0)}")
    print(f"Total COD (Rs)  : {df['cod_amount'].sum()}")
    print(f"Blank weights   : {df['weight_kg'].isna().sum()}")
    print(f"Duplicate AWBs  : {df['awb'].duplicated().sum()}")
    print(f"Avg weight (kg) : {round(df['weight_kg'].mean(), 2)}")
    print("Top 3 clients : ")
    print(df["client"].value_counts().head(3).to_string())

    print("payment split :")
    print(df["payment_mode"].value_counts().to_string())

    print("lost by client :")
    lost = df[df["status"]=="LOST"]
    print(lost["client"].value_counts().head(3).to_string())

if __name__ == "__main__":
    main()
