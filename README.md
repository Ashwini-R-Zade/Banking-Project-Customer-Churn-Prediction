# Banking Project – Customer Churn Prediction

### End-to-End Banking Customer Retention Analytics Platform

An end-to-end banking customer retention analytics platform built using **Azure Data Factory, Azure Data Lake Storage Gen2, Azure Databricks, PySpark, Delta Lake, Apache Airflow, Machine Learning, and Power BI**.

The platform integrates customer information, billing transactions, usage activities, support interactions, and churn labels to build a unified customer analytics solution. It implements Medallion Architecture, customer-level feature engineering, machine learning model comparison, and interactive business intelligence reporting.

---

## 1. Project Overview

Customer churn is a major challenge for banks and financial institutions. Losing existing customers can affect revenue, customer lifetime value, and long-term business growth.

Understanding customer behaviour requires analysing multiple dimensions, including customer demographics, financial transactions, product usage, service interactions, and customer engagement.

This project develops an end-to-end customer retention analytics platform that transforms raw banking-related data into structured, business-ready analytical datasets.

The solution combines cloud-based data ingestion, distributed data processing, data quality validation, feature engineering, machine learning, workflow orchestration, and business intelligence.

The ultimate objective is to support data-driven customer retention strategies through customer churn analysis and predictive modelling.

## 2. Business Problem Statement

Banking organisations generate large volumes of customer-related data across multiple operational systems.

However, these datasets are often distributed across different sources, making it difficult to obtain a unified view of customer behaviour.

The key business challenges addressed by this project are:

- Customer information is distributed across multiple datasets.
- Customer transaction and usage behaviour needs to be analysed collectively.
- Support interactions may provide useful indicators of customer dissatisfaction.
- Identifying customers who may discontinue banking services is challenging.
- Business teams require consolidated customer analytics and reporting.
- Data quality and consistency must be maintained across processing stages.

### Proposed Solution

Develop a scalable customer analytics platform that integrates multiple datasets, creates a consolidated Customer 360 view, engineers meaningful customer features, compares machine learning classification models, and presents analytical insights through Power BI.

## 3. Project Objectives

1. Develop an end-to-end cloud-based data engineering pipeline.
2. Implement Medallion Architecture using Bronze, Silver, and Gold layers.
3. Integrate customer, billing, usage, support, and churn datasets.
4. Develop a consolidated Customer 360 master table.
5. Implement data quality checks and validation frameworks.
6. Support incremental data processing using Delta Lake MERGE operations.
7. Perform exploratory data analysis and feature engineering.
8. Train and compare machine learning classification algorithms.
9. Develop interactive Power BI dashboards.
10. Implement workflow orchestration and pipeline execution monitoring.

## 4. Technology Stack

| Category | Technologies |
|---|---|
| Cloud Platform | Microsoft Azure |
| Data Ingestion | Azure Data Factory |
| Cloud Storage | Azure Data Lake Storage Gen2 |
| Data Processing | Azure Databricks |
| Programming | Python, PySpark, SQL |
| Distributed Computing | Apache Spark |
| Data Architecture | Medallion Architecture |
| Data Storage Format | Delta Lake |
| Data Orchestration | Apache Airflow |
| Containerisation | Docker Compose |
| Machine Learning | PySpark MLlib |
| Classification Algorithms | Decision Tree, Random Forest, Logistic Regression |
| Business Intelligence | Microsoft Power BI |
| Data Analysis | Pandas, NumPy, Matplotlib |

## 5. High-Level System Architecture

The platform follows an end-to-end data engineering and machine learning architecture.

**Data Sources → Azure Data Factory → ADLS Gen2 → Azure Databricks → Bronze → Silver → Gold → Feature Engineering → Machine Learning → Power BI**

Apache Airflow is used as the workflow orchestration component.

### Architecture Diagram

![Banking Customer Churn Prediction Architecture](architecture/customer_retention_architecture.png)

### Architecture Components

**1. Data Sources**

The platform integrates five major customer-related datasets:

- Customers
- Billing
- Usage Events
- Support Tickets
- Churn Labels

**2. Azure Data Factory**

Azure Data Factory provides the data ingestion and movement layer for transferring source datasets into the Azure data lake.

**3. Azure Data Lake Storage Gen2**

ADLS Gen2 provides centralised cloud storage for the raw and processed datasets.

**4. Azure Databricks**

Azure Databricks performs distributed data processing using Apache Spark and PySpark.

**5. Medallion Architecture**

The data is organised into three processing layers:

- Bronze: Raw ingested datasets.
- Silver: Cleaned and transformed datasets.
- Gold: Integrated customer-level analytical datasets.

**6. Feature Engineering**

Customer-level analytical features are generated to prepare the data for machine learning.

**7. Machine Learning**

Classification algorithms are trained and evaluated to compare their performance in predicting customer churn.

**8. Power BI**

Power BI provides interactive analytical reports for customer demographics, revenue, engagement, customer retention, and model performance.

**9. Apache Airflow**

Airflow provides the workflow orchestration environment for managing and coordinating pipeline execution.

## 6. Medallion Architecture Implementation

### Bronze Layer – Raw Data Ingestion

The Bronze layer stores the ingested source datasets in their raw form.

Datasets include:

- Customer data
- Billing transactions
- Usage events
- Support tickets
- Churn labels

Key activities:

- Raw data ingestion.
- Initial schema inspection.
- Source data preservation.
- Preparation for downstream processing.

### Silver Layer – Data Cleaning and Transformation

The Silver layer processes individual datasets and prepares them for integration.

Implemented processing areas:

- Silver Customers
- Silver Billing
- Silver Usage
- Silver Support
- Silver Churn

Key activities:

- Data cleaning and standardisation.
- Data type handling.
- Null-value analysis.
- Duplicate validation.
- Data transformation.
- Preparation of structured Delta datasets.

### Customer 360 – Master Customer Table

The Customer 360 processing stage integrates the Silver datasets into a consolidated customer-level representation.

This provides a unified analytical view of customer information, billing activity, usage behaviour, support interactions, and churn information.

### Gold Layer – Retention Features

The Gold layer creates integrated, business-ready customer retention datasets.

The consolidated dataset supports:

- Customer analytics.
- Revenue analysis.
- Engagement analysis.
- Customer retention reporting.
- Machine learning preparation.

## 7. Data Quality and Incremental Processing

The project includes dedicated notebooks for data quality validation and incremental data processing.

### Data Quality Framework

The validation framework covers:

- Row-count validation.
- Null-value checks.
- Duplicate-record checks.
- Schema validation.
- Data-type validation.
- Invalid-date validation.

### Incremental Load and MERGE Strategy

The incremental processing notebook implements Delta Lake MERGE operations.

Key objectives:

- Process incremental records.
- Update existing records.
- Insert new records.
- Maintain consistency between processing stages.
- Support controlled data updates.

## 8. Feature Engineering and Exploratory Data Analysis

The feature engineering stage transforms the Gold Layer dataset into a machine-learning-ready dataset.

### Exploratory Data Analysis

- Dataset inspection.
- Missing-value analysis.
- Distribution analysis.
- Correlation analysis.
- Outlier identification.
- Feature importance analysis.

### Outlier Treatment

IQR-based outlier detection and capping (Winsorization) are applied to relevant numerical features.

### Business Feature Creation

The notebook creates analytical features, including:

- RevenuePerDay
- RevenuePerLogin
- TicketsPerLogin
- ComplaintRatio
- EngagementScore
- CustomerHealth
- LoyaltyScore

### Feature Preparation

The processing pipeline includes:

- Categorical encoding using StringIndexer.
- Feature assembly using VectorAssembler.
- Feature scaling using StandardScaler.
- Correlation analysis.
- Random Forest-based feature importance analysis.

The resulting dataset is prepared for downstream classification modelling.

## 9. Machine Learning Model Development

The project implements and compares three supervised classification algorithms using PySpark MLlib.

### Models Implemented

**1. Decision Tree Classifier**

A tree-based classification algorithm used to identify patterns associated with customer churn.

**2. Random Forest Classifier**

An ensemble learning algorithm that combines multiple decision trees for classification.

**3. Logistic Regression**

A statistical classification algorithm used as a baseline model for churn prediction.

### Model Training

- Training and testing split: 80:20.
- Classification problem: Customer churn prediction.
- Framework: PySpark MLlib.
- Evaluation: Accuracy, Precision, Recall, and F1-Score.

### Model Evaluation Results

The following results are from the implemented model comparison notebook.

| Machine Learning Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Decision Tree | **0.8218** | 0.8041 | **0.8218** | **0.7417** |
| Random Forest | 0.8217 | **0.8535** | 0.8217 | 0.7414 |
| Logistic Regression | 0.8216 | 0.6751 | 0.8216 | 0.7412 |

### Model Comparison and Interpretation

- Decision Tree achieved the highest reported accuracy and F1-score.
- Random Forest achieved the highest reported precision.
- Logistic Regression provides a baseline for comparison.

Decision Tree achieved the strongest overall results across the reported accuracy, recall, and F1-score metrics, while Random Forest performed best in precision.

These results represent the implemented experiment and should be interpreted in the context of its dataset, split strategy, and evaluation methodology.

## 10. Power BI Dashboards and Business Intelligence

Power BI is used to present customer analytics and machine learning outputs through interactive business intelligence reports.

The project includes seven Power BI report files.

The analytical reporting areas include:

- Executive customer analytics.
- Customer demographics.
- Revenue analytics.
- Customer engagement.
- Customer 360 analysis.
- Customer segmentation.
- Churn and retention analysis.
- Machine learning model performance.

The dashboards help communicate customer behaviour, business performance, and retention-related insights.

*Dashboard screenshots should be added to the power_bi/screenshots directory.*

## 11. Workflow Orchestration

Apache Airflow is included as the workflow orchestration component.

The project includes a Docker Compose-based Airflow configuration.

The orchestration design supports the coordination of data processing workflows and notebook execution activities.

A Master Pipeline notebook is also included to validate pipeline outputs and generate execution summaries.

## 12. Project Notebooks

The repository contains the following 14 uploaded Jupyter notebooks:

| Notebook | Description |
|---|---|
| Notebook 1 | Bronze Layer |
| Notebook 2 | Silver Customers |
| Notebook 3 | Silver Billing |
| Notebook 4 | Silver Usage |
| Notebook 5 | Silver Support |
| Notebook 6 | Silver Churn |
| Notebook 7 | Customer 360 – Master Table |
| Notebook 8 | Gold Layer – Retention Features |
| Notebook 9 | Power BI Dataset |
| Notebook 10 | Data Quality Framework |
| Notebook 11 | Incremental Load and MERGE Strategy |
| Notebook 13 | Feature Engineering |
| Notebook 14 | Machine Learning Model Comparison |
| Notebook 15 | Master Pipeline – Project Orchestration |

## 13. Repository Structure

```text
Banking-Project-Customer-Churn-Prediction/
│
├── README.md
│
├── architecture/
│   └── customer_retention_architecture.png
│
├── databricks_notebooks/
│   ├── Notebook 1 - Bronze Layer.ipynb
│   ├── Notebook 2 - Silver Customers.ipynb
│   ├── Notebook 3 - Silver Billing.ipynb
│   ├── Notebook 4 - Silver Usage.ipynb
│   ├── Notebook 5 - Silver Support.ipynb
│   ├── Notebook 6 - Silver Churn.ipynb
│   ├── Notebook 7 - Customer 360.ipynb
│   ├── Notebook 8 - Gold Layer.ipynb
│   ├── Notebook 9 - Power BI Dataset.ipynb
│   ├── Notebook 10 - Data Quality Framework.ipynb
│   ├── Notebook 11 - Incremental Load.ipynb
│   ├── Notebook 13 - Feature Engineering.ipynb
│   ├── Notebook 14 - ML Model Comparison.ipynb
│   └── Notebook 15 - Master Pipeline.ipynb
│
├── airflow/
│   ├── docker-compose.yaml
│   ├── dags/
│   └── plugins/
│
├── power_bi/
│   ├── reports/
│   └── screenshots/
│
├── results/
│   └── model_comparison/
│
├── documentation/
│
├── .gitignore
└── requirements.txt
```

*This is the proposed repository structure. Folder names and filenames should be updated to match the actual committed files.*

## 14. Business Value

The platform demonstrates how multiple customer-related datasets can be integrated into a unified analytics environment.

Potential business applications include:

- Understanding customer behaviour.
- Identifying patterns associated with churn.
- Analysing customer engagement.
- Evaluating revenue and usage trends.
- Supporting customer segmentation.
- Providing analytical information for retention strategies.
- Improving access to consolidated customer information.

## 15. Future Enhancements

Potential future improvements include:

- Hyperparameter optimisation.
- Cross-validation and advanced model evaluation.
- Model explainability using SHAP.
- Advanced customer segmentation.
- Automated model retraining.
- Model monitoring and drift detection.
- Real-time customer churn prediction.
- Production deployment and pipeline monitoring.
- Advanced customer lifetime value analysis.

## 16. How to Explore the Project

1. Review the architecture diagram.
2. Explore the Bronze and Silver notebooks.
3. Review the Customer 360 and Gold Layer implementation.
4. Examine the data quality and incremental processing notebooks.
5. Explore the feature engineering notebook.
6. Review the machine learning model comparison.
7. Explore the Power BI reports.
8. Review the Airflow configuration and Master Pipeline notebook.

## 17. Author

**Ashwini Zade**

Data Engineering | Data Science | Machine Learning | Business Intelligence

Technical Interests:
- Cloud Data Engineering
- Distributed Data Processing
- Machine Learning
- Predictive Analytics
- Customer Behaviour Analytics

---

## Disclaimer

This repository is intended for educational, job opportunity &  research, and professional portfolio purposes. Any data included in the repository should be appropriately anonymised, synthetic, or otherwise authorised for public distribution. Model results describe the implemented experimental pipeline and are not a guarantee of real-world banking performance.


