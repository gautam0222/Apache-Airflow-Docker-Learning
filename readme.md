# Apache Airflow - First DAG

## Overview
This repository documents my first hands-on experience with **Apache Airflow** using **Docker**. The project focuses on setting up Airflow locally, understanding its architecture, and creating and executing a simple DAG (Directed Acyclic Graph).

---

## Tech Stack

- Apache Airflow
- Docker Desktop
- Docker Compose
- Python 3
- PostgreSQL (Airflow Metadata Database)

---

## Project Objectives

- Set up Apache Airflow using Docker Compose
- Understand the core Airflow components
- Create and run a basic DAG
- Explore the Airflow UI
- Learn how tasks are scheduled and executed

---

## Airflow Architecture

The Docker-based setup includes the following services:

- **Airflow Webserver** – Provides the Airflow UI
- **Airflow Scheduler** – Schedules and triggers tasks
- **Airflow Worker** – Executes tasks
- **Airflow Triggerer** – Handles deferred tasks
- **Airflow DAG Processor** – Parses DAG files
- **PostgreSQL** – Stores Airflow metadata
- **Redis** – Message broker for task execution

---

## Project Structure

```text
Apache_Airflow/
│
├── dags/
│   └── first_dag.py
│
├── logs/
├── plugins/
├── config/
│
├── docker-compose.yaml
├── .env
└── README.md
```

---

## First DAG

The first DAG contains a simple Python task that prints a message when executed.

### Concepts Used

- DAG
- PythonOperator
- Tasks
- Scheduling
- Airflow UI

---

## Running the Project

### Start Airflow

```bash
docker compose up -d
```

### Verify Containers

```bash
docker ps
```

### Stop Airflow

```bash
docker compose down
```

---

## Access Airflow UI

Open:

```text
http://localhost:8080
```

Default credentials:

```text
Username: airflow
Password: airflow
```

---

## What I Learned

- Basics of Docker and Docker Compose
- Airflow architecture and components
- Creating DAGs using Python
- Running workflows through the Airflow UI
- Understanding task execution and scheduling

---

## Future Enhancements

- Multi-task ETL pipelines
- PostgreSQL integration
- CSV ingestion using Pandas
- XCom communication between tasks
- Error handling and retries
- Data quality validation workflows

---

## Author

**Gautam Sukhani**

Aspiring Data Engineer exploring workflow orchestration, data pipelines, and modern data engineering tools.
