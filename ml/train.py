import pandas as pd
from pathlib import Path
from sklearn.model_selection import GroupShuffleSplit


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

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    return pd.read_csv(DATA_PATH)


# Select features and target
def prepare_data(data):

    required_columns = FEATURES + [TARGET]

    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns in dataset: {missing_columns}"
        )

    d = data[required_columns].copy()

    d.columns = [
        "location",
        "area",
        "bhk",
        "baths",
        "floor",
        "furn",
        "rent"
    ]

    # Check missing values
    if d.isnull().any().any():
        raise ValueError("Dataset contains missing values")

    # Validate furnishing categories
    if not set(d["furn"].unique()).issubset(set(FURN)):
        raise ValueError("Invalid furnishing category")

    return d


# Split dataset into training and testing sets
def split_data(d):

    # Group identical property records
    groups = d.groupby(
        list(d.columns[:-1])
    ).ngroup()

    # Configure train-test split
    split = GroupShuffleSplit(
        n_splits=1,
        test_size=0.2,
        random_state=42
    )

    # Generate training and testing indices
    train_idx, test_idx = next(
        split.split(d, groups=groups)
    )

    # Prevent overlapping property groups
    assert set(groups.iloc[train_idx]).isdisjoint(
        groups.iloc[test_idx]
    )

    return train_idx, test_idx

# Locality-based feature engineering
def calculate_locality_rates(d, train_idx):

    # Select training records only
    train_data = d.iloc[train_idx].copy()

    # Calculate rent per square foot
    train_data["rent_per_sqft"] = (
        train_data["rent"] / train_data["area"]
    )

    # Calculate median rent per square foot
    rates = (
        train_data.groupby("location")
        ["rent_per_sqft"]
        .median()
    )

    # Get all unique locality names
    names = sorted(d["location"].unique())

    # Verify every locality exists in training data
    assert set(rates.index) == set(names)

    return rates, names

# Main execution
# Main execution
if __name__ == "__main__":

    data = load_data()

    d = prepare_data(data)

    X = d.drop(columns=["rent"])

    y = d["rent"]

    train_idx, test_idx = split_data(d)

    X_train = X.iloc[train_idx]
    X_test = X.iloc[test_idx]

    y_train = y.iloc[train_idx]
    y_test = y.iloc[test_idx]

    # Calculate locality rates
    rates, names = calculate_locality_rates(
        d, train_idx
    )

    print("\nDATASET SPLITTING")

    print("Training Records:", len(train_idx))
    print("Testing Records:", len(test_idx))

    print("\nLOCALITY FEATURE ENGINEERING")

    print("Total Localities:", len(names))

    print("\nTop 10 Expensive Localities")

    print(
        rates.sort_values(
            ascending=False
        ).head(10).round(2)
    )

    print("\nSample Locality Rates")

    print(
        "Bandra West:",
        round(rates["Bandra West"], 2)
    )

    print(
        "Virar West:",
        round(rates["Virar West"], 2)
    )

    print("\nLocality rates calculated successfully!")