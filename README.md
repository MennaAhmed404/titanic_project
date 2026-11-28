# 🚢 Titanic Survival Prediction

An end-to-end machine learning project that predicts whether a Titanic passenger survived, using cleaned data, engineered features, and a tuned Logistic Regression pipeline.

**Final result: 83.7% accuracy** and **0.79 F1 (survivors)** on a held-out test set.

---

## 📌 Overview

| Item | Details |
|------|---------|
| Task | Binary classification (survived / did not survive) |
| Dataset | Titanic dataset, 891 passengers, 12 columns (`Titanic-Dataset.csv`) |
| Target balance | 38.2% survived / 61.8% did not (imbalance ratio ≈ 1.61) |
| Final model | Logistic Regression inside a scikit-learn `Pipeline` |
| Validation | Stratified 80/20 split + 5-fold stratified cross-validation |

---

## 📂 Project Structure

```
titanic_project/
├── artifacts/
│   └── titanic_survival_artifact.joblib   # Trained model + Fare bin boundaries
├── data/
│   └── Titanic-Dataset.csv
├── notebooks/
│   ├── 01_overview_and_error_correction.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda.ipynb
│   ├── 04_model_comparison.ipynb
│   └── 05_final_evaluation.ipynb
├── reports/
│   ├── figures/                           # EDA plots (PNG)
│   └── insights/
├── src/titanic_project/
│   ├── paths.py                           # Central project paths
│   ├── dataset.py                         # Load data + strip whitespace
│   ├── data_cleaning.py                   # Drop PassengerId, drop missing Embarked
│   ├── features.py                        # Feature engineering + Fare grouping
│   ├── pipeline.py                        # Preprocessor + model definition
│   └── train_pipeline.py                  # Train and save the final model
├── decisions.txt
├── pyproject.toml
└── uv.lock
```

---

## ⚙️ Installation

The project is managed with [uv](https://docs.astral.sh/uv/).

```bash
git clone <repo-url>
cd titanic_project
uv sync
```

Place `Titanic-Dataset.csv` in the `data/` folder.

---

## ▶️ Usage

**Train the final model and save it to `artifacts/`:**

```bash
uv run python -m titanic_project.train_pipeline
```

**Load the saved model for predictions:**

```python
import joblib
from titanic_project.paths import artifact_path

artifact = joblib.load(artifact_path)
model = artifact["model"]            # Full preprocessing + classifier pipeline
fare_bins = artifact["fare_bins"]    # Fare boundaries learned from training data
fare_labels = artifact["fare_labels"]
```

> New data must go through the same feature engineering and Fare grouping (using the saved `fare_bins`) before calling `model.predict(...)`.

---

## 🔄 Workflow

### 1. Data Cleaning
- Dropped `PassengerId` (no predictive value).
- Dropped 2 rows with missing `Embarked` (0.2%), leaving **889** rows.
- `Age` (19.9% missing) is imputed with the **median** inside the pipeline.
- `Cabin` (77.1% missing) is not imputed; its missingness is kept as a signal instead.
- No duplicates found; `SibSp`, `Parch`, and `Fare` extremes were judged legitimate and kept.

### 2. Feature Engineering

| Feature | Description |
|---------|-------------|
| `Cabin_Known` | 1 if a cabin was recorded, else 0 |
| `Deck` | First letter of the cabin, or `Unknown` |
| `FamilySize` | `SibSp + Parch + 1` |
| `FamilyGroup` | Alone / Small Family (2–4) / Large Family (5+) |
| `Age_group` | 0–12, 13–18, 19–30, 31–45, 46–60, 60+ |
| `Fare_group` | Quartiles (Low → Very High), **computed on training data only** to avoid leakage |

### 3. Exploratory Data Analysis

Key findings (figures saved in `reports/figures/`):

- **Sex:** women survived at 74.0% vs. 18.9% for men.
- **Class:** survival fell from 62.6% (1st) to 47.3% (2nd) to 24.2% (3rd).
- **Fare:** survival rose steadily from 19.7% (Low) to 57.7% (Very High).
- **Cabin:** passengers with a recorded cabin survived at 66.7% vs. 30.0% without, partly reflecting passenger class.
- **Age:** children aged 0–12 had the highest survival (58.0%); passengers over 60 the lowest (19.1%).

### 4. Model Comparison

Three baselines were compared with the same preprocessing pipeline (median imputation + scaling for numeric features, most-frequent imputation + one-hot encoding for categorical ones).

| Model | Test Accuracy | CV Accuracy (5-fold) | CV F1 (5-fold) |
|-------|--------------:|---------------------:|---------------:|
| **Logistic Regression** | 0.843 | **0.806** | **0.744** |
| Random Forest | 0.826 | 0.797 | 0.736 |
| Decision Tree | 0.775 | 0.771 | 0.708 |

Logistic Regression won on cross-validated accuracy and F1, and is also the most interpretable.

### 5. Hyperparameter Tuning

`GridSearchCV` (5-fold, scored on F1) over `C`, `solver`, and `class_weight`.

Best parameters: `C=1`, `solver="liblinear"`, `class_weight=None`.

---

## 📊 Final Results

Evaluated on the held-out test set (178 passengers):

| Metric | Not Survived | Survived |
|--------|-------------:|---------:|
| Precision | 0.86 | 0.79 |
| Recall | 0.87 | 0.78 |
| F1-score | 0.87 | 0.79 |

**Overall accuracy: 0.837**

Confusion matrix:

|  | Predicted: Not Survived | Predicted: Survived |
|--|------------------------:|--------------------:|
| **Actual: Not Survived** | 96 | 14 |
| **Actual: Survived** | 15 | 53 |

**Most influential features** (Logistic Regression coefficients): large family size and being male push predictions toward *not survived*, while being female and being a child (0–12) push toward *survived*.

---

## 🛠️ Tech Stack

Python · Pandas · NumPy · Scikit-learn · Matplotlib · Seaborn · Joblib · Jupyter · uv

---

## 👤 Author

Menna Ahmed · [GitHub](https://github.com/MennaAhmed404/titanic_project.git)