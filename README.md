# SmartCart Customer Segmentation System

## Project Overview

SmartCart is a growing e-commerce platform operating across multiple countries. Despite collecting rich customer data (2,240 customers with 22 attributes), the company currently applies generic marketing strategies to all customers.

This project builds an intelligent customer segmentation system using unsupervised machine learning to identify meaningful customer groups based on behaviour, engagement, and loyalty patterns.

The goal is to support personalised marketing, improve retention strategies, and enable data-driven decision-making.

---

## Problem Statement

SmartCart currently lacks clear insight into customer behaviour patterns, leading to:

- Inefficient marketing spend  
- Missed high-value customer opportunities  
- Delayed identification of churn-prone users  

This project implements clustering algorithms to discover hidden behavioural structures and group customers into actionable segments.

---

## Dataset Description

The dataset contains 2,240 customer records and includes:

### Customer Demographics
- Year_Birth
- Education
- Marital_Status
- Income
- Kidhome
- Teenhome
- Dt_Customer

### Purchase Behaviour (Spending)
- MntWines
- MntFruits
- MntMeatProducts
- MntFishProducts
- MntSweetProducts
- MntGoldProds

### Purchase Behaviour (Frequency)
- NumDealsPurchases
- NumWebPurchases
- NumCatalogPurchases
- NumStorePurchases
- NumWebVisitsMonth

### Engagement Indicators
- Recency
- Complain

## Project Structure

```
smartcart-customer-segmentation/
│
├── data/                  # Dataset (ignored via .gitignore)
├── notebooks/             
│   └── smartcart_analysis.ipynb
├── src/                   
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── clustering.py
├── outputs/
├── requirements.txt
└── README.md
```

---

## Methodology

### 1. Data Preprocessing
- Missing income imputed using median
- Date parsing handled with day-first format
- Outliers removed from income and age
- Safe pandas operations

### 2. Feature Engineering
- Age calculated dynamically
- Customer tenure computed from enrollment date
- Total_Spending created by aggregating product categories
- Household composition indicators derived

### 3. Encoding & Scaling
- Categorical variables encoded
- Features standardised using StandardScaler

### 4. Dimensionality Reduction
- Principal Component Analysis (PCA)
- Reduced dimensionality for improved clustering and visualisation

### 5. Clustering
- KMeans algorithm applied
- Elbow Method used to determine optimal clusters
- Silhouette Score used for validation
- Cluster labels assigned back to dataset for interpretation

---

## Key Outcomes

- Identified distinct behavioural customer segments
- Differentiated high-value and low-engagement customers
- Enabled targeted marketing strategies
- Provided framework for retention optimisation

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- PCA
- KMeans
- Matplotlib
- Seaborn

---

## Technical Highlights

- Modular architecture (separated logic in src/)
- Reusable clustering functions
- Clean project structure
- Industry-style pipeline implementation
- Business-focused interpretation of ML output

---

## Author

Developed as part of an AI/ML customer intelligence system to demonstrate end-to-end unsupervised learning pipeline development.