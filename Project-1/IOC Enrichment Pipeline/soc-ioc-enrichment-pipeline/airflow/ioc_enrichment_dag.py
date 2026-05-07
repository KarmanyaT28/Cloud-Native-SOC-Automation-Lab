from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator


default_args = {
    "owner": "soc-team",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}


with DAG(
    dag_id="soc_ioc_enrichment_pipeline",
    default_args=default_args,
    description="Scheduled SOC IOC enrichment workflow",
    start_date=datetime(2026, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["soc", "ioc", "threat-intel", "automation"],
) as dag:

    run_ioc_enrichment = BashOperator(
        task_id="run_ioc_enrichment_engine",
        bash_command="cd /opt/airflow/projects/soc-ioc-enrichment-pipeline && ./scripts/run.sh",
    )

    validate_output = BashOperator(
        task_id="validate_output_database",
        bash_command="test -f /opt/airflow/projects/soc-ioc-enrichment-pipeline/output/ioc_results.db",
    )

    run_ioc_enrichment >> validate_output
