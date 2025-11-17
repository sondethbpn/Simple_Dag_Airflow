from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

# ---- Task Functions ----
def extracting_data():
    print("🔹 Extracting patient data from patient_data.csv...")

def transforming_data():
    print("🧹 Transforming data: filling missing values, cleaning errors...")

def loading_database():
    print("💾 Loading cleaned data into healthcare_cleaned.csv...")

def notifying_doctor():
    print("📧 Notifying doctor: sending completion email...")

def generating_diagnosis_report():
    print("📊 Generating final diagnosis report...")

# ---- Default DAG Arguments ----
default_args = {
    'owner': 'admin',
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

# ---- Define DAG ----
with DAG(
    dag_id='healthcare_env_etl',
    default_args=default_args,
    description='Healthcare ETL process with notification and report generation',
    schedule='@daily',  # ✅ new argument in Airflow 3.x
    start_date=datetime(2025, 10, 14),
    catchup=False,
    tags=['ETL', 'Healthcare'],
) as dag:

    # Define Tasks
    t1_extract = PythonOperator(
        task_id='extracting_data',
        python_callable=extracting_data
    )

    t2_transform = PythonOperator(
        task_id='transforming_data',
        python_callable=transforming_data
    )

    t3_load = PythonOperator(
        task_id='loading_database',
        python_callable=loading_database
    )

    t4_notify = PythonOperator(
        task_id='notifying_doctor',
        python_callable=notifying_doctor
    )

    t5_report = PythonOperator(
        task_id='generating_diagnosis_report',
        python_callable=generating_diagnosis_report
    )

    # ---- Set Task Dependencies ----
    t1_extract >> t2_transform >> t3_load >> t4_notify >> t5_report
