import pandas as pd
import random
from datetime import datetime, timedelta

def get_sources():
    """Generates mock data sources."""
    sources = [
        {"id": 1, "name": "Google Analytics 4", "type": "Google Analytics", "status": "Active", "last_ingestion": "2023-10-27 10:00:00", "rows": 15000, "history_trend": [100, 100, 100, 80, 100]},
        {"id": 2, "name": "Salesforce CRM", "type": "Salesforce", "status": "Active", "last_ingestion": "2023-10-27 09:30:00", "rows": 5000, "history_trend": [100, 100, 100, 100, 100]},
        {"id": 3, "name": "Stripe Payments", "type": "Stripe", "status": "Warning", "last_ingestion": "2023-10-26 23:15:00", "rows": 12000, "history_trend": [100, 80, 60, 40, 20]},
        {"id": 4, "name": "Shopify Store", "type": "Shopify", "status": "Failed", "last_ingestion": "2023-10-25 14:00:00", "rows": 8500, "history_trend": [100, 0, 0, 0, 0]},
        {"id": 5, "name": "HubSpot Marketing", "type": "HubSpot", "status": "Active", "last_ingestion": "2023-10-27 08:45:00", "rows": 3200, "history_trend": [80, 90, 100, 100, 95]},
    ]
    return pd.DataFrame(sources)

def get_glossary_terms():
    """Generates mock glossary terms."""
    terms = [
        {"term": "Churn Rate", "definition": "The percentage of customers who stop using the service during a given time period.", "category": "Metric"},
        {"term": "MRR", "definition": "Monthly Recurring Revenue. Predicted revenue to be received each month.", "category": "Metric"},
        {"term": "CAC", "definition": "Customer Acquisition Cost. Total cost of sales and marketing efforts needed to acquire a customer.", "category": "Metric"},
        {"term": "Active User", "definition": "A user who has logged in or performed an action in the last 30 days.", "category": "Dimension"},
        {"term": "Bounce Rate", "definition": "Percentage of visitors who navigate away from the site after viewing only one page.", "category": "Metric"},
    ]
    return pd.DataFrame(terms)

def get_sales_data():
    """Generates mock sales data for the explorer."""
    dates = pd.date_range(start="2023-01-01", end="2023-10-01", freq="D")
    data = []
    countries = ["Spain", "USA", "UK", "Germany", "France"]
    products = ["Torus Pro", "Torus Lite", "Torus Enterprise"]
    
    for date in dates:
        for _ in range(random.randint(5, 15)): # Random number of transactions per day
            data.append({
                "date": date,
                "country": random.choice(countries),
                "product": random.choice(products),
                "amount": round(random.uniform(50, 500), 2),
                "units": random.randint(1, 5)
            })
    
    return pd.DataFrame(data)

def get_business_rules():
    """Generates mock business rules."""
    rules = [
        {"rule_id": "BR-001", "name": "Valid Email", "description": "All customers must have a valid email address format.", "severity": "Critical"},
        {"rule_id": "BR-002", "name": "Positive Amount", "description": "Transaction amounts must be greater than zero.", "severity": "Critical"},
        {"rule_id": "BR-003", "name": "Country Code", "description": "Country code must match ISO 3166-1 alpha-2.", "severity": "Warning"},
    ]
    return pd.DataFrame(rules)
