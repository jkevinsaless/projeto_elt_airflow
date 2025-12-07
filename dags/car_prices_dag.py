from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.utils.dates import days_ago

default_args = {
    'owner': 'aluno',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
}

# Define a DAG
with DAG(
    'elt_projeto_final',  # Nome que aparece no Airflow
    default_args=default_args,
    description='Pipeline ELT Car Prices - Bronze/Silver/Gold',
    schedule_interval=None, # Só roda quando voce aperta o Play
    start_date=days_ago(1),
    catchup=False,
    tags=['eng_dados'],
) as dag:

    # Tarefa 1: Extração (Simbólica, pois o arquivo já está lá, mas validamos)
    t1 = BashOperator(
        task_id='check_bronze_file',
        bash_command='ls -l /opt/airflow/data/bronze/car_prices.csv'
    )

    # Tarefa 2: Roda o script que limpa os dados (Bronze -> Silver)
    t2 = BashOperator(
        task_id='bronze_to_silver',
        bash_command='python /opt/airflow/src/bronze_to_silver.py'
    )

    # Tarefa 3: Roda o script de KPIs (Silver -> Gold)
    t3 = BashOperator(
        task_id='silver_to_gold',
        bash_command='python /opt/airflow/src/silver_to_gold.py'
    )

    # Define a ordem de execução
    t1 >> t2 >> t3