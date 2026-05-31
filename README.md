# 🛒 Olist E-Commerce Analytics Platform

> **Live Demo:** [Check out the live dashboard here!](https://ecommerce-dashboard-d88byykqtvxxbvvactvmvp.streamlit.app/)

An interactive e-commerce analytics dashboard built with Streamlit.

## 📖 Overview
This project is an end-to-end Business Intelligence (BI) platform built to analyze over 100,000 real-world e-commerce transactions. By processing over 1 million individual data points, this dashboard transforms raw relational data into actionable business strategy, offering insights into customer behavior, supply chain efficiency, and revenue growth. 

## 🚀 Key Features & Core Concepts
This dashboard is split into 10 specialized modules, utilizing advanced data science and business analytics concepts:

* **Customer Segmentation (RFM):** Uses Recency, Frequency, and Monetary value to cluster customers into actionable segments (e.g., Champions, At Risk).
* **Cohort Retention Analysis:** Visualizes quarterly customer retention using cohort matrix heatmaps.
* **Logistics & Supply Chain:** Analyzes state-level delivery performance, calculates SLA breach rates (late deliveries), and correlates delivery speed directly to customer review scores.
* **Predictive Forecasting:** Implements linear regression (via SciPy) to project 3-month future revenue trends based on historical baseline data.
* **Pareto Principle (80/20 Rule):** Automatically visualizes revenue concentration to identify the top 20% of customers and sellers driving 80% of platform revenue.
* **Automated Anomaly Detection:** Statistically isolates top 1% high-value orders and extreme delivery delays for immediate VIP review.

## 💻 Tech Stack
* **Language:** Python 3
* **Frontend/Framework:** Streamlit (with custom dark-theme CSS injection)
* **Data Manipulation:** Pandas, NumPy
* **Data Visualization:** Plotly (Express & Graph Objects)
* **Statistical Analysis:** SciPy

## 📊 The Dataset
The data used in this project is the **[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)**, sourced from Kaggle. 

It consists of 8 interconnected CSV datasets, including:
* Orders, Items, and Products
* Customer and Seller Demographics
* Payments and Reviews
* Category Name Translations

## ⚙️ How to Run Locally

To execute this dashboard on your local machine, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/r1shit-ja1n/ecommerce-dashboard.git](https://github.com/r1shit-ja1n/ecommerce-dashboard.git)
   cd ecommerce-dashboard
Install the required dependencies:

Bash
pip install -r requirements.txt
Run the Streamlit application:

Bash
streamlit run app.py
The dashboard will automatically open in your default web browser at http://localhost:8501.

## ☁️ Deployment
This application is fully deployed and hosted on Streamlit Community Cloud. The deployment pipeline is connected directly to the main branch of this repository, ensuring continuous delivery—any new commits pushed to GitHub instantly trigger a live rebuild of the dashboard.

Developed by Rishit Jain
