def create_features(df):
    df['hour'] = df['timestamp'].dt.hour
    df['day'] = df['timestamp'].dt.day
    df['month'] = df['timestamp'].dt.month

    df['lag1'] = df['consumption'].shift(1)
    df['lag2'] = df['consumption'].shift(2)

    df = df.dropna()
    return df