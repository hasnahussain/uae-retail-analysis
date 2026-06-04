# 🇦🇪 UAE Retail Market Analysis (2022–2024)
> **Beginner Data Analyst Portfolio Project** — End-to-end retail analysis covering data cleaning, hypothesis testing, and interactive dashboards.

---

## 📌 Project Overview

The UAE is one of the fastest-growing retail markets in the Middle East, driven by:
- High purchasing power and large expat population (88% of residents)
- Rapidly growing e-commerce sector
- Major shopping events: **Dubai Shopping Festival**, **Ramadan**, **Eid**
- Diverse consumer base across 7 Emirates

This project analyzes **15,000+ retail transactions** from 2022–2024 across all 7 Emirates to answer real business questions using Python and Altair.

---

## 🎯 Business Questions Answered

| # | Question |
|---|----------|
| 1 | Which Emirates generate the most retail revenue? |
| 2 | Which product categories are most profitable? |
| 3 | How are sales channels (in-store vs e-commerce) shifting? |
| 4 | Does Ramadan significantly boost retail spending? |
| 5 | Which customer segments drive the most value? |
| 6 | What payment methods are UAE consumers adopting? |
| 7 | Are weekends significantly more profitable than weekdays? |

---

## 📂 Project Structure

```
uae-retail-analysis/
│
├── 📁 data/
│   ├── generate_dataset.py      # Dataset generator (synthetic UAE data)
│   ├── uae_retail_raw.csv       # Raw data with intentional dirty data
│   └── uae_retail_clean.csv     # Cleaned dataset (output)
│
├── 📁 notebooks/
│   └── uae_retail_analysis.py   # Full analysis: cleaning → EDA → hypotheses
│
├── 📁 dashboard/
│   ├── generate_charts.py       # Generates all 8 Altair charts
│   ├── index.html               # ⬅️ OPEN THIS — Interactive dashboard
│   ├── chart1_revenue_by_emirate.html
│   ├── chart2_monthly_trend.html
│   ├── chart3_category_revenue.html
│   ├── chart4_channel_mix.html
│   ├── chart5_heatmap.html
│   ├── chart6_payment_methods.html
│   ├── chart7_customer_segments.html
│   └── chart8_seasonal_effect.html
│
├── requirements.txt
└── README.md
```

---

## 🔧 Tools & Libraries

| Tool | Purpose |
|------|---------|
| `Python 3.10+` | Core language |
| `Pandas` | Data manipulation & cleaning |
| `NumPy` | Numerical computations |
| `Altair` | Interactive visualizations |
| `SciPy` | Statistical hypothesis testing |

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/[your-username]/uae-retail-analysis.git
cd uae-retail-analysis
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate the dataset
```bash
python data/generate_dataset.py
```

### 4. Run the full analysis
```bash
python notebooks/uae_retail_analysis.py
```

### 5. Generate charts and open dashboard
```bash
python dashboard/generate_charts.py
```
Then open `dashboard/index.html` in your browser. 🎉

---

## 🧹 Data Cleaning Steps

The raw dataset was intentionally "dirtied" to simulate real-world data quality issues:

| Step | Problem | Solution |
|------|---------|----------|
| 1 | Missing values in `channel`, `payment_method`, `customer_rating` | Filled with mode (categorical) or median (numeric) |
| 2 | 50 duplicate transaction IDs | Removed with `drop_duplicates()` |
| 3 | Inconsistent casing (e.g., `DUBAI` vs `Dubai`) | Standardised with `.str.title()` |
| 4 | Revenue outliers (20× inflated values) | Removed using IQR method |
| 5 | Wrong data types (`date` as string) | Converted with `pd.to_datetime()` |
| 6 | Feature engineering | Added `season`, `is_high_value`, `revenue_per_unit` |

---

## 🧪 Hypothesis Testing Results

| Hypothesis | Test | Result | p-value |
|-----------|------|--------|---------|
| H1: Weekend revenue > Weekday | One-tailed T-test | ❌ Fail to Reject H0 | 0.727 |
| H2: E-Commerce share grew 2022→2024 | Proportion comparison | ✅ Supported | — |
| H3: Ramadan boosts average revenue | One-tailed T-test | ✅ Reject H0 ⭐ | 0.000 |
| H4: Dubai luxury revenue > other emirates | One-tailed T-test | ❌ Fail to Reject H0 | 0.422 |

**Key finding:** Ramadan is the only statistically significant revenue driver (p < 0.001)

---

## 📊 Dashboard Charts

1. **Bar Chart** — Total revenue by Emirate
2. **Line Chart** — Monthly revenue trend (2022–2024) with annotations
3. **Horizontal Bar** — Revenue & margin by product category
4. **Stacked Bar** — Normalized channel mix by year
5. **Heatmap** — Average revenue: Category × Emirate
6. **Donut Chart** — Payment method distribution
7. **Bubble Scatter** — Customer segments: Revenue vs Satisfaction
8. **Bar Chart** — Seasonal revenue by month (Ramadan highlighted)

---

## 💡 Key Insights

1. **🕌 Ramadan is the most impactful sales event** — +22.8% average revenue vs rest of year (statistically significant)
2. **📱 E-Commerce is growing** — Digital channels gaining share year over year
3. **💄 Beauty = Best Margins** — 60% profit margin, highest across all categories
4. **🌍 South Asian expats** are the largest customer segment (~35%)
5. **💳 BNPL is emerging** — tabby/tamara-style payment is growing in UAE
6. **🏙️ Dubai leads, but smaller Emirates are growing** — Ajman, RAK offer expansion opportunities

---

## 📚 Data Sources & Inspiration

- [UAE Federal Competitiveness & Statistics Centre](https://fcsc.gov.ae)
- [Dubai Statistics Centre](https://www.dubaistatistics.gov.ae)
- [Statista — UAE Retail Market](https://www.statista.com/markets/413/topic/961/retail/)
- [Kaggle: UAE E-Commerce Datasets](https://www.kaggle.com/search?q=uae+retail)

> **Note:** The dataset is synthetically generated to simulate realistic UAE retail patterns based on publicly available statistics. It is intended for educational/portfolio purposes.

---

## 🙋 About This Project

This is a **beginner-level portfolio project** demonstrating:
- ✅ Real-world data cleaning workflow
- ✅ Exploratory Data Analysis (EDA)
- ✅ Statistical hypothesis testing
- ✅ Interactive dashboard creation with Altair
- ✅ Business-focused storytelling with data
- ✅ UAE/MENA market context

---

## 📬 Connect

Made with ❤️ by **[Hasna Hussain]**
- GitHub: [@your-username](https://github.com/hasnahussain)
- LinkedIn: [your-linkedin](www.linkedin.com/in/hasna-hussain-29a631221)
- Email: hasnahussain217@gmail.com

⭐ *If you found this useful, please star the repo!*
