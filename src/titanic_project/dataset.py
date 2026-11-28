import pandas as pd
from pathlib import Path
from titanic_project.paths import DATA_PATH

def read_data():
    df = pd.read_csv(DATA_PATH)

    for col in df.select_dtypes(include='object').columns:
        df[col]=df[col].map(lambda x:x.strip() if isinstance(x,str) else x)

    return df