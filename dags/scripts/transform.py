import pandas as pd
import numpy as np

def transform_data(df):
    # 1. Cleaning
    df_cleaned = df.drop_duplicates().copy()

    # 2. Fill Missing
    df_cleaned = df_cleaned.fillna({
        'selling_price': 0,
        'km_driven': 0,
        'fuel': 'unknown'
    })

    # 3. Feature Engineering
    # Adding a small constant to avoid division by zero
    df_cleaned['price_per_km'] = (df_cleaned['selling_price'] / (df_cleaned['km_driven'] + 0.0001)).round(2)
    df_cleaned['car_age'] = 2026 - df_cleaned['year']

    return df_cleaned