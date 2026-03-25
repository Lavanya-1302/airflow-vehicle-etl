import os
import pandas as pd

def load(df):
    output_dir = "/opt/airflow/data/final"
    output_path = os.path.join(output_dir, "loaded_data.csv")

    if not os.path.exists(output_dir):
        print(f"Directory {output_dir} does not exist. Creating it...")
        os.makedirs(output_dir, exist_ok=True)

    df.to_csv(output_path, index=False)
    print("Data successfully loaded to:", output_path)