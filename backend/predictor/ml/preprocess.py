import numpy as np
import pandas as pd


def preprocess_input(payload, feature_cols):
    """Convert raw JSON payload into model-ready feature array.

    Expected keys in payload:
      pclass, sex, age, sibsp, parch, fare, embarked
    """
    pclass = int(payload.get('pclass', 3))
    sex_raw = payload.get('sex', 'male')
    sex = 0 if sex_raw == 'male' else 1
    age = float(payload.get('age', 30))
    sibsp = int(payload.get('sibsp', 0))
    parch = int(payload.get('parch', 0))
    fare = float(payload.get('fare', 32))
    embarked = payload.get('embarked', 'S')

    base = {
        'Pclass': pclass,
        'Sex': sex,
        'Age': age,
        'SibSp': sibsp,
        'Parch': parch,
        'Fare': fare,
        'Embarked_C': 1 if embarked == 'C' else 0,
        'Embarked_Q': 1 if embarked == 'Q' else 0,
        'Embarked_S': 1 if embarked == 'S' else 0,
    }

    # Build row respecting training feature order
    row = [base.get(col, 0) for col in feature_cols]
    return np.array([row])
