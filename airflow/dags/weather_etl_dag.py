from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import subprocess

def run_producer():
    subprocess.run(["python3", "/path/to/kafka/producer.py"])

def run_consumer():
    subprocess.run(["python3", "/path/to/kafka/consumer.py"])

dag = DAG('weather_pipeline', start_date=datetime(2025,10,7), schedule_interval='@hourly')

t1 = PythonOperator(task_id='producer', python_callable=run_producer, dag=dag)
t2 = PythonOperator(task_id='consumer', python_callable=run_consumer, dag=dag)

t1 >> t2
