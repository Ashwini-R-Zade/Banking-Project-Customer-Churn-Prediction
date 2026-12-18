# Apache Airflow – Workflow Orchestration

## Overview

This folder contains the Apache Airflow orchestration components for the Banking Customer Churn Prediction project.

Apache Airflow is used to organise and manage data pipeline workflows.

## Technology Stack

- Apache Airflow
- Python
- Docker Compose
- Azure Databricks
- PySpark

## Workflow Responsibilities

- Define pipeline workflows using DAGs.
- Manage task dependencies.
- Support scheduled workflow execution.
- Monitor task status and execution logs.
- Configure retries and failure handling.

## Folder Structure

```text
airflow/
├── README.md
├── dags/
│   └── .gitkeep
└── plugins/
    └── .gitkeep
```

## Implementation

Airflow DAG files, configuration and supporting orchestration code will be maintained in this directory.

**Note:** This folder documents the orchestration design. Actual execution and scheduling should be verified against the implemented DAGs.
