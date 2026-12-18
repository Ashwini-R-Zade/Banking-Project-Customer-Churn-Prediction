# Project Methodology

## 1. Introduction

This project follows a structured data engineering and machine learning methodology to develop a customer churn prediction platform.

## 2. Data Ingestion

Source datasets include:

- Customers
- Billing Transactions
- Usage Events
- Support Tickets
- Churn Labels

Azure Data Factory is used for data ingestion, with Azure Data Lake Storage Gen2 serving as the central data lake.

## 3. Data Processing

Data is processed using Azure Databricks and PySpark.

The Medallion Architecture is implemented through three layers:

### Bronze Layer
- Store raw ingested data.
- Preserve source records.

### Silver Layer
- Clean and standardise data.
- Handle missing values and duplicates.
- Apply validation rules.
- Support incremental processing.

### Gold Layer
- Integrate customer-level information.
- Prepare Customer 360 datasets.
- Create analytical datasets for reporting and machine learning.

## 4. Feature Engineering

Customer-level features are developed to represent revenue, engagement, support interactions and loyalty.

Examples include RevenuePerDay, RevenuePerLogin, TicketsPerLogin, ComplaintRatio and EngagementScore.

## 5. Machine Learning

The following classification algorithms are evaluated:

- Decision Tree
- Random Forest
- Logistic Regression

The models are evaluated using accuracy, precision, recall and F1 score.

## 6. Business Intelligence

Power BI is used to visualise customer behaviour, revenue patterns, engagement and churn-related insights.

## 7. Workflow Orchestration

Apache Airflow and Docker Compose support the organisation and orchestration of pipeline workflows.

## 8. Methodology Outcome

The methodology provides a structured approach to transforming source data into business-ready datasets and predictive customer analytics.
