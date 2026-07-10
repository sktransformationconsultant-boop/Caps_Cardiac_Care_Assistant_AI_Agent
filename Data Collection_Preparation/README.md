Part 1 — Data Collection & Preparation
Approach:
Source: Kaggle (heart.csv)

Get a Real time data from the Kaggle on Cardiac-Care-Assistant : https://www.kaggle.com/datasets/arezaei81/heartcsv

Contains clinically relevant features: Age, Sex, Chest Pain Type, Resting BP, Cholesterol, Fasting Blood Sugar, ECG results, Max Heart Rate, Exercise Angina, Oldpeak, ST Slope.

Balanced mix of categorical and numerical variables, ideal for supervised ML tasks.

Target Variable: HeartDisease (Yes/No).

This dataset allows us to build a realistic predictive model while keeping computation manageable.


Clean data: remove duplicates, handle missing values, check outliers.

Perform Exploratory Data Analysis (EDA) with statistical summaries and visualizations.

Generate automated profiling (eda_report.html) for deeper insights.

Why:

Ensures data quality before modeling.

Visualizations (histograms, boxplots, heatmaps) reveal relationships between features and disease risk.

Deliverables:

heart_cleaned.csv (clean dataset).

EDA visualizations.

ReadMe documentation.