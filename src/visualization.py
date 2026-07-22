"""
Visualization Module
"""

import os

import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("images", exist_ok=True)


def save_region_plot(region_data):

    plt.figure(figsize=(12,8))

    sns.barplot(
        x=region_data.values,
        y=region_data.index,
        palette="viridis"
    )

    plt.title("Average Unemployment Rate by Region")

    plt.xlabel("Average Unemployment Rate (%)")

    plt.ylabel("Region")

    plt.tight_layout()

    plt.savefig(
        "images/unemployment_by_region.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


def save_monthly_plot(monthly):

    plt.figure(figsize=(14,6))

    plt.plot(
        monthly["Date"],
        monthly["Estimated Unemployment Rate (%)"],
        marker="o"
    )

    plt.title("Monthly Average Unemployment Rate")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        "images/monthly_unemployment_trend.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()