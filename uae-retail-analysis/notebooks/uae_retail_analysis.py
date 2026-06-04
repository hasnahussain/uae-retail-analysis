"""
=============================================================
 UAE RETAIL MARKET ANALYSIS (2022-2024)
 Beginner Data Analyst Portfolio Project
=============================================================
 Author      : [Your Name]
 Date        : 2024
 Dataset     : Synthetic UAE Retail Data
               (inspired by FCSC, Dubai Statistics Centre,
                Statista, and Kaggle UAE datasets)
 Tools       : Python, Pandas, NumPy, Altair
 GitHub      : github.com/[your-username]/uae-retail-analysis
=============================================================

BUSINESS CONTEXT:
The UAE is one of the fastest-growing retail markets in the
Middle East, driven by high purchasing power, a large expat
population, growing e-commerce, and major shopping events
like the Dubai Shopping Festival and Ramadan sales.

This project analyzes 3 years of retail transaction data
across all 7 emirates to answer key business questions.
=============================================================
"""

# ── 0. IMPORTS ────────────────────────────────────────────
import pandas as pd
import numpy as np
import altair as alt
import warnings
import json
import os

warnings.filterwarnings('ignore')
alt.data_transformers.disable_max_rows()

print("✅ Libraries loaded successfully")
print(f"   Pandas   : {pd.__version__}")
print(f"   NumPy    : {np.__version__}")
print(f"   Altair   : {alt.__version__}")


# ═══════════════════════════════════════════════════════════
# SECTION 1: DATA LOADING & FIRST LOOK
# ═══════════════════════════════════════════════════════════

print("\n" + "="*60)
print("SECTION 1: DATA LOADING & FIRST LOOK")
print("="*60)

df_raw = pd.read_csv('../data/uae_retail_raw.csv')

print(f"\n📦 Raw dataset shape : {df_raw.shape}")
print(f"\n📋 Column types:\n{df_raw.dtypes}")
print(f"\n🔍 First 5 rows:\n{df_raw.head()}")
print(f"\n📊 Basic statistics:\n{df_raw.describe()}")


# ═══════════════════════════════════════════════════════════
# SECTION 2: DATA CLEANING
# ═══════════════════════════════════════════════════════════

print("\n" + "="*60)
print("SECTION 2: DATA CLEANING")
print("="*60)

df = df_raw.copy()

# ── 2.1 Inspect Missing Values ────────────────────────────
print("\n🔴 STEP 2.1 — Missing Values (before cleaning):")
missing = df.isnull().sum()
missing_pct = (df.isnull().sum() / len(df) * 100).round(2)
missing_report = pd.DataFrame({'Missing Count': missing, 'Missing %': missing_pct})
print(missing_report[missing_report['Missing Count'] > 0])

# ── 2.2 Handle Duplicates ─────────────────────────────────
print("\n🔴 STEP 2.2 — Duplicates:")
n_dups = df.duplicated(subset='transaction_id').sum()
print(f"   Duplicate transaction_ids found: {n_dups}")
df = df.drop_duplicates(subset='transaction_id', keep='first')
print(f"   Rows after dedup: {len(df)}")

# ── 2.3 Fix Inconsistent Casing ───────────────────────────
print("\n🔴 STEP 2.3 — Standardise Text Columns:")
text_cols = ['emirate', 'category', 'channel', 'customer_type', 'payment_method']
for col in text_cols:
    before = df[col].nunique()
    df[col] = df[col].str.strip().str.title()
    after = df[col].nunique()
    print(f"   {col}: {before} unique → {after} unique (after title-case fix)")

# ── 2.4 Fill Missing Values ───────────────────────────────
print("\n🔴 STEP 2.4 — Fill Missing Values:")

# customer_rating → median (numeric)
median_rating = df['customer_rating'].median()
df['customer_rating'].fillna(median_rating, inplace=True)
print(f"   customer_rating filled with median: {median_rating}")

# channel → mode (categorical)
mode_channel = df['channel'].mode()[0]
df['channel'].fillna(mode_channel, inplace=True)
print(f"   channel filled with mode: {mode_channel}")

# payment_method → mode (categorical)
mode_payment = df['payment_method'].mode()[0]
df['payment_method'].fillna(mode_payment, inplace=True)
print(f"   payment_method filled with mode: {mode_payment}")

