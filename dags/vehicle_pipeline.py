from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import pandas as pd
import logging
import os 
import requests

# 1. SETUP LOGGING
logger = logging.getLogger("airflow.task")

# --- CONFIGURATION ---
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1483722900849823816/d5t4oXaiTr9ABb3g4fJOgobaV_B6OC18vq4DDXkH93FgPCtPRLHgjTsLLhXtpJhsYuxl"

# --- DISCORD FUNCTIONS ---

def send_discord_failure(context):
    """Background callback for unexpected task failures"""
    try:
        ti = context.get('task_instance')
        payload = {
            "username": "Airflow Bot",
            "embeds": [{
                "title": "❌ Task Failure",
                "color": 15158528,
                "description": f"Task **{ti.task_id}** failed in DAG **{ti.dag_id}**."
            }]
        }
        requests.post(DISCORD_WEBHOOK_URL, json=payload, timeout=10)
    except Exception as e:
        logger.error(f"Discord Alert Failed: {e}")

def manual_discord_success_alert(**context):
    """Task-based success notification"""
    try:
        dag_id = context['dag'].dag_id
        payload = {
            "username": "Airflow Bot",
            "embeds": [{
                "title": "✅ Pipeline Success",
                "color": 3066993,
                "description": f"The data cleaning is complete. DAG **{dag_id}** is now finished.",
                "timestamp": datetime.utcnow().isoformat()
            }]
        }
        response = requests.post(DISCORD_WEBHOOK_URL, json=payload, timeout=10)
        if response.status_code != 204:
            logger.error(f"Discord returned code {response.status_code}")
    except Exception as e:
        logger.error(f"Manual Discord Alert Failed: {e}")

# --- DATA CLEANING LOGIC ---

def automated_cleaning_logic():
    input_file = '/opt/airflow/data/raw/extracted_data.csv'
    output_file = f'/opt/airflow/data/final/cleaned_data_{datetime.now().strftime("%Y%m%d")}.csv'
    
    if os.path.exists(input_file):
        df = pd.read_csv(input_file)
        df.dropna(inplace=True) 
        df['car_age'] = 2026 - df['year']
        df.to_csv(output_file, index=False)
        logger.info(f"SUCCESS: {len(df)} rows saved.")
    else:
        raise FileNotFoundError(f"Missing input file: {input_file}")

# --- DAG DEFINITION ---

default_args = {
    'owner': 'airflow',
    'retries': 1,
    'retry_delay': timedelta(minutes=2),
    'on_failure_callback': send_discord_failure,
}

with DAG(
    dag_id='milestone_3_two_tasks',
    default_args=default_args,
    start_date=datetime(2026, 3, 1),
    schedule='@daily', 
    catchup=False
) as dag:

    # TASK 1: Automation / Cleaning
    run_cleaning = PythonOperator(
        task_id='automated_cleaning_task',
        python_callable=automated_cleaning_logic
    )

    # TASK 2: Discord Success Alert
    # Removed provide_context=True as it causes errors in newer Airflow versions
    send_alert = PythonOperator(
        task_id='send_discord_alert_task',
        python_callable=manual_discord_success_alert
    )

    # Define the dependency
    run_cleaning >> send_alert