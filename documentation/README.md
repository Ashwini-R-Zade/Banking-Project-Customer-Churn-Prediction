
# Data Dictionary

## 1. Overview

This document describes the datasets used in the Banking Customer Churn Prediction project.

## 2. Source Datasets

| Dataset | Description | Records |
|---|---|---:|
| Customers | Customer demographic and profile information | 100,000 |
| Billing | Customer billing transactions | 300,000 |
| Usage Events | Customer usage and activity records | 500,000 |
| Support Tickets | Customer support interactions | 200,000 |
| Churn Labels | Customer churn classification labels | 100,000 |

*Record counts refer to the project datasets.*

## 3. Customer Dataset

Contains customer-level information used for customer analytics and integration.

Potential attributes include:
- CustomerID
- Customer demographics
- Customer profile information
- Customer status

## 4. Billing Dataset

Contains customer billing and transaction-related information.

Potential attributes include:
- CustomerID
- Transaction information
- Revenue
- Billing dates

## 5. Usage Events Dataset

Contains customer activity and engagement information.

Potential attributes include:
- CustomerID
- Usage events
- Login activity
- Activity dates

## 6. Support Tickets Dataset

Contains customer support interaction information.

Potential attributes include:
- CustomerID
- Ticket information
- Complaint details
- Support activity

## 7. Churn Labels Dataset

Contains customer churn classification information.

Potential attributes include:
- CustomerID
- Churn

## 8. Engineered Features

| Feature | Description |
|---|---|
| RevenuePerDay | Revenue relative to days |
| RevenuePerLogin | Revenue relative to login activity |
| TicketsPerLogin | Support tickets relative to logins |
| ComplaintRatio | Complaint-related ratio |
| EngagementScore | Customer engagement measure |
| CustomerHealth | Customer health indicator |
| LoyaltyScore | Customer loyalty indicator |

## 9. Data Governance

- Protect personally identifiable information.
- Do not publish confidential customer records.
- Use anonymised or synthetic data for public demonstrations.
- Validate data types and schemas before processing.

## 10. Important Note

The listed attribute names are descriptive examples. Exact source column names and data types should be documented after validating the actual dataset schemas.
