import os
import sys
from datetime import datetime
import pandas as pd
from airflow import DAG
# Updated import to remove Deprecation Warning
from airflow.providers.standard.operators.python import PythonOperator

# Tell Airflow where your scripts are
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from scripts.extract import extract
from scripts.transform import transform_data
from scripts.load import load

def extract_task(**context):
    # Call the script function (which now takes no arguments)
    file_path = extract()
    
    # Push the result to XCom
    ti = context['ti']
    ti.xcom_push(key='raw_path', value=file_path)

def transform_task(**context):
    ti = context['ti']
    # Pull the path from the 'extract' task
    file_path = ti.xcom_pull(task_ids='extract', key='raw_path')
    
    if not file_path:
        raise ValueError("Could not find raw_path in XCom!")

    df = pd.read_csv(file_path)
    
    # Run cleaning logic
    transformed_df = transform_data(df)

    # Save and push path for Load task
    transformed_path = "/opt/airflow/data/raw/transformed_data.csv"
    transformed_df.to_csv(transformed_path, index=False)
    ti.xcom_push(key='transformed_path', value=transformed_path)

def load_task(**context):
    ti = context['ti']
    # Pull the path from the 'transform' task
    transformed_path = ti.xcom_pull(task_ids='transform', key='transformed_path')
    
    if not transformed_path:
        raise ValueError("Could not find transformed_path in XCom!")

    df = pd.read_csv(transformed_path)
    load(df)

with DAG(
    dag_id="new_vehicle_test",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False
) as dag:

    # Use provide_context=True (default in newer Airflow, but good to keep in mind)
    extract_op = PythonOperator(
        task_id="extract", 
        python_callable=extract_task
    )

    transform_op = PythonOperator(
        task_id="transform", 
        python_callable=transform_task
    )

    load_op = PythonOperator(
        task_id="load", 
        python_callable=load_task
    )

    extract_op >> transform_op >> load_op