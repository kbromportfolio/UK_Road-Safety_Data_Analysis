from pathlib import Path
import json

import pandas as pd


ROOT = Path.cwd()
if not (ROOT / "data").exists():
    ROOT = ROOT.parent

RAW_PATH = ROOT / "data" / "raw_data" / "dft-road-casualty-statistics-collision-2025.csv"
CLEANED_DIR = ROOT / "data" / "cleaned_data"
TABLE_DIR = ROOT / "reports" / "phase3_tables"
TABLE_DIR.mkdir(parents=True, exist_ok=True)

cleaned_candidates = sorted(CLEANED_DIR.glob("*.csv"))
source_path = cleaned_candidates[0] if cleaned_candidates else RAW_PATH
df = pd.read_csv(source_path)

SEVERITY_LABELS = {1: "Fatal", 2: "Serious", 3: "Slight"}
URBAN_RURAL_LABELS = {1: "Urban", 2: "Rural", 3: "Unallocated"}
ROAD_TYPE_LABELS = {
    1: "Roundabout",
    2: "One way street",
    3: "Dual carriageway",
    6: "Single carriageway",
    7: "Slip road",
    9: "Unknown",
    12: "One way",
}
JUNCTION_LABELS = {
    0: "Not a junction",
    1: "Roundabout",
    2: "Mini-roundabout",
    3: "T or staggered junction",
    5: "Slip road",
    6: "Crossroads",
    7: "More than four arms",
    8: "Private drive or entrance",
    9: "Other junction",
    99: "Unknown",
}
WEATHER_LABELS = {
    1: "Fine, no high winds",
    2: "Raining, no high winds",
    3: "Snowing, no high winds",
    4: "Fine, high winds",
    5: "Raining, high winds",
    6: "Snowing, high winds",
    7: "Fog or mist",
    8: "Other",
    9: "Unknown",
}
LIGHT_LABELS = {
    1: "Daylight",
    4: "Darkness - lights lit",
    5: "Darkness - lights unlit",
    6: "Darkness - no lighting",
    7: "Darkness - unknown",
}
SURFACE_LABELS = {
    1: "Dry",
    2: "Wet or damp",
    3: "Snow",
    4: "Frost or ice",
    5: "Flood",
    6: "Oil or diesel",
    7: "Mud",
    8: "Other",
    9: "Unknown",
}

df["collision_date"] = pd.to_datetime(df["date"], format="%d/%m/%Y", errors="coerce")
df["month"] = df["collision_date"].dt.month
df["month_name"] = df["collision_date"].dt.strftime("%B")
df["hour"] = pd.to_datetime(df["time"], format="%H:%M", errors="coerce").dt.hour
df["severity"] = df["collision_severity"].map(SEVERITY_LABELS)
df["fatal_or_serious"] = df["collision_severity"].isin([1, 2])
df["urban_rural"] = df["urban_or_rural_area"].map(URBAN_RURAL_LABELS)
df["road_type_name"] = df["road_type"].map(ROAD_TYPE_LABELS)
df["junction_name"] = df["junction_detail"].map(JUNCTION_LABELS)
df["weather_name"] = df["weather_conditions"].map(WEATHER_LABELS)
df["light_name"] = df["light_conditions"].map(LIGHT_LABELS)
df["surface_name"] = df["road_surface_conditions"].map(SURFACE_LABELS)


def save_table(table, filename):
    table.to_csv(TABLE_DIR / filename, index=False)
    return table


def categorical_summary(column, label, unknown_values=(None, -1, 9)):
    valid = df.copy()
    valid = valid[valid[column].notna()]
    valid = valid[~valid[column].isin([value for value in unknown_values if value is not None])]
    if label == "weather_name":
        valid = valid[~valid["weather_name"].fillna("").isin(["Unknown"])]
    if label == "light_name":
        valid = valid[~valid["light_name"].fillna("").isin(["Darkness - unknown"])]
    if label == "surface_name":
        valid = valid[~valid["surface_name"].fillna("").isin(["Unknown"])]

    summary = (
        valid.groupby(label, dropna=False)
        .agg(
            collisions=("collision_index", "size"),
            casualties=("number_of_casualties", "sum"),
            vehicles=("number_of_vehicles", "sum"),
            fatal_or_serious_collisions=("fatal_or_serious", "sum"),
        )
        .reset_index()
    )
    summary["fatal_or_serious_share"] = (
        summary["fatal_or_serious_collisions"] / summary["collisions"]
    )
    return summary.sort_values("collisions", ascending=False)


monthly = (
    df.groupby(["month", "month_name"], as_index=False)
    .agg(
        collisions=("collision_index", "size"),
        casualties=("number_of_casualties", "sum"),
        vehicles=("number_of_vehicles", "sum"),
        fatal_or_serious_collisions=("fatal_or_serious", "sum"),
    )
    .sort_values("month")
)
monthly["fatal_or_serious_share"] = (
    monthly["fatal_or_serious_collisions"] / monthly["collisions"]
)

hourly = (
    df[df["hour"].notna()]
    .groupby("hour", as_index=False)
    .agg(
        collisions=("collision_index", "size"),
        casualties=("number_of_casualties", "sum"),
        fatal_or_serious_collisions=("fatal_or_serious", "sum"),
    )
)
hourly["fatal_or_serious_share"] = (
    hourly["fatal_or_serious_collisions"] / hourly["collisions"]
)

urban_summary = (
    df[df["urban_rural"].notna()]
    .groupby("urban_rural", as_index=False)
    .agg(
        collisions=("collision_index", "size"),
        casualties=("number_of_casualties", "sum"),
        vehicles=("number_of_vehicles", "sum"),
        fatal_or_serious_collisions=("fatal_or_serious", "sum"),
    )
)
urban_summary["fatal_or_serious_share"] = (
    urban_summary["fatal_or_serious_collisions"] / urban_summary["collisions"]
)

road_layout = categorical_summary("junction_detail", "junction_name")
road_type = categorical_summary("road_type", "road_type_name")
weather = categorical_summary("weather_conditions", "weather_name")
light = categorical_summary("light_conditions", "light_name")
surface = categorical_summary("road_surface_conditions", "surface_name")

authority = (
    df[df["local_authority_district"] != -1]
    .groupby("local_authority_district", as_index=False)
    .agg(
        collisions=("collision_index", "size"),
        casualties=("number_of_casualties", "sum"),
        fatal_or_serious_collisions=("fatal_or_serious", "sum"),
    )
    .sort_values("collisions", ascending=False)
)
authority["fatal_or_serious_share"] = (
    authority["fatal_or_serious_collisions"] / authority["collisions"]
)

lsoa = (
    df[df["lsoa_of_accident_location"].notna()
       & df["lsoa_of_accident_location"].astype(str).str.startswith("E")]
    .groupby("lsoa_of_accident_location", as_index=False)
    .agg(
        collisions=("collision_index", "size"),
        casualties=("number_of_casualties", "sum"),
        fatal_or_serious_collisions=("fatal_or_serious", "sum"),
    )
    .sort_values("collisions", ascending=False)
)
lsoa["fatal_or_serious_share"] = (
    lsoa["fatal_or_serious_collisions"] / lsoa["collisions"]
)

save_table(monthly, "monthly_collision_casualty_summary.csv")
save_table(hourly, "hourly_collision_casualty_summary.csv")
save_table(urban_summary, "urban_rural_summary.csv")
save_table(road_layout, "road_layout_summary.csv")
save_table(road_type, "road_type_summary.csv")
save_table(weather, "weather_summary.csv")
save_table(light, "light_summary.csv")
save_table(surface, "road_surface_summary.csv")
save_table(authority.head(20), "top_20_local_authorities.csv")
save_table(lsoa.head(20), "top_20_lsoa_locations.csv")

metrics = {
    "source_file": str(source_path.relative_to(ROOT)),
    "total_records": int(len(df)),
    "valid_collision_dates": int(df["collision_date"].notna().sum()),
    "total_casualties": int(df["number_of_casualties"].sum()),
    "total_vehicles": int(df["number_of_vehicles"].sum()),
    "fatal_collisions": int(df["collision_severity"].eq(1).sum()),
    "serious_collisions": int(df["collision_severity"].eq(2).sum()),
    "slight_collisions": int(df["collision_severity"].eq(3).sum()),
    "fatal_or_serious_share": float(df["fatal_or_serious"].mean()),
}

with (TABLE_DIR / "phase3_summary_metrics.json").open("w", encoding="utf-8") as output:
    json.dump(metrics, output, indent=2)

print(json.dumps(metrics, indent=2))