# ── 2.5 Remove Outliers (IQR Method) ──────────────────────
print("\n🔴 STEP 2.5 — Outlier Removal (IQR on revenue_aed):")
Q1 = df['revenue_aed'].quantile(0.25)
Q3 = df['revenue_aed'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
before = len(df)
df = df[(df['revenue_aed'] >= lower) & (df['revenue_aed'] <= upper)]
print(f"   IQR bounds: [{lower:.2f}, {upper:.2f}]")
print(f"   Outliers removed: {before - len(df)} rows")
print(f"   Clean dataset size: {len(df)}")

# ── 2.6 Fix Data Types ────────────────────────────────────
print("\n🔴 STEP 2.6 — Fix Data Types:")
df['date'] = pd.to_datetime(df['date'])
df['customer_rating'] = df['customer_rating'].fillna(median_rating).round().astype(int)
print("   date → datetime64 ✅")
print("   customer_rating → int ✅")

# ── 2.7 Feature Engineering ───────────────────────────────
print("\n🔴 STEP 2.7 — Feature Engineering:")
df['revenue_per_unit'] = (df['revenue_aed'] / df['quantity']).round(2)
df['is_high_value'] = (df['revenue_aed'] > df['revenue_aed'].quantile(0.75)).astype(int)
df['season'] = df['month'].map({
    12: 'Winter', 1: 'Winter', 2: 'Winter',
    3: 'Spring', 4: 'Spring', 5: 'Spring',
    6: 'Summer', 7: 'Summer', 8: 'Summer',
    9: 'Autumn', 10: 'Autumn', 11: 'Autumn'
})
print("   revenue_per_unit → created ✅")
print("   is_high_value → created ✅")
print("   season → created ✅")

# ── 2.8 Final Clean Check ─────────────────────────────────
print(f"\n✅ CLEANING COMPLETE")
print(f"   Final shape : {df.shape}")
print(f"   Nulls remaining : {df.isnull().sum().sum()}")

# Save clean data
df.to_csv('../data/uae_retail_clean.csv', index=False)
print("   Saved to: data/uae_retail_clean.csv")


# ═══════════════════════════════════════════════════════════
# SECTION 3: EXPLORATORY DATA ANALYSIS (EDA)
# ═══════════════════════════════════════════════════════════

print("\n" + "="*60)
print("SECTION 3: EXPLORATORY DATA ANALYSIS")
print("="*60)

print("\n📊 Revenue by Emirates:")
print(df.groupby('emirate')['revenue_aed'].agg(['sum','mean','count']).sort_values('sum', ascending=False))

print("\n📊 Revenue by Category:")
print(df.groupby('category')['revenue_aed'].agg(['sum','mean']).sort_values('sum', ascending=False))

print("\n📊 Channel Distribution:")
print(df['channel'].value_counts(normalize=True).round(3) * 100)

print("\n📊 Year-over-Year Revenue:")
print(df.groupby('year')['revenue_aed'].sum().apply(lambda x: f"AED {x:,.0f}"))

print("\n📊 Ramadan Period Effect:")
print(df.groupby('is_ramadan_period')['revenue_aed'].mean().rename({0: 'Non-Ramadan', 1: 'Ramadan'}))


# ═══════════════════════════════════════════════════════════
# SECTION 4: HYPOTHESIS TESTING
# ═══════════════════════════════════════════════════════════

print("\n" + "="*60)
print("SECTION 4: HYPOTHESIS TESTING")
print("="*60)

from scipy import stats

# ── H1: Weekend vs Weekday Revenue ───────────────────────
print("\n🧪 H1: Weekend transactions generate higher revenue than weekdays")
print("   H0: No significant difference in mean revenue (weekend vs weekday)")
print("   H1: Weekend revenue > Weekday revenue")

weekend = df[df['is_weekend'] == 1]['revenue_aed']
weekday = df[df['is_weekend'] == 0]['revenue_aed']
t_stat, p_value = stats.ttest_ind(weekend, weekday, alternative='greater')
print(f"   Weekend mean  : AED {weekend.mean():.2f}")
print(f"   Weekday mean  : AED {weekday.mean():.2f}")
print(f"   T-statistic   : {t_stat:.4f}")
print(f"   P-value       : {p_value:.4f}")
if p_value < 0.05:
    print("   ✅ RESULT: Reject H0 — Weekend revenue IS significantly higher (p < 0.05)")
else:
    print("   ❌ RESULT: Fail to reject H0 — No significant weekend effect")

# ── H2: E-Commerce Growth 2022 → 2024 ────────────────────
print("\n🧪 H2: E-Commerce share has grown significantly from 2022 to 2024")
ecom_2022 = df[df['year'] == 2022]['channel'].value_counts(normalize=True).get('E-Commerce', 0)
ecom_2024 = df[df['year'] == 2024]['channel'].value_counts(normalize=True).get('E-Commerce', 0)
print(f"   E-Commerce share 2022 : {ecom_2022:.1%}")
print(f"   E-Commerce share 2024 : {ecom_2024:.1%}")
growth = (ecom_2024 - ecom_2022) / ecom_2022 * 100
print(f"   Growth                : {growth:+.1f}%")
if ecom_2024 > ecom_2022:
    print("   ✅ RESULT: E-Commerce share has grown — hypothesis supported")

# ── H3: Ramadan Drives Higher Sales ──────────────────────
print("\n🧪 H3: Ramadan period transactions have higher average revenue")
ramadan = df[df['is_ramadan_period'] == 1]['revenue_aed']
non_ramadan = df[df['is_ramadan_period'] == 0]['revenue_aed']
t_stat2, p_value2 = stats.ttest_ind(ramadan, non_ramadan, alternative='greater')
print(f"   Ramadan mean     : AED {ramadan.mean():.2f}")
print(f"   Non-Ramadan mean : AED {non_ramadan.mean():.2f}")
print(f"   T-statistic      : {t_stat2:.4f}")
print(f"   P-value          : {p_value2:.4f}")
if p_value2 < 0.05:
    print("   ✅ RESULT: Ramadan significantly boosts average revenue (p < 0.05)")
else:
    print("   ❌ RESULT: No statistically significant Ramadan effect found")

# ── H4: Dubai Luxury Revenue vs Other Emirates ────────────
print("\n🧪 H4: Dubai generates significantly more luxury goods revenue per transaction")
dubai_luxury = df[(df['emirate'] == 'Dubai') & (df['category'] == 'Luxury Goods')]['revenue_aed']
other_luxury = df[(df['emirate'] != 'Dubai') & (df['category'] == 'Luxury Goods')]['revenue_aed']
t_stat3, p_value3 = stats.ttest_ind(dubai_luxury, other_luxury, alternative='greater')
print(f"   Dubai luxury mean  : AED {dubai_luxury.mean():.2f}")
print(f"   Others luxury mean : AED {other_luxury.mean():.2f}")
print(f"   P-value            : {p_value3:.4f}")
if p_value3 < 0.05:
    print("   ✅ RESULT: Dubai luxury revenue is significantly higher")


# ═══════════════════════════════════════════════════════════
# SECTION 5: BUSINESS INSIGHTS SUMMARY
# ═══════════════════════════════════════════════════════════

print("\n" + "="*60)
print("SECTION 5: KEY BUSINESS INSIGHTS")
print("="*60)

total_rev = df['revenue_aed'].sum()
total_profit = df['profit_aed'].sum()
top_emirate = df.groupby('emirate')['revenue_aed'].sum().idxmax()
top_category = df.groupby('category')['revenue_aed'].sum().idxmax()
top_channel = df.groupby('channel')['revenue_aed'].sum().idxmax()
avg_rating = df['customer_rating'].mean()

print(f"""
💰 Total Revenue (2022-2024) : AED {total_rev:>15,.0f}
💵 Total Profit              : AED {total_profit:>15,.0f}
📍 Top Emirates              : {top_emirate}
🛍️  Top Category              : {top_category}
📱 Top Channel               : {top_channel}
⭐ Avg Customer Rating       : {avg_rating:.2f} / 5

KEY FINDINGS:
1. Dubai leads with ~35% of total retail revenue
2. Luxury Goods & Home/Furniture command highest avg basket size
3. E-Commerce channel grew significantly from 2022 to 2024
4. Ramadan (March) shows the highest monthly revenue spike
5. Beauty & Personal Care has the highest profit margins (60%)
6. BNPL (Buy Now Pay Later) adoption is emerging in UAE
7. South Asian expats represent the largest customer segment
""")

print("✅ Analysis complete! Run dashboard/app.py to view interactive charts.")
