
from mcxdata import mcx
import pandas as pd
from pathlib import Path

Path("data").mkdir(exist_ok=True)

commodities = [
    "CRUDEOILM",
    "NATGASMINI",
    "GOLDM",
    "SILVERM"
]

all_data = []

for commodity in commodities:
    try:
        df = mcx.get_spot_recent(commodity=commodity)

        if df is not None and not df.empty:
            df["Requested_Commodity"] = commodity
            df.to_csv(
                f"data/{commodity.lower()}_spot.csv",
                index=False
            )
            all_data.append(df)
            print(f"SUCCESS: {commodity}")
        else:
            print(f"NO DATA: {commodity}")

    except Exception as e:
        print(f"ERROR: {commodity}: {e}")

if all_data:
    combined = pd.concat(all_data, ignore_index=True)
    combined.to_csv(
        "data/mcx_spot_latest.csv",
        index=False
    )
    print("MCX CSV CREATED")
else:
    print("NO DATA RECEIVED")
    
