\# 🚀 RetailFlow — End-to-End Retail Data Engineering Pipeline



RetailFlow is an end-to-end retail data engineering pipeline built to extract, transform, validate, and load retail data into PostgreSQL using Python, Pandas, SQLAlchemy, Apache Airflow, and Docker.



The project demonstrates a complete ETL workflow with automated orchestration, data validation, containerization, and database storage.



\---



\## 🏗️ Architecture

Raw Retail Data
      |
     v
   Extract
      |
      v
  Transform
      |
      v
   Validate
      |
      v
     Load
      |
      v
  PostgreSQL



🔄 Pipeline Workflow

The RetailFlow pipeline follows four main stages:

1. Extract
Reads retail datasets from the source data directory.

2. Transform
Cleans and transforms the datasets using Python and Pandas.

3. Validate
Performs data-quality validation before the data is loaded into the database.

4. Load
Loads the processed datasets into PostgreSQL.
Apache Airflow orchestrates the complete workflow and manages task dependencies.

📊 Datasets

RetailFlow processes the following datasets:

Customers

Orders

Order Items

Payments

Products



Processed files include:



customers_clean.csv

orders_clean.csv

order_items_clean.csv

payments_clean.csv

products_clean.csv

🛠️ Tech Stack

Technology	Purpose

Python	ETL and data processing

Pandas	Data cleaning and transformation

SQLAlchemy	Database connectivity

PostgreSQL	Data storage

Apache Airflow	Workflow orchestration

Docker	Containerization

Docker Compose	Multi-container environment

Git & GitHub Version control

📁 Project Structure

RetailFlow/

│

├── airflow/

│   ├── config/

│   ├── dags/

│   │   └── retailflow_pipeline.py

│   ├── logs/

│   └── plugins/

│

├── src/

│   ├── extract.py

│   ├── transform.py

│   ├── validate.py

│   └── load.py

│

├── Data/

│   ├── raw/

│   └── processed/

│

├── Dockerfile

├── docker-compose.yaml

├── requirements.txt

├── .gitignore

└── README.md

⚙️ How to Run

1. Clone the repository

git clone https://github.com/Omika-somvanshi/RetailFlow.git

cd RetailFlow

2. Start Docker services

docker compose up -d

3. Check running containers

docker compose ps
The Airflow services, PostgreSQL, and Redis should be running.


4. Verify the Airflow DAG
docker exec airflow-airflow-worker-1 airflow dags list

Look for:



retailflow_pipeline

5. Trigger the pipeline



Open the Airflow web interface and trigger the retailflow\_pipeline DAG manually.



🗄️ PostgreSQL Database



The pipeline loads processed data into PostgreSQL.



Main tables:



customers

orders

order_items

payments

products



The project also supports analytical database objects such as the order\_summary view.



☁️ Apache Airflow



The main DAG is:



retailflow_pipeline



The workflow consists of:



extract

 ↓

transform

  ↓

validate

  ↓

load


Airflow provides:

Task orchestration

Task dependencies

Pipeline monitoring

Execution logs

Failure detection

Manual triggering

Workflow scheduling

🐳 Docker Environment

RetailFlow runs in a containerized environment using Docker Compose.

The environment includes:

Airflow API Server

Airflow Scheduler

Airflow Worker

Airflow DAG Processor

Airflow Triggerer

PostgreSQL

Redis



Docker makes the development environment reproducible and easier to manage.

🎯 Project Objectives

RetailFlow was built to demonstrate practical data engineering concepts:

End-to-end ETL pipeline development

Data cleaning and transformation

Data validation

PostgreSQL database loading

Workflow orchestration with Apache Airflow

Docker-based infrastructure

Reproducible data processing

Version control using Git and GitHub

🚀 Future Improvements



Planned improvements include:



Incremental data loading

Advanced data-quality checks

Pipeline failure alerts

Better monitoring and logging

Analytical SQL queries

Power BI dashboard integration

Cloud deployment

Automated testing

👩‍💻 Author

Omika Somvanshi

GitHub: https://github.com/Omika-somvanshi/RetailFlow

