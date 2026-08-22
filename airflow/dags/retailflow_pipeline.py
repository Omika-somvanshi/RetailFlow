from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import subprocess


def extract():
    print("🚀 Starting EXTRACT...")
    subprocess.run(
        ["python", "/opt/airflow/src/extract.py"],
        check=True
    )
    print("✅ EXTRACT completed")


def transform():
    print("🔄 Starting TRANSFORM...")
    subprocess.run(
        ["python", "/opt/airflow/src/transform.py"],
        check=True
    )
    print("✅ TRANSFORM completed")


def validate():
    print("🔍 Starting VALIDATE...")
    subprocess.run(
        ["python", "/opt/airflow/src/validate.py"],
        check=True
    )
    print("✅ VALIDATE completed")


def load():
    print("🗄️ Starting LOAD...")
    subprocess.run(
        [
            "python",
            "-c",
            "import sys; sys.path.append('/opt/airflow/src'); import load"
        ],
        check=True
    )
    print("✅ LOAD completed")


with DAG(
    dag_id="retailflow_pipeline",
    start_date=datetime(2026, 8, 22),
    schedule=None,
    catchup=False,
) as dag:

    extract_task = PythonOperator(
        task_id="extract",
        python_callable=extract,
    )

    transform_task = PythonOperator(
        task_id="transform",
        python_callable=transform,
    )

    validate_task = PythonOperator(
        task_id="validate",
        python_callable=validate,
    )

    load_task = PythonOperator(
        task_id="load",
        python_callable=load,
    )

    extract_task >> transform_task >> validate_task >> load_task