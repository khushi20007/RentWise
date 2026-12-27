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


# Main execution
if __name__ == "__main__":

    data = load_data()

    d = prepare_data(data)

    # Separate features and target
    X = d.drop(columns=["rent"])

    y = d["rent"]

    # Split dataset
    train_idx, test_idx = split_data(d)

    X_train = X.iloc[train_idx]
    X_test = X.iloc[test_idx]

    y_train = y.iloc[train_idx]
    y_test = y.iloc[test_idx]

    # Display dataset splitting results
    print("\nDATASET SPLITTING")

    print("Total Records:", len(d))

    print("\nTRAINING DATA")
    print("X_train:", X_train.shape)
    print("y_train:", y_train.shape)

    print("\nTESTING DATA")
    print("X_test:", X_test.shape)
    print("y_test:", y_test.shape)

    print("\nSPLIT PERCENTAGE")

    print(
        "Training:",
        round(len(X_train) / len(d) * 100, 2),
        "%"
    )

    print(
        "Testing:",
        round(len(X_test) / len(d) * 100, 2),
        "%"
    )

    print("\nDataset split successfully!")
