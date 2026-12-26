# 🌙 Zippto Night Owl: Are Late-Night Orders Making or Losing Money?

An end-to-end data analytics project investigating the profitability of late-night food delivery operations using order, customer, store, rider, and experiment data.

The project analyzes whether orders placed between **12:00 AM and 4:00 AM IST** generate sustainable contribution margins and evaluates the impact of a free-delivery experiment.

## 🚀 Project Overview

The objective is to understand the business performance of night-time delivery operations and provide data-driven recommendations.

**Key areas covered:**
- Data cleaning and quality validation
- Night vs. day order analysis
- Revenue, cost, and contribution margin analysis
- City-wise profitability
- Customer repeat behavior
- Refund analysis
- Free-delivery A/B experiment
- Interactive business dashboard
- CFO recommendations and AI judgment

## 🛠️ Tools & Technologies

- Python
- Pandas & NumPy
- Matplotlib & Plotly
- SciPy & Statistical Testing
- Streamlit
- Jupyter Notebook
- Git & GitHub

## 📊 Key Business Findings

| Metric | Result |
|---|---:|
| Total cleaned delivered orders | 316,981 |
| Delivered orders since launch | 173,726 |
| Night orders | 29,343 |
| Night order share | 16.89% |
| Day contribution per order | ₹97.17 |
| Night contribution per order | -₹22.78 |
| Night repeat customer rate | 85.72% |
| Night monetary refund rate | 2.72% |

### Important Insights

- Night orders account for 16.89% of delivered orders but generate a negative contribution after allocating fixed night-store costs.
- Night AOV is ₹475.08 compared with ₹575.30 during the day.
- Hyderabad has the lowest contribution per night order at -₹53.96.
- The free-delivery experiment increased night-order frequency by 14.85%, but reduced contribution per assigned customer by ₹12.48.
- The experiment does not provide sufficient evidence to recommend a city-wide free-delivery rollout.

## 📈 Live Dashboard

Explore the interactive Streamlit dashboard:

**[Open Zippto Night Owl Dashboard](https://zippto-night-ow-342.streamlit.app/)**

## 📄 Project Report

Read the complete project report, including methodology, business questions, analysis results, experiment findings, recommendations, and AI judgment.

**[View Final Project Report (PDF)](reports/Zippto_Night_Owl_Project_Report%20(1).pdf)**

## 📁 Project Structure

```text
zippto-night-ow/
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── processed/
│
├── reports/
│   ├── M6_CFO_Memo.md
│   ├── M7_AI_Judgment.md
│   └── Zippto_Night_Owl_Project_Report (1).pdf
│
├── M1_Data_Quality.ipynb
├── 02_M2_Unit_Economics.ipynb
├── 04_M4_Experiment_Readout.ipynb
│
├── README.md
└── requirements.txt
```

## 💡 Business Recommendation

Do not roll out free delivery across all cities at this stage. Focus on improving night-time unit economics through targeted promotions, minimum basket values, delivery-fee optimization, and better store utilization.

## 👨‍💻 Author

**Kuldeep Patidar**

Data Scientist | Data Analyst

[GitHub Profile](https://github.com/Kuldeep9981)

---

*This project was developed as part of the India AI Open Test – Data Analyst (Gen AI) Build Track.*
