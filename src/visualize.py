import matplotlib.pyplot as plt

def plot_results(actual, predicted):
    plt.figure(figsize=(12,6))

    plt.plot(actual.values, label="Actual")
    plt.plot(predicted, label="Predicted")

    plt.title("Energy Consumption Forecasting")
    plt.xlabel("Time")
    plt.ylabel("Energy (MW)")
    plt.legend()

    plt.savefig("images/result.png")
    plt.show()