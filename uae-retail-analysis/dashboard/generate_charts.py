"""
UAE Retail Analysis — Altair Dashboard Generator
Generates all charts and saves them as HTML files.
Run this script to produce the full dashboard.
"""

import pandas as pd
import numpy as np
import altair as alt
import os

alt.data_transformers.disable_max_rows()

# ── Load clean data ───────────────────────────────────────
df = pd.read_csv('../data/uae_retail_clean.csv', parse_dates=['date'])

# Output folder
os.makedirs('../dashboard', exist_ok=True)

# ── Color palette (UAE-inspired) ──────────────────────────
GOLD    = '#C9A84C'
TEAL    = '#00B4D8'
DARK    = '#1A1A2E'
ACCENT  = '#E63946'
SOFT    = '#90E0EF'
SAND    = '#F4D35E'
GREEN   = '#06D6A0'
PURPLE  = '#7B2D8B'
PALETTE = [GOLD, TEAL, ACCENT, GREEN, SAND, PURPLE, '#F77F00', '#4CC9F0', '#2EC4B6', '#FF6B6B']

# ─────────────────────────────────────────────────────────
# CHART 1: Revenue by Emirate (Bar)
# ─────────────────────────────────────────────────────────
emirate_rev = df.groupby('emirate')['revenue_aed'].sum().reset_index()
emirate_rev.columns = ['Emirate', 'Total Revenue (AED)']
emirate_rev = emirate_rev.sort_values('Total Revenue (AED)', ascending=False)

chart1 = alt.Chart(emirate_rev).mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6).encode(
    x=alt.X('Emirate:N', sort='-y', title='Emirate',
            axis=alt.Axis(labelAngle=-30, labelFontSize=13)),
    y=alt.Y('Total Revenue (AED):Q', title='Total Revenue (AED)',
            axis=alt.Axis(format=',.0f')),
    color=alt.Color('Emirate:N',
                    scale=alt.Scale(range=PALETTE),
                    legend=None),
    tooltip=[
        alt.Tooltip('Emirate:N'),
        alt.Tooltip('Total Revenue (AED):Q', format=',.0f')
    ]
).properties(
    title=alt.TitleParams(
        'Total Retail Revenue by Emirate (2022–2024)',
        fontSize=18, fontWeight='bold', color=DARK
    ),
    width=650, height=380
).configure_view(strokeWidth=0).configure_axis(
    labelColor=DARK, titleColor=DARK, gridColor='#EEEEEE'
)

chart1.save('../dashboard/chart1_revenue_by_emirate.html')
print("✅ Chart 1 saved: Revenue by Emirate")


# ─────────────────────────────────────────────────────────
# CHART 2: Monthly Revenue Trend (Line with Annotations)
# ─────────────────────────────────────────────────────────
monthly = df.groupby(['year', 'month'])['revenue_aed'].sum().reset_index()
monthly['period'] = pd.to_datetime(monthly[['year', 'month']].assign(day=1))
monthly.columns = ['Year', 'Month', 'Revenue', 'Period']
monthly['Year'] = monthly['Year'].astype(str)

line = alt.Chart(monthly).mark_line(strokeWidth=2.5, point=True).encode(
    x=alt.X('Period:T', title='Month', axis=alt.Axis(format='%b %Y', labelAngle=-45)),
    y=alt.Y('Revenue:Q', title='Revenue (AED)', axis=alt.Axis(format=',.0f')),
    color=alt.Color('Year:N', scale=alt.Scale(range=[GOLD, TEAL, ACCENT]),
                    legend=alt.Legend(title='Year')),
    tooltip=[
        alt.Tooltip('Period:T', title='Month', format='%B %Y'),
        alt.Tooltip('Revenue:Q', format=',.0f'),
        alt.Tooltip('Year:N')
    ]
).properties(
    title=alt.TitleParams('Monthly Revenue Trend by Year', fontSize=18, fontWeight='bold'),
    width=700, height=360
)

# Annotation for March (Ramadan peak)
annotation_data = pd.DataFrame({
    'Period': [pd.Timestamp('2023-03-01'), pd.Timestamp('2024-03-01')],
    'Revenue': [
        monthly[monthly['Period'] == '2023-03-01']['Revenue'].values[0] if len(monthly[monthly['Period'] == pd.Timestamp('2023-03-01')]) else 0,
        monthly[monthly['Period'] == '2024-03-01']['Revenue'].values[0] if len(monthly[monthly['Period'] == pd.Timestamp('2024-03-01')]) else 0
    ],
    'label': ['📌 Ramadan 2023', '📌 Ramadan 2024']
})

annotations = alt.Chart(annotation_data).mark_text(
    align='left', dx=8, dy=-10, fontSize=11, color=ACCENT
).encode(
    x='Period:T',
    y='Revenue:Q',
    text='label:N'
)

