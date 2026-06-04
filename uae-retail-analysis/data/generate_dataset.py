"""
UAE Retail & Consumer Spending Dataset Generator
Simulates realistic UAE retail data inspired by:
- UAE Federal Competitiveness and Statistics Centre (FCSC) reports
- Dubai Statistics Centre retail data
- Statista UAE consumer spending datasets
- Kaggle: UAE E-Commerce & Retail datasets
"""

import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

EMIRATES = {
    'Dubai': 0.35,
    'Abu Dhabi': 0.28,
    'Sharjah': 0.15,
    'Ajman': 0.07,
    'Ras Al Khaimah': 0.07,
    'Fujairah': 0.04,
    'Umm Al Quwain': 0.04
}

CATEGORIES = {
    'Electronics': {'avg_price': 1200, 'std': 800, 'margin': 0.18},
    'Fashion & Apparel': {'avg_price': 350, 'std': 250, 'margin': 0.55},
    'Groceries & Food': {'avg_price': 180, 'std': 120, 'margin': 0.22},
    'Beauty & Personal Care': {'avg_price': 220, 'std': 180, 'margin': 0.60},
    'Home & Furniture': {'avg_price': 1800, 'std': 1200, 'margin': 0.40},
    'Sports & Outdoors': {'avg_price': 450, 'std': 300, 'margin': 0.35},
    'Toys & Kids': {'avg_price': 280, 'std': 150, 'margin': 0.45},
    'Automotive': {'avg_price': 2500, 'std': 1800, 'margin': 0.20},
    'Health & Wellness': {'avg_price': 300, 'std': 200, 'margin': 0.50},
    'Luxury Goods': {'avg_price': 5000, 'std': 4000, 'margin': 0.45},
}

CHANNELS = ['In-Store', 'E-Commerce', 'Social Commerce', 'App-Based']
CUSTOMER_TYPES = ['Expat - South Asian', 'Expat - Arab', 'Expat - Western', 'UAE National', 'Tourist']
PAYMENT_METHODS = ['Credit Card', 'Cash', 'Apple Pay', 'Samsung Pay', 'BNPL', 'Debit Card']

def get_seasonal_multiplier(month):
    peaks = {1: 1.4, 2: 1.2, 3: 1.6, 4: 0.9, 5: 0.8, 6: 0.8,
             7: 0.85, 8: 0.9, 9: 1.0, 10: 1.1, 11: 1.2, 12: 1.35}
    return peaks[month]

n = 15000
dates = pd.date_range('2022-01-01', '2024-12-31', periods=n)

records = []
for i, date in enumerate(dates):
    emirate = random.choices(list(EMIRATES.keys()), weights=list(EMIRATES.values()))[0]
    category = random.choice(list(CATEGORIES.keys()))
    cat_data = CATEGORIES[category]

    base_price = max(10, np.random.normal(cat_data['avg_price'], cat_data['std']))
    seasonal_mult = get_seasonal_multiplier(date.month)

    if emirate == 'Dubai' and category == 'Luxury Goods':
        base_price *= 1.3

    quantity = random.choices([1, 2, 3, 4, 5], weights=[50, 25, 12, 8, 5])[0]
    revenue = round(base_price * seasonal_mult * quantity, 2)
    profit = round(revenue * cat_data['margin'], 2)

    channel = random.choices(CHANNELS, weights=[40, 35, 15, 10])[0]
    if date.year == 2024 and channel == 'E-Commerce':
        revenue *= 1.1

    customer_type = random.choices(CUSTOMER_TYPES, weights=[35, 20, 15, 20, 10])[0]
    payment = random.choices(PAYMENT_METHODS, weights=[35, 20, 20, 10, 10, 5])[0]
    nps = random.choices([1,2,3,4,5], weights=[5,10,20,35,30])[0]

    records.append({
        'transaction_id': f'TXN-{i+1:06d}',
        'date': date.date(),
        'year': date.year,
        'month': date.month,
        'month_name': date.strftime('%B'),
        'quarter': f'Q{date.quarter}',
        'emirate': emirate,
        'category': category,
        'channel': channel,
        'customer_type': customer_type,
        'payment_method': payment,
        'quantity': quantity,
        'unit_price': round(base_price, 2),
        'revenue_aed': revenue,
        'profit_aed': profit,
        'profit_margin_pct': round(cat_data['margin'] * 100, 1),
        'customer_rating': nps,
        'is_weekend': 1 if date.weekday() >= 4 else 0,
        'is_ramadan_period': 1 if (date.month == 3 and date.year == 2023) or
                                   (date.month == 3 and date.year == 2024) else 0,
        'is_dsf_period': 1 if date.month == 1 else 0,
    })

df = pd.DataFrame(records)

# Inject dirty data
null_indices = np.random.choice(df.index, size=300, replace=False)
df.loc[null_indices[:100], 'customer_rating'] = np.nan
df.loc[null_indices[100:200], 'channel'] = np.nan
df.loc[null_indices[200:], 'payment_method'] = np.nan

dup_rows = df.sample(50, random_state=1)
df = pd.concat([df, dup_rows], ignore_index=True)

outlier_idx = np.random.choice(df.index, size=20)
df.loc[outlier_idx, 'revenue_aed'] = df.loc[outlier_idx, 'revenue_aed'] * 20

df.to_csv('/home/claude/uae-retail-analysis/data/uae_retail_raw.csv', index=False)
print(f"Dataset created: {len(df)} rows, {df.shape[1]} columns")
print(f"Nulls: {df.isnull().sum().sum()}")
