from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw_data" / "dft-road-casualty-statistics-collision-2025.csv"
CLEANED_DIR = ROOT / "data" / "cleaned_data"


def clean_collision_data() -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(RAW_PATH)

    original_rows = len(df)
    deduplicated = df.drop_duplicates(subset=["collision_index"], keep="first")
    duplicate_rows_removed = original_rows - len(deduplicated)
    df = deduplicated

    df["date"] = df["date"].astype("string").str.strip()
    df["time"] = df["time"].astype("string").str.strip()
    df["collision_date"] = pd.to_datetime(
        df["date"], format="%d/%m/%Y", errors="coerce"
    )
    df["collision_time"] = pd.to_datetime(
        df["time"], format="%H:%M", errors="coerce"
    )

    df = df[df["collision_date"].notna() & df["collision_time"].notna()].copy()
    df["month"] = df["collision_date"].dt.month
    df["month_name"] = df["collision_date"].dt.strftime("%B")
    df["hour"] = df["collision_time"].dt.hour

    numeric_columns = [
        "collision_year",
        "collision_severity",
        "number_of_vehicles",
        "number_of_casualties",
        "road_type",
        "speed_limit",
        "junction_detail",
        "weather_conditions",
        "road_surface_conditions",
        "light_conditions",
        "urban_or_rural_area",
    ]
    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    quality = {
        "source_rows": original_rows,
        "duplicate_collision_indexes_removed": int(duplicate_rows_removed),
        "invalid_date_or_time_removed": int(len(df) - len(df[df["collision_date"].notna() & df["collision_time"].notna()])),
        "cleaned_rows": len(df),
    }
    return df, quality


def main() -> None:
    df, quality = clean_collision_data()
    CLEANED_DIR.mkdir(parents=True, exist_ok=True)
    output_path = CLEANED_DIR / "dft-road-casualty-statistics-collision-2025-cleaned.csv"
    df.to_csv(output_path, index=False)
    print(f"Saved cleaned data: {output_path.relative_to(ROOT)}")
    print(f"Rows: {quality['cleaned_rows']:,}")


if __name__ == "__main__":
    main()