chart2 = (line + annotations).configure_view(strokeWidth=0).configure_axis(
    labelColor=DARK, titleColor=DARK, gridColor='#EEEEEE'
)
chart2.save('../dashboard/chart2_monthly_trend.html')
print("✅ Chart 2 saved: Monthly Revenue Trend")


# ─────────────────────────────────────────────────────────
# CHART 3: Revenue by Category (Horizontal Bar)
# ─────────────────────────────────────────────────────────
cat_stats = df.groupby('category').agg(
    Revenue=('revenue_aed', 'sum'),
    Avg_Revenue=('revenue_aed', 'mean'),
    Profit=('profit_aed', 'sum'),
    Margin=('profit_margin_pct', 'mean')
).reset_index().sort_values('Revenue', ascending=True)

chart3 = alt.Chart(cat_stats).mark_bar(cornerRadiusTopRight=6, cornerRadiusBottomRight=6).encode(
    y=alt.Y('category:N', sort='-x', title='', axis=alt.Axis(labelFontSize=13)),
    x=alt.X('Revenue:Q', title='Total Revenue (AED)', axis=alt.Axis(format=',.0f')),
    color=alt.Color('Margin:Q',
                    scale=alt.Scale(scheme='goldorange'),
                    legend=alt.Legend(title='Margin %')),
    tooltip=[
        alt.Tooltip('category:N', title='Category'),
        alt.Tooltip('Revenue:Q', format=',.0f', title='Revenue'),
        alt.Tooltip('Avg_Revenue:Q', format=',.0f', title='Avg Revenue'),
        alt.Tooltip('Margin:Q', format='.1f', title='Margin %')
    ]
).properties(
    title=alt.TitleParams('Revenue by Product Category (color = Profit Margin %)',
                          fontSize=17, fontWeight='bold'),
    width=600, height=380
).configure_view(strokeWidth=0).configure_axis(
    labelColor=DARK, titleColor=DARK, gridColor='#EEEEEE'
)

chart3.save('../dashboard/chart3_category_revenue.html')
print("✅ Chart 3 saved: Revenue by Category")


# ─────────────────────────────────────────────────────────
# CHART 4: Channel Mix Over Time (Stacked Area)
# ─────────────────────────────────────────────────────────
channel_time = df.groupby(['year', 'channel'])['revenue_aed'].sum().reset_index()
channel_time.columns = ['Year', 'Channel', 'Revenue']
channel_time['Year'] = channel_time['Year'].astype(str)

chart4 = alt.Chart(channel_time).mark_bar().encode(
    x=alt.X('Year:N', title='Year'),
    y=alt.Y('Revenue:Q', title='Revenue (AED)', stack='normalize',
            axis=alt.Axis(format='%')),
    color=alt.Color('Channel:N',
                    scale=alt.Scale(range=[TEAL, GOLD, ACCENT, GREEN]),
                    legend=alt.Legend(title='Channel')),
    tooltip=[
        alt.Tooltip('Year:N'),
        alt.Tooltip('Channel:N'),
        alt.Tooltip('Revenue:Q', format=',.0f')
    ]
).properties(
    title=alt.TitleParams('Sales Channel Mix by Year (Normalized)',
                          fontSize=17, fontWeight='bold'),
    width=500, height=380
).configure_view(strokeWidth=0).configure_axis(
    labelColor=DARK, titleColor=DARK, gridColor='#EEEEEE'
)

chart4.save('../dashboard/chart4_channel_mix.html')
print("✅ Chart 4 saved: Channel Mix")


# ─────────────────────────────────────────────────────────
# CHART 5: Heatmap — Category vs Emirate Revenue
# ─────────────────────────────────────────────────────────
heatmap_data = df.groupby(['emirate', 'category'])['revenue_aed'].mean().reset_index()
heatmap_data.columns = ['Emirate', 'Category', 'Avg Revenue']

chart5 = alt.Chart(heatmap_data).mark_rect().encode(
    x=alt.X('Emirate:N', title='Emirate', axis=alt.Axis(labelAngle=-30)),
    y=alt.Y('Category:N', title=''),
    color=alt.Color('Avg Revenue:Q',
                    scale=alt.Scale(scheme='orangered'),
                    legend=alt.Legend(title='Avg Revenue (AED)')),
    tooltip=[
        alt.Tooltip('Emirate:N'),
        alt.Tooltip('Category:N'),
        alt.Tooltip('Avg Revenue:Q', format=',.0f')
    ]
).properties(
    title=alt.TitleParams('Average Revenue Heatmap — Category × Emirate',
                          fontSize=17, fontWeight='bold'),
    width=620, height=360
).configure_view(strokeWidth=0).configure_axis(
    labelColor=DARK, titleColor=DARK
)

chart5.save('../dashboard/chart5_heatmap.html')
print("✅ Chart 5 saved: Heatmap")


# ─────────────────────────────────────────────────────────
# CHART 6: Payment Method Distribution (Donut-style)
# ─────────────────────────────────────────────────────────
payment_counts = df['payment_method'].value_counts().reset_index()
payment_counts.columns = ['Payment Method', 'Count']

chart6 = alt.Chart(payment_counts).mark_arc(innerRadius=70, outerRadius=150).encode(
    theta=alt.Theta('Count:Q'),
    color=alt.Color('Payment Method:N',
                    scale=alt.Scale(range=PALETTE),
                    legend=alt.Legend(title='Payment Method')),
    tooltip=[
        alt.Tooltip('Payment Method:N'),
        alt.Tooltip('Count:Q', format=',')
    ]
).properties(
    title=alt.TitleParams('Payment Method Distribution',
                          fontSize=17, fontWeight='bold'),
    width=420, height=380
).configure_view(strokeWidth=0)

chart6.save('../dashboard/chart6_payment_methods.html')
print("✅ Chart 6 saved: Payment Methods")


# ─────────────────────────────────────────────────────────
# CHART 7: Customer Segment Revenue (Scatter)
# ─────────────────────────────────────────────────────────
seg_data = df.groupby('customer_type').agg(
    Avg_Revenue=('revenue_aed', 'mean'),
    Total_Revenue=('revenue_aed', 'sum'),
    Count=('transaction_id', 'count'),
    Avg_Rating=('customer_rating', 'mean')
).reset_index()

chart7 = alt.Chart(seg_data).mark_circle(opacity=0.85).encode(
    x=alt.X('Avg_Revenue:Q', title='Average Revenue per Transaction (AED)',
            axis=alt.Axis(format=',.0f')),
    y=alt.Y('Avg_Rating:Q', title='Average Customer Rating',
            scale=alt.Scale(zero=False)),
    size=alt.Size('Count:Q', legend=alt.Legend(title='# Transactions'), scale=alt.Scale(range=[200, 2000])),
    color=alt.Color('customer_type:N',
                    scale=alt.Scale(range=PALETTE[:5]),
                    legend=alt.Legend(title='Customer Segment')),
    tooltip=[
        alt.Tooltip('customer_type:N', title='Segment'),
        alt.Tooltip('Avg_Revenue:Q', format=',.0f', title='Avg Revenue'),
        alt.Tooltip('Count:Q', format=',', title='Transactions'),
        alt.Tooltip('Avg_Rating:Q', format='.2f', title='Avg Rating')
    ]
).properties(
    title=alt.TitleParams('Customer Segments — Revenue vs Satisfaction',
                          fontSize=17, fontWeight='bold'),
    width=600, height=380
).configure_view(strokeWidth=0).configure_axis(
    labelColor=DARK, titleColor=DARK, gridColor='#EEEEEE'
)

chart7.save('../dashboard/chart7_customer_segments.html')
print("✅ Chart 7 saved: Customer Segments Scatter")


# ─────────────────────────────────────────────────────────
# CHART 8: Ramadan Effect — Seasonal Boxplot
# ─────────────────────────────────────────────────────────
monthly_avg = df.groupby(['month_name', 'month'])['revenue_aed'].mean().reset_index()
monthly_avg.columns = ['Month', 'Month_Num', 'Avg Revenue']
monthly_avg = monthly_avg.sort_values('Month_Num')

chart8 = alt.Chart(monthly_avg).mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5).encode(
    x=alt.X('Month:N', sort=list(monthly_avg['Month']),
            title='Month', axis=alt.Axis(labelAngle=-30)),
    y=alt.Y('Avg Revenue:Q', title='Avg Revenue per Transaction (AED)'),
    color=alt.condition(
        alt.datum.Month_Num == 3,
        alt.value(ACCENT),
        alt.value(TEAL)
    ),
    tooltip=[
        alt.Tooltip('Month:N'),
        alt.Tooltip('Avg Revenue:Q', format=',.0f')
    ]
).properties(
    title=alt.TitleParams('Average Revenue by Month — Ramadan Peak (Red = March)',
                          fontSize=16, fontWeight='bold'),
    width=680, height=360
).configure_view(strokeWidth=0).configure_axis(
    labelColor=DARK, titleColor=DARK, gridColor='#EEEEEE'
)

chart8.save('../dashboard/chart8_seasonal_effect.html')
print("✅ Chart 8 saved: Seasonal Revenue")


print("\n🎉 All 8 charts saved to /dashboard/")
print("📂 Open any HTML file in a browser to view interactive charts.")
print("📌 Or open dashboard/index.html for the combined dashboard.")
