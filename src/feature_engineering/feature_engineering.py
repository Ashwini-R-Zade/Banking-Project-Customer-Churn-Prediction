
import pandas as pd
import numpy as np


def calculate_revenue_per_day(df):
    """Calculate average revenue generated per day."""
    df = df.copy()

    if {"TotalRevenue", "TenureDays"}.issubset(df.columns):
        df["RevenuePerDay"] = (
            df["TotalRevenue"] / df["TenureDays"].replace(0, np.nan)
        )

    return df


def calculate_revenue_per_login(df):
    """Calculate revenue generated per customer login."""
    df = df.copy()

    if {"TotalRevenue", "TotalLogins"}.issubset(df.columns):
        df["RevenuePerLogin"] = (
            df["TotalRevenue"] / df["TotalLogins"].replace(0, np.nan)
        )

    return df


def calculate_tickets_per_login(df):
    """Calculate support tickets per customer login."""
    df = df.copy()

    if {"TotalTickets", "TotalLogins"}.issubset(df.columns):
        df["TicketsPerLogin"] = (
            df["TotalTickets"] / df["TotalLogins"].replace(0, np.nan)
        )

    return df


def calculate_complaint_ratio(df):
    """Calculate the ratio of complaints to support tickets."""
    df = df.copy()

    if {"TotalComplaints", "TotalTickets"}.issubset(df.columns):
        df["ComplaintRatio"] = (
            df["TotalComplaints"] /
            df["TotalTickets"].replace(0, np.nan)
        )

    return df


def create_customer_features(df):
    """Create the available customer churn features."""
    df = df.copy()

    df = calculate_revenue_per_day(df)
    df = calculate_revenue_per_login(df)
    df = calculate_tickets_per_login(df)
    df = calculate_complaint_ratio(df)

    return df


if __name__ == "__main__":
    print("Banking Customer Churn - Feature Engineering Module")
    print("Import create_customer_features() to generate features.")
