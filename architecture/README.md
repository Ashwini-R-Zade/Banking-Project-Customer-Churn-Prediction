
# System Architecture – Banking Customer Churn Prediction

## 1. Overview

This document describes the end-to-end system architecture of the Banking Customer Churn Prediction and Retention Analytics Platform.

The architecture integrates cloud-based data ingestion, distributed data processing, data storage, machine learning and business intelligence.

## 2. Architecture Components

| Component | Technology | Responsibility |
|---|---|---|
| Data Sources | SQL Server, CSV | Source data |
| Data Ingestion | Azure Data Factory | Data ingestion |
| Data Lake | Azure Data Lake Storage Gen2 | Centralised storage |
| Data Processing | Azure Databricks, PySpark | Data transformation |
| Storage Format | Delta Lake | Reliable data storage |
| Orchestration | Apache Airflow, Docker Compose | Workflow orchestration |
| Machine Learning | PySpark MLlib | Churn prediction |
| Visualisation | Power BI | Business reporting |

## 3. End-to-End Data Flow

1. Data is collected from customer, billing, usage, support and churn datasets.
2. Azure Data Factory handles data ingestion.
3. Raw data is stored in Azure Data Lake Storage Gen2.
4. Databricks processes data using Medallion Architecture.
5. Bronze, Silver and Gold layers organise data at different processing stages.
6. Feature engineering prepares customer-level attributes.
7. Machine learning models predict customer churn.
8. Power BI presents analytical insights and reporting.

## 4. Medallion Architecture

### Bronze Layer
Stores ingested raw data.

### Silver Layer
Contains cleaned, validated and standardised data.

### Gold Layer
Contains integrated, business-ready analytical datasets, including Customer 360.

## 5. Machine Learning Workflow

The Gold dataset is transformed into machine learning features. Decision Tree, Random Forest and Logistic Regression models are trained and evaluated to compare predictive performance.

## 6. Architecture Diagram

The architecture diagram will be maintained in this folder:

`customer_retention_architecture.png`

## 7. Design Objective

The architecture is designed to demonstrate a modular, scalable and maintainable data engineering and machine learning workflow for banking customer retention analytics.
