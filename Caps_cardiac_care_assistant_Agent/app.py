import streamlit as st
import pandas as pd
import joblib
import requests
import matplotlib.pyplot as plt
import seaborn as sns

# Load trained model
model = joblib.load("log_reg_model.pkl")

st.title("🩺 Cardiac-Care-Assistant Dashboard")
st.write("Predict heart disease risk and view key patient metrics.")

# File upload
uploaded_file = st.file_uploader("Upload patient CSV", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("### Patient Data Preview (Before Prediction)")
    st.write(df.head())

    # --- Add HeartDisease predictions if missing ---
    if "HeartDisease" not in df.columns:
        df_encoded = pd.get_dummies(df)

        # Align with model training features
        model_features = model.feature_names_in_
        for col in model_features:
            if col not in df_encoded.columns:
                df_encoded[col] = 0
        df_encoded = df_encoded[model_features]

        predictions = model.predict(df_encoded)
        df["HeartDisease"] = ["Yes" if p == 1 else "No" for p in predictions]

    st.write("### Patient Data with Predictions")
    st.write(df.head())

    # Key Metrics Visualization
    st.write("### Key Metrics Overview")
    fig, ax = plt.subplots(1, 2, figsize=(12, 5))

    # Age distribution
    if "Age" in df.columns:
        sns.histplot(df["Age"], bins=20, kde=True, ax=ax[0])
        ax[0].set_title("Age Distribution")
    else:
        ax[0].text(0.5, 0.5, "No Age column found", ha="center")

    # Cholesterol vs HeartDisease
    if "HeartDisease" in df.columns and "Cholesterol" in df.columns:
        sns.boxplot(x="HeartDisease", y="Cholesterol", data=df, ax=ax[1])
        ax[1].set_title("Cholesterol vs Heart Disease")
    else:
        ax[1].text(0.5, 0.5, "No HeartDisease column found", ha="center")

    st.pyplot(fig)

    # Correlation heatmap (numeric only)
    st.write("### Correlation Heatmap")
    numeric_df = df.select_dtypes(include=["number"])
    if not numeric_df.empty:
        fig, ax = plt.subplots(figsize=(8,6))
        sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", ax=ax)
        st.pyplot(fig)
    else:
        st.warning("No numeric columns available for correlation heatmap.")

 # AI Summary Button
if st.button("Generate AI Summary"):
    # Add explicit word limit instruction
    summary_prompt = (
        f"Provide a clear, patient-friendly summary of this dataset in no more than 1000 words.\n"
        f"{df.describe(include='all').to_string()}"
    )

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3", "prompt": summary_prompt, "options": {"num_predict": 100}},
        stream=True
    )

    ai_summary = ""
    for line in response.iter_lines():
        if line:
            try:
                data = line.decode("utf-8")
                import json
                parsed = json.loads(data)
                ai_summary += parsed.get("response", "")
            except Exception:
                continue

    st.write("### AI Summary")
    st.write(ai_summary if ai_summary else "⚠️ No summary generated. Ensure Ollama server is running and model is pulled.")

st.write("### Manual Patient Entry")

age = st.number_input("Age (20–100)", min_value=20, max_value=100, value=50)
sex = st.selectbox("Sex", ["Male", "Female"])
chestpain = st.selectbox("ChestPainType (0–3)", [0,1,2,3])  # typical dataset encoding
bp = st.number_input("RestingBP (80–200 mmHg)", min_value=80, max_value=200, value=120)
chol = st.number_input("Cholesterol (100–600 mg/dL)", min_value=100, max_value=600, value=200)
fastingbs = st.selectbox("FastingBS (0=Normal, 1=High)", [0,1])
restingecg = st.selectbox("RestingECG (0–2)", [0,1,2])  # dataset encoding
maxhr = st.number_input("MaxHR (60–210 bpm)", min_value=60, max_value=210, value=150)
exerciseangina = st.selectbox("ExerciseAngina (0=No, 1=Yes)", [0,1])
oldpeak = st.number_input("Oldpeak (0.0–6.0)", min_value=0.0, max_value=6.0, value=1.0, step=0.1)
st_slope = st.selectbox("ST_Slope (0–2)", [0,1,2])

if st.button("Predict"):
    input_data = pd.DataFrame([[
        age, sex, chestpain, bp, chol, fastingbs, restingecg,
        maxhr, exerciseangina, oldpeak, st_slope
    ]], columns=[
        "Age","Sex","ChestPainType","RestingBP","Cholesterol","FastingBS",
        "RestingECG","MaxHR","ExerciseAngina","Oldpeak","ST_Slope"
    ])

    # Encode categorical variables
    input_encoded = pd.get_dummies(input_data)

    # Align with model training features
    model_features = model.feature_names_in_
    for col in model_features:
        if col not in input_encoded.columns:
            input_encoded[col] = 0
    input_encoded = input_encoded[model_features]

    prediction = model.predict(input_encoded)[0]
    result = "High Risk" if prediction == 1 else "Low Risk"
    st.success(f"Prediction: {result}")

    # LLM Integration with Ollama
    prompt = f"Explain in simple terms why the patient is predicted as {result}."
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3", "prompt": prompt,"options": {"num_predict": 100}},
        stream=True
    )

    explanation = ""
    for line in response.iter_lines():
        if line:
            try:
                data = line.decode("utf-8")
                import json
                parsed = json.loads(data)
                explanation += parsed.get("response", "")
            except Exception:
                continue

    st.write("AI Agent Explanation:", explanation if explanation else "No explanation generated.")
