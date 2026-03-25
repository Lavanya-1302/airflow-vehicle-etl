import pandas as pd
import os

def extract():
    print("EXTRACT FUNCTION IS UPDATED")

    # Paths inside your Docker container
    input_path = "/opt/airflow/data/raw/trips.csv"
    output_path = "/opt/airflow/data/raw/extracted_data.csv"

    # Ensure the directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    df = pd.read_csv(input_path)
    df.to_csv(output_path, index=False)
    
    # Just return the path; the DAG task will handle the XCom push
    return output_path