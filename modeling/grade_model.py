import xgboost as xgb
import numpy as np

def train_grade(X, y):
    classes = np.unique(y)

    if len(classes) < 2:
        raise ValueError(
            f"Need at least 2 classes to train classifier. Found classes: {classes}"
        )

    model = xgb.XGBClassifier(
        n_estimators=500,
        max_depth=6,
        learning_rate=0.01,
        eval_metric="logloss"
    )
    model.fit(X, y)
    return model

