from pathlib import Path
from xml.parsers.expat import model

# Project root: the directory containing pyproject.toml
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Main directories
SRC_DIR = PROJECT_ROOT / "src"
DATA_DIR = PROJECT_ROOT / "data"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
REPORTS_DIR = PROJECT_ROOT / "reports"

# Figure and insights directories
FIGURES_DIR = REPORTS_DIR / "figures"
INSIGHTS_DIR = REPORTS_DIR / "insights"

# Dataset
DATA_PATH = DATA_DIR / "Titanic-Dataset.csv"

# artifact Directory
artifacts_dir = PROJECT_ROOT / "artifacts"
artifacts_dir.mkdir(parents=True, exist_ok=True)
artifact_path = artifacts_dir / "titanic_survival_artifact.joblib"


