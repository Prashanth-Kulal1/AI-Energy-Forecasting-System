import pandas as pd

def load_data(path):
    # Load dataset
    df = pd.read_csv(path)

    # Convert columns
    df['timestamp'] = pd.to_datetime(df['Datetime'])
    df['consumption'] = df['AEP_MW']

    # Keep only required columns
    df = df[['timestamp', 'consumption']]

    # Sort by time
    df = df.sort_values('timestamp')

    return df