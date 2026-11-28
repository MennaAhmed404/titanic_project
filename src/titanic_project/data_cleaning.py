from pathlib import Path
from titanic_project.dataset import read_data

def data_cleaning():
    df=read_data()

    df=df.drop(columns=['PassengerId'])

    df=df.dropna(subset=['Embarked'])


    return df

