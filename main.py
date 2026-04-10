from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.feature_engineering import create_features
from src.train import train_model
from src.predict import make_predictions
from src.visualize import plot_results

def main():
    df = load_data("data/AEP_hourly.csv")
    df = preprocess_data(df)
    df = create_features(df)

    model, X_test, y_test = train_model(df)
    predictions = make_predictions(model, X_test, y_test)

    plot_results(y_test, predictions)

if __name__ == "__main__":
    main()