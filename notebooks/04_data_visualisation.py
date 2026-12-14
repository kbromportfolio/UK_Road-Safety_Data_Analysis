from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = ROOT / "reports" / "phase3_tables"
IMAGE_DIR = ROOT / "images"
IMAGE_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update(
    {
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.titleweight": "bold",
        "figure.facecolor": "white",
        "axes.facecolor": "white",
    }
)


def load_summary(filename):
    return pd.read_csv(TABLE_DIR / filename)


def save_figure(figure, name):
    path = IMAGE_DIR / f"{name}.png"
    figure.savefig(path, dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(figure)
    return path


def plot_temporal_patterns():
    monthly = load_summary("monthly_collision_casualty_summary.csv")
    hourly = load_summary("hourly_collision_casualty_summary.csv")

    figure, (month_axis, hour_axis) = plt.subplots(
        2, 1, figsize=(12, 8), constrained_layout=True
    )
    month_axis.bar(monthly["month_name"], monthly["collisions"], color="#2A6F97")
    month_axis.set_title("Recorded collisions by month")
    month_axis.set_xlabel("Month")
    month_axis.set_ylabel("Collisions")
    month_axis.tick_params(axis="x", rotation=30)
    month_axis.set_ylim(bottom=0)

    hour_axis.plot(
        hourly["hour"],
        hourly["collisions"],
        color="#D97706",
        marker="o",
        markersize=4,
        linewidth=2,
    )
    hour_axis.set_title("Recorded collisions by hour of day")
    hour_axis.set_xlabel("Hour (24-hour clock)")
    hour_axis.set_ylabel("Collisions")
    hour_axis.set_xticks(range(0, 24, 2))
    hour_axis.set_xlim(0, 23)
    hour_axis.set_ylim(bottom=0)
    for axis in (month_axis, hour_axis):
        axis.grid(axis="y", alpha=0.2)
        axis.set_axisbelow(True)

    figure.suptitle("UK road collisions, 2025", fontsize=16, fontweight="bold")
    figure.text(
        0.01,
        -0.02,
        "Counts describe records in the supplied dataset; they are not adjusted for traffic exposure.",
        fontsize=9,
    )
    return save_figure(figure, "temporal_patterns")


def plot_category_counts():
    categories = [
        ("Road type", "road_type_summary.csv", "road_type_name"),
        ("Lighting conditions", "light_summary.csv", "light_name"),
        ("Weather conditions", "weather_summary.csv", "weather_name"),
        ("Urban/rural classification", "urban_rural_summary.csv", "urban_rural"),
    ]
    figure, axes = plt.subplots(2, 2, figsize=(14, 11), constrained_layout=True)

    for axis, (title, filename, label_column) in zip(axes.flat, categories):
        summary = load_summary(filename).sort_values("collisions")
        axis.barh(summary[label_column], summary["collisions"], color="#2A6F97")
        axis.set_title(title)
        axis.set_xlabel("Recorded collisions")
        axis.set_xlim(left=0)
        axis.grid(axis="x", alpha=0.2)
        axis.set_axisbelow(True)

    figure.suptitle(
        "Collision counts across selected categories, 2025",
        fontsize=16,
        fontweight="bold",
    )
    figure.text(
        0.01,
        -0.02,
        "Each panel has its own count scale. Categories with unknown or invalid values follow the Phase 3 exclusions.",
        fontsize=9,
    )
    return save_figure(figure, "collision_counts_by_category")


def plot_severity_shares():
    categories = [
        ("Road type", "road_type_summary.csv", "road_type_name"),
        ("Lighting conditions", "light_summary.csv", "light_name"),
        ("Weather conditions", "weather_summary.csv", "weather_name"),
        ("Urban/rural classification", "urban_rural_summary.csv", "urban_rural"),
    ]
    figure, axes = plt.subplots(2, 2, figsize=(14, 11), constrained_layout=True)

    for axis, (title, filename, label_column) in zip(axes.flat, categories):
        summary = load_summary(filename).sort_values("fatal_or_serious_share")
        labels = [
            f"{category}\n(n={count:,})"
            for category, count in zip(
                summary[label_column], summary["collisions"]
            )
        ]
        bars = axis.barh(
            labels,
            summary["fatal_or_serious_share"],
            color="#D97706",
        )
        axis.set_title(title)
        axis.set_xlabel("Fatal-or-serious collisions / all collisions")
        axis.xaxis.set_major_formatter(PercentFormatter(1))
        axis.set_xlim(0, 0.58)
        axis.grid(axis="x", alpha=0.2)
        axis.set_axisbelow(True)
        for bar, share in zip(bars, summary["fatal_or_serious_share"]):
            axis.text(
                share + 0.008,
                bar.get_y() + bar.get_height() / 2,
                f"{share:.1%}",
                va="center",
                fontsize=8,
            )

    figure.suptitle(
        "Fatal-or-serious collision share by category, 2025",
        fontsize=16,
        fontweight="bold",
    )
    figure.text(
        0.01,
        -0.02,
        "Labels show the share within each category. Small groups can be unstable; these descriptive shares do not measure risk or causation.",
        fontsize=9,
    )
    return save_figure(figure, "fatal_serious_share_by_category")


def plot_geographic_concentration():
    locations = load_summary("top_20_lsoa_locations.csv").sort_values("collisions")

    figure, axis = plt.subplots(figsize=(11, 9), constrained_layout=True)
    bars = axis.barh(
        locations["lsoa_of_accident_location"],
        locations["collisions"],
        color="#2A6F97",
    )
    axis.set_title("Top 20 LSOA location codes by recorded collisions, 2025")
    axis.set_xlabel("Recorded collisions")
    axis.set_ylabel("LSOA code")
    axis.set_xlim(left=0)
    axis.grid(axis="x", alpha=0.2)
    axis.set_axisbelow(True)
    for bar, count in zip(bars, locations["collisions"]):
        axis.text(
            count + 1,
            bar.get_y() + bar.get_height() / 2,
            f"{count:,}",
            va="center",
            fontsize=8,
        )

    figure.text(
        0.01,
        -0.02,
        "Ranked area codes show record concentration, not a map or exposure-adjusted collision risk.",
        fontsize=9,
    )
    return save_figure(figure, "geographic_concentration_lsoa")


figure_paths = {
    "temporal_patterns": plot_temporal_patterns(),
    "collision_counts_by_category": plot_category_counts(),
    "fatal_serious_share_by_category": plot_severity_shares(),
    "geographic_concentration_lsoa": plot_geographic_concentration(),
}

for figure_name, figure_path in figure_paths.items():
    print(f"Saved {figure_name}: {figure_path.relative_to(ROOT)}")
