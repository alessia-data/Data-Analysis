from ecbdata import ecbdata
import pandas as pd


def fetch_data(series_key, start_date):

    # Fetch data from ECB data portal
    print(f"Fetching CET1 data from ECB Data Portal (from {start_date})...")

    df = ecbdata.get_series(
        series_key,
        start=start_date,
        detail="dataonly"
    )

    # Keep only useful columns
    df = df[["TIME_PERIOD", "OBS_VALUE"]]

    df = df.rename(columns={
        "TIME_PERIOD": "quarter",
        "OBS_VALUE": "cet1_ratio"
    })

    # Convert values to numeric
    df["cet1_ratio"] = pd.to_numeric(
        df["cet1_ratio"],
        errors="coerce"
    )

    df = df.dropna(subset=["cet1_ratio"])
    df = df.sort_values("quarter").reset_index(drop=True)

    print(f"Loaded {len(df)} observations")

    return df

