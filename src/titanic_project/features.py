from pathlib import Path
from titanic_project.data_cleaning import data_cleaning
import pandas as pd

def feature_engineering():
    df=data_cleaning()

    #[1]
    df["Cabin_Known"] = df["Cabin"].notna().astype(int)

    #[2]
    df["Deck"] = (
    df["Cabin"]
    .str.extract(r"^([A-Za-z])", expand=False)
    .fillna("Unknown")
    )

    #[3]
    df["FamilySize"] = df["SibSp"] + df["Parch"] + 1   # +1 عشان الشخص نفسه

   
    #[4]
    df["FamilyGroup"] = pd.cut(
    df["FamilySize"],
    bins=[0, 1, 4, float("inf")],
    labels=["Alone", "Small Family", "Large Family"]
)

   #[5]
    age_bins = [0, 12, 18, 30, 45, 60, float("inf")]
    age_labels = [
        "0–12", "13–18", "19–30",
        "31–45", "46–60", "60+"
    ]
    df["Age_group"] = pd.cut(
        df["Age"],
        bins=age_bins,
        labels=age_labels,
        include_lowest=True
    )


   # [6] Fare Group
    # df["Fare_group"] = pd.qcut(
    # df["Fare"],
    # q=4,
    # labels=["Low", "Medium", "High", "Very High"]
    #  )

    return df

def create_fare_group(X_train, X_test):
    labels = ["Low", "Medium", "High", "Very High"]

    fare_bins = (
        X_train["Fare"]
        .quantile([0, 0.25, 0.50, 0.75, 1])
        .unique()
    )

    X_train = X_train.copy()
    X_test = X_test.copy()

    X_train["Fare_group"] = pd.cut(
        X_train["Fare"],
        bins=fare_bins,
        labels=labels,
        include_lowest=True
    )

    X_test["Fare_group"] = pd.cut(
        X_test["Fare"],
        bins=fare_bins,
        labels=labels,
        include_lowest=True
    )

    return X_train, X_test, fare_bins
