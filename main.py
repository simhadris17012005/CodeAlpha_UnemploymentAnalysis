"""
==========================================================
CodeAlpha Internship

Task 2
Unemployment Analysis with Python
==========================================================
"""

import os

from src.data_preprocessing import (
    load_data,
    clean_data,
    check_missing_values,
)

from src.analysis import (
    region_wise_unemployment,
    monthly_unemployment,
    top10_highest,
    top10_lowest,
    covid_analysis,
)

from src.visualization import (
    save_region_plot,
    save_monthly_plot,
)

os.makedirs("images", exist_ok=True)

print("=" * 60)
print("Loading Dataset...")
print("=" * 60)

df = load_data("data/Unemployment in India.csv")

df = clean_data(df)

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(check_missing_values(df))

print("\nTop 5 Records:")
print(df.head())

print("\nGenerating Analysis...")

region = region_wise_unemployment(df)
monthly = monthly_unemployment(df)

save_region_plot(region)
save_monthly_plot(monthly)

print("\nTop 10 Highest Unemployment Regions")
print(top10_highest(df))

print("\nTop 10 Lowest Unemployment Regions")
print(top10_lowest(df))

print("\nCOVID-19 Analysis")
print(covid_analysis(df).head())

print("\nAnalysis Completed Successfully!")
print("Visualizations saved in the images folder.")