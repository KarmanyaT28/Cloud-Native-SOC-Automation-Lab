# SOC IOC Enrichment Pipeline

## Overview

This project is a mini SOC automation workflow that reads Indicators of Compromise (IOCs), identifies their type, assigns risk scores, stores enrichment results in a SQLite database, and prepares the workflow for Docker, Jenkins, Airflow, Kubernetes, AWS, and GCP integration.

This is part of a larger Cloud-Native SOC Automation Lab portfolio.

---


## Tech Stack

- Python: IOC parsing, classification, and enrichment logic
- Shell: automation wrapper
- SQLite: local enrichment result storage
- Docker: containerized execution
- Jenkins: CI/CD pipeline validation
- Airflow: scheduled SOC workflow
- Kubernetes: CronJob deployment
- AWS/GCP: cloud deployment extension notes

---

## Project Structure

```text
soc-ioc-enrichment-pipeline/
├── app/
│   └── main.py
├── scripts/
│   └── run.sh
├── db/
│   └── schema.sql
├── sample_data/
│   └── iocs.txt
├── output/
│   └── ioc_results.db
├── docker/
│   └── Dockerfile
├── jenkins/
│   └── Jenkinsfile
├── airflow/
│   └── ioc_enrichment_dag.py
├── k8s/
│   └── cronjob.yaml
├── cloud/
│   ├── aws_config.md
│   └── gcp_config.md
├── requirements.txt
└── README.md
