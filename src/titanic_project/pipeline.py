from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


NUMERICAL_FEATURES = [
    "Pclass",
    "Age",
    "Fare",
    "Cabin_Known",
    "FamilySize",
]

CATEGORICAL_FEATURES = [
    "Sex",
    "Deck",
    "Embarked",
    "FamilyGroup",
    "Age_group",
    "Fare_group",
]


def build_preprocessor():
    """Build the preprocessing steps used by the final Titanic model."""
    numerical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("num", numerical_transformer, NUMERICAL_FEATURES),
            ("cat", categorical_transformer, CATEGORICAL_FEATURES),
        ]
    )


def build_model():
    """Build Logistic Regression with the best parameters from the notebook."""
    return Pipeline(
        steps=[
            ("preprocessor", build_preprocessor()),
            (
                "classifier",
                LogisticRegression(
                    C=1,
                    solver="liblinear",
                    class_weight=None,
                    max_iter=1000,
                ),
            ),
        ]
    )
