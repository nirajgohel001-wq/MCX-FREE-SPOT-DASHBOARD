
from mcxdata import mcx
import pandas as pd
from pathlib import Path

Path("data").mkdir(exist_ok=True)

commodities = ["GOLD", "SILVER", "CRUDEOIL", "NATURALGAS"]

all_data = []

for commodity in commodities:
    try:
        df = mcx.get_spot_recent(commodity=commodity)

        if df is not None and not df.empty:
            df["requested_commodity"] = commodity
            df.to_csv(
                f"data/{commodity.lower()}_spot.csv",
                index=False
            )
            all_data.append(df)
            print(f"SUCCESS: {commodity} - {len(df)} rows")
        else:
            print(f"NO DATA: {commodity}")

    except Exception as e:
        print(f"ERROR: {commodity}: {e}")

if all_data:
    combined = pd.concat(all_data, ignore_index=True)
    combined.to_csv("data/mcx_spot_latest.csv", index=False)
    print("Combined MCX CSV created")
else:
    print("No commodity data received")
  
