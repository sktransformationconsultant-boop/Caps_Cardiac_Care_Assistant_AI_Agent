 Cardiac-Care-Assistant — Capstone Project
 Project Overview
The Cardiac-Care-Assistant is a capstone project designed to predict heart disease risk and provide patient-friendly explanations through a web-based dashboard. It integrates data science, machine learning, and large language models (LLMs) into a single workflow, using the heart.csv dataset from Kaggle.

Dataset Choice
Source: Kaggle (heart.csv)

**Source:** [Heart Disease Dataset — Kaggle (fedesoriano)](https://www.kaggle.com/datasets/fedesoriano/heart-disease-prediction)

Reasoning:

Medium complexity dataset — not too simple, not too complex.

Contains clinically relevant features: Age, Sex, Chest Pain Type, Resting BP, Cholesterol, Fasting Blood Sugar, ECG results, Max Heart Rate, Exercise Angina, Oldpeak, ST Slope.

Balanced mix of categorical and numerical variables, ideal for supervised ML tasks.

Target Variable: HeartDisease (Yes/No).

This dataset allows us to build a realistic predictive model while keeping computation manageable.


Part 3 — LLM API Integration
Approach:

Integrate Ollama (llama3) for natural language explanations.

Secure API keys in .env file.

Use prompt engineering to generate patient-friendly summaries.

Handle JSON responses and errors gracefully.

Why:

Predictions alone are not enough — patients need explanations in plain language.

LLMs bridge the gap between technical outputs and human understanding.

Deliverables:

API integration scripts.

.env file for secure key management.


Part 4 — Streamlit Dashboard
Approach:

Build a web interface with Streamlit.

Allow CSV upload or manual patient entry.

Display predictions + LLM explanations.

Show key metrics: Age distribution, Cholesterol vs Heart Disease, Correlation heatmap.

Why:

Provides an interactive, user-friendly tool for clinicians and patients.

Combines data insights, predictions, and explanations in one place.

Deliverables:

The dashboard is designed to predict the risk of heart disease (High Risk / Low Risk) for patients based on clinical features such as age, blood pressure, cholesterol, chest pain type, and other diagnostic indicators.

How It Works
Data upload: Clinicians can upload patient CSV files. If the file lacks a HeartDisease column, the system automatically adds predictions (Yes/No) for each patient.

Manual entry: Users can input patient details directly into the dashboard across all 11 features (Age, Sex, ChestPainType, RestingBP, Cholesterol, FastingBS, RestingECG, MaxHR, ExerciseAngina, Oldpeak, ST_Slope).

Prediction engine: A trained logistic regression model evaluates the inputs and classifies patients as High Risk or Low Risk.

Visual insights: The dashboard generates plots like age distribution, cholesterol vs. heart disease, and correlation heatmaps to highlight risk factors.

AI summary: An integrated LLM (Ollama) provides a patient‑friendly explanation of predictions and dataset summaries.

KEy Benefits
Consistency: Ensures predictions are aligned with the training dataset features.

Clarity: Visualizations help clinicians quickly spot trends and risk factors.

Accessibility: Works with both uploaded patient files and manual entry.

Explainability: AI summaries make results easier to understand for non‑technical users.

