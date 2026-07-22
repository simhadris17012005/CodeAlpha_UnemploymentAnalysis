"""
Analysis Module
"""

import pandas as pd


def region_wise_unemployment(df):

    return (
        df.groupby("Region")["Estimated Unemployment Rate (%)"]
        .mean()
        .sort_values(ascending=False)
    )


def monthly_unemployment(df):

    return (
        df.groupby("Date")["Estimated Unemployment Rate (%)"]
        .mean()
        .reset_index()
    )


def top10_highest(df):

    return (
        df.groupby("Region")["Estimated Unemployment Rate (%)"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )


def top10_lowest(df):

    return (
        df.groupby("Region")["Estimated Unemployment Rate (%)"]
        .mean()
        .sort_values()
        .head(10)
    )


def covid_analysis(df):

    covid = df[df["Date"].dt.year == 2020]

    return (
        covid.groupby("Date")["Estimated Unemployment Rate (%)"]
        .mean()
        .reset_index()
    )