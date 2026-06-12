from airflow import DAG  # type: ignore[import-not-found]
from airflow.operators.python import PythonOperator  # type: ignore[import-not-found]
from datetime import datetime

def hello():
    print("Hello Docker Airflow")

with DAG(
    dag_id="first_dag",
    start_date=datetime(2025,1,1),
    schedule="@daily",
    catchup=False
) as dag:

    task1 = PythonOperator(
        task_id="hello_task",
        python_callable=hello
    )