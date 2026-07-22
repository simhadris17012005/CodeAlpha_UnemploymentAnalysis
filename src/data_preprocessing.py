"""
Data Preprocessing Module
CodeAlpha - Unemployment Analysis
"""

import pandas as pd


def load_data(file_path):
    """
    Load unemployment dataset.
    """

    df = pd.read_csv(file_path)

    return df


def clean_data(df):
    """
    Clean dataset.
    """

    # Remove leading/trailing spaces
    df.columns = df.columns.str.strip()

    # Convert Date column
    df["Date"] = pd.to_datetime(df["Date"])

    # Remove duplicates
    df = df.drop_duplicates()

    return df


def check_missing_values(df):
    """
    Return missing values.
    """

    return df.isnull().sum()


def summary(df):
    """
    Statistical summary.
    """

    return df.describe(include="all")