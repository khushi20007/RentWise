"""Train two rental models with a grouped holdout."""
import json
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error, r2_score
import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "RentWise-Mumbai-2023.csv"
FEATURES = ["locality_from_title", "area_sqft_assumed", "bhk",
            "bathrooms", "floor", "furnishing"]
TARGET = "monthly_rent_inr"
FURN = ["Unfurnished", "Semi-Furnished", "Furnished"]


def load_data():
    return pd.read_csv(DATA_PATH)


def prepare_data(data):
    d = data[FEATURES + [TARGET]].copy()
    d.columns = ["location", "area", "bhk", "baths", "floor", "furn", "rent"]
    if d.isnull().any().any() or not set(d.furn).issubset(FURN):
        raise ValueError("Check missing values and furnishing labels.")
    return d


def split_data(d):
    groups = d.groupby(list(d.columns[:-1])).ngroup()
    split = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    train_idx, test_idx = next(split.split(d, groups=groups))
    assert set(groups.iloc[train_idx]).isdisjoint(groups.iloc[test_idx])
    return train_idx, test_idx


def calculate_locality_rates(d, train_idx):
    train_data = d.iloc[train_idx].copy()
    train_data["rent_per_sqft"] = train_data["rent"] / train_data["area"]
    rates = train_data.groupby("location")["rent_per_sqft"].median()
    names = sorted(d["location"].unique())
    if set(rates.index) != set(names):
        raise ValueError("At least one locality has no training examples.")
    return rates, names


def encode(d, rates):
    if (d.area <= 0).any() or (d.rent <= 0).any():
        raise ValueError("Area and rent must be positive before taking logs.")
    x = np.column_stack([
        np.log(d.area), d.bhk, d.baths, d.floor, d.location.map(rates),
        *[d.furn == level for level in FURN]
    ])
    locations = pd.get_dummies(d.location).to_numpy(dtype=float)
    linear_x = np.column_stack([x[:, :4], x[:, 5:], locations])
    return x, linear_x, d.rent.to_numpy()

def evaluate(actual, predictions):
    return[
        round(mean_absolute_error(actual, predictions)),
        round(root_mean_squared_error(actual, predictions)),
        round(r2_score(actual,predictions),3)
    ]

def export_tree(tree, node =0):
    """Each branch stores column, threshold, left and right. Leaves hold log rent"""
    if tree.feature[node] < 0:
        return round(float(tree.value[node,0,0]), 7)
    return [int(tree.feature[node]), float(tree.threshold[node]),
            export_tree(tree, tree.children_left[node]), export_tree(tree,tree.children_right[node])]


def train(data):
    d = prepare_data(data)
    a, b = split_data(d)
    rates, names = calculate_locality_rates(d, a)
    x, linear_x, target = encode(d, rates)
    print("Forest inputs", x.shape, "Linear inputs", linear_x.shape)
    actual = target[b]
    linear = LinearRegression()
    linear.fit(linear_x[a], np.log(target[a]))
    linear_pred = np.exp(linear.predict(linear_x[b]))

    print("Linear predictions", len(linear_pred), linear_pred[:3].round())
    forest = RandomForestRegressor(n_estimators=48, max_depth=12, min_samples_leaf=5, random_state=42)
    forest.fit(x[a],np.log(target[a]))
    pred = np.exp(forest.predict(x[b]))

    print("Trees", len(forest.estimators_),"Predictions",len(pred))
    scores = [evaluate(actual, linear_pred), evaluate(actual, pred)]

    print("MAE / RMSE/ R2 ",scores)
    median_error = round(float(np.median(abs(actual - pred))))
    weights = forest.feature_importances_
    importance = [*weights[:5], sum(weights[5:])]
    print("Linear MAE minus forest MAE", scores[0][0] - scores[1][0])
    print("Forest median absolute error", median_error)
    print("Grouped importance", np.round(importance, 3))
    result = dict(
        cities=names, furn=FURN, rates=[rates[c] for c in names],
        scores=scores, n=len(d), train=len(a), test=len(b),
        importance=importance, median_error=median_error,
        trees=[export_tree(t.tree_) for t in forest.estimators_]
    )
    dest = ROOT / "static" / "model.json"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(result, separators=(",",":"),allow_nan=False), encoding="utf-8")
    print("Saved", dest)
    return result


if __name__ == "__main__":
    train(load_data())