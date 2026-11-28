import joblib
from sklearn.model_selection import train_test_split
from titanic_project.features import (
    feature_engineering,
    create_fare_group
)
from titanic_project.pipeline import build_model
from titanic_project.paths import PROJECT_ROOT,artifacts_dir

def main():
    # 1. Load data and create features
    df = feature_engineering()

    X = df.drop(columns=["Survived"]).copy()
    y = df["Survived"].copy()

    # 2. Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # 3. Create Fare groups using training data boundaries
    X_train, X_test, fare_bins = create_fare_group(
        X_train, X_test
    )

    # 4. Build the final model
    model = build_model()

    # 5. Train the model
    model.fit(X_train, y_train)

    # 6. Save model and Fare boundaries
    artifact = {
        "model": model,
        "fare_bins": fare_bins,
        "fare_labels": ["Low", "Medium", "High", "Very High"]
    }

    artifact_path = artifacts_dir / "titanic_survival_artifact.joblib"

    joblib.dump(artifact, artifact_path)

    print("Model training completed successfully.")
    print(f"Model saved to: {artifact_path}")


if __name__ == "__main__":
    main()
