# Brent Oil Volatility & Market Risk Analysis

## 📌 Project Overview

This project analyzes the volatility of Brent crude oil prices from 1987 to 2026 to assess market risk and identify key periods of instability, with a particular focus on the impact of the COVID-19 crisis.

The analysis combines Python-based data processing with interactive dashboard visualization in Power BI.

---

## 🎯 Objectives

* Calculate daily returns of Brent oil prices
* Measure market volatility as a proxy for risk
* Analyze rolling volatility over time
* Compare volatility across different periods:

  * Pre-COVID (before 2020)
  * COVID (2020–2021)
  * Post-COVID (2022+)
* Identify how кризисы affect market stability

---

## 📊 Key Insights

* 📈 **Significant increase in volatility during COVID-19**
  Volatility rose from **2.25% (Pre-COVID)** to **5.12% (COVID period)** — more than **2x increase in market risk**

* 📉 **Post-crisis stabilization, but not full recovery**
  Volatility decreased to **2.49%**, but remains above pre-crisis levels

* ⚠️ **Long-term increase in market risk**
  10-year volatility stands at **3.07%**, higher than historical average

* 🔄 **Oil market remains structurally volatile**
  Even after crisis periods, risk does not fully normalize

---

## 🛠️ Tools & Technologies

* **Python** (Pandas, Matplotlib) — data cleaning & analysis
* **Power BI** — interactive dashboard
* **DAX** — KPI calculations and period segmentation

---

## 📈 Dashboard

![Dashboard](images/dashboard.png)

The dashboard includes:

* Price trend of Brent oil
* Rolling volatility (30-day window)
* KPI indicators for different periods
* Interactive filters (date and period selection)

---

## 📂 Project Structure

```
brent-oil-volatility-analysis/
│
├── data/
│   └── brent_clean.csv
│
├── notebooks/
│   └── analysis.ipynb
│
├── scripts/
│   └── data_processing.py
│
├── powerbi/
│   └── dashboard.pbix
│
├── images/
│   └── dashboard.png
│
└── README.md
```

---

## ⚙️ How to Run

1. Clone the repository
2. Open the notebook:

   ```
   notebooks/analysis.ipynb
   ```
3. Run data processing steps
4. Open Power BI dashboard:

   ```
   powerbi/dashboard.pbix
   ```

---

## 📊 Data Description

* Dataset: Brent oil prices
* Period: May 1987 – April 2026
* Frequency: Daily
* Key fields:

  * Date
  * Price
  * Return (calculated)
  * Rolling Volatility (30-day)

---

## 🧠 Analytical Approach

* Time series analysis
* Volatility estimation using standard deviation
* Rolling window analysis (30 days)
* Period segmentation (Pre-COVID, COVID, Post-COVID)

---

## 🚀 Project Value

This project demonstrates:

* Strong understanding of financial metrics (volatility, risk)
* Ability to work with time series data
* Data cleaning and transformation skills
* Business-oriented data storytelling
* Dashboard design and visualization skills

---

## 📬 Contact
abiyev.farid01@gmail.com

If you have any questions or feedback, feel free to reach out.
