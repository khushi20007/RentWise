import pandas as pd
from pathlib import Path


# Project root directory
ROOT = Path(__file__).resolve().parents[1]


# Dataset path
DATA_PATH = ROOT / "data" / "RentWise-Mumbai-2023.csv"


# Independent variables
FEATURES = [
    "locality_from_title",
    "area_sqft_assumed",
    "bhk",
    "bathrooms",
    "floor",
    "furnishing"
]


# Dependent variable
TARGET = "monthly_rent_inr"


# Furnishing categories
FURN = [
    "Unfurnished",
    "Semi-Furnished",
    "Furnished"
]


# Load dataset
def load_data():

    return pd.read_csv(DATA_PATH)


# Select features and target
def prepare_data(data):

    d = data[FEATURES + [TARGET]].copy()

    d.columns = [
        "location",
        "area",
        "bhk",
        "baths",
        "floor",
        "furn",
        "rent"
    ]

    if d.isnull().any().any():
        raise ValueError("Dataset contains missing values")

    if not set(d.furn).issubset(set(FURN)):
        raise ValueError("Invalid furnishing category")

    return d


# Main execution
if __name__ == "__main__":

    data = load_data()

    d = prepare_data(data)

    X = d.drop(columns=["rent"])

    y = d["rent"]

    print("\nFEATURES")
    print(X.head())

    print("\nTARGET")
    print(y.head())

    print("\nFeatures Shape:", X.shape)
    print("Target Shape:", y.shape)