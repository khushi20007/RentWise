import pandas as pd
from pathlib import Path


# Dataset path
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "RentWise-Mumbai-2023.csv"


# Load dataset
def load_data():

    return pd.read_csv(DATA_PATH)


# Dataset overview
def dataset_overview(df):

    print("\nDATASET OVERVIEW")

    print("Total Records:", len(df))
    print("Total Columns:", df.shape[1])

    print(
        "Unique Localities:",
        df["locality_from_title"].nunique()
    )

    print("Missing Values:", df.isnull().sum().sum())

    print("Duplicate Records:", df.duplicated().sum())


# Rental statistics
def rental_statistics(df):

    print("\nRENTAL STATISTICS")

    print("Minimum Rent:", df["monthly_rent_inr"].min())

    print("Maximum Rent:", df["monthly_rent_inr"].max())

    print(
        "Average Rent:",
        round(df["monthly_rent_inr"].mean(), 2)
    )

    print(
        "Median Rent:",
        df["monthly_rent_inr"].median()
    )


# Locality analysis
def locality_analysis(df):

    print("\nTOP 10 LOCALITIES BY MEDIAN RENT")

    locality_rent = (
        df.groupby("locality_from_title")
        ["monthly_rent_inr"]
        .median()
        .sort_values(ascending=False)
        .head(10)
    )

    print(locality_rent)


# BHK analysis
def bhk_analysis(df):

    print("\nMEDIAN RENT BY BHK")

    bhk_rent = (
        df.groupby("bhk")
        ["monthly_rent_inr"]
        .median()
    )

    print(bhk_rent)


# Furnishing analysis
def furnishing_analysis(df):

    print("\nMEDIAN RENT BY FURNISHING")

    furnishing_rent = (
        df.groupby("furnishing")
        ["monthly_rent_inr"]
        .median()
    )

    print(furnishing_rent)


# Correlation analysis
def correlation_analysis(df):

    print("\nCORRELATION WITH RENT")

    columns = [
        "area_sqft_assumed",
        "bhk",
        "bathrooms",
        "floor",
        "monthly_rent_inr"
    ]

    correlation = df[columns].corr()

    print(
        correlation["monthly_rent_inr"]
        .sort_values(ascending=False)
        .round(3)
    )


# Main execution
if __name__ == "__main__":

    df = load_data()

    dataset_overview(df)
    rental_statistics(df)
    locality_analysis(df)
    bhk_analysis(df)
    furnishing_analysis(df)
    correlation_analysis(df) 