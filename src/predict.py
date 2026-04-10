import pandas as pd
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

def make_predictions(model, X_test, y_test):
    predictions = model.predict(X_test)

    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    r2 = r2_score(y_test, predictions)

    print(f"RMSE: {rmse}")
    print(f"R2 Score: {r2}")

    # Save predictions
    results = pd.DataFrame({
        "Actual": y_test.values,
        "Predicted": predictions
    })

    results.to_csv("outputs/predictions.csv", index=False)

    return predictions