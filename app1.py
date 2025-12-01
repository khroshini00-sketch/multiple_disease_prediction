import pickle
import streamlit as st
import numpy as np

# --- Load Saved Models ---
diabetes_model = pickle.load(open("diabetes_model.sav", "rb"))
heart_model = pickle.load(open("heart_model.sav", "rb"))
parkinson_model = pickle.load(open("parkinson_model.sav", "rb"))
insurance_model = pickle.load(open("medicalinsurance_model.sav", "rb"))
st.set_page_config(page_title="Multiple Disease Prediction", layout="centered")

st.title("🧬 Multiple Disease Prediction System")
st.write("Predict Diabetes, Heart Disease, or Parkinson's Disease using ML Models")

# Sidebar menu
selected = st.sidebar.selectbox(
    "Choose Disease",
    ["Diabetes ","Heart Disease ","Parkinson's Disease"]
)

# ------------------------- DIABETES -------------------------
if selected == "Diabetes":
    st.header("Diabetes Prediction")

    Pregnancies = st.number_input("Pregnancies", 0, 20)
    Glucose = st.number_input("Glucose Level", 0, 300)
    BloodPressure = st.number_input("Blood Pressure", 0, 200)
    SkinThickness = st.number_input("Skin Thickness", 0, 100)
    Insulin = st.number_input("Insulin", 0, 900)
    BMI = st.number_input("BMI", 0.0, 70.0)
    DiabetesPedigreeFunction = st.number_input("Diabetes Pedigree Function", 0.0, 3.0)
    Age = st.number_input("Age", 1, 120)

    if st.button("Predict Diabetes"):
        features = np.array([[Pregnancies, Glucose, BloodPressure,
                              SkinThickness, Insulin, BMI,
                              DiabetesPedigreeFunction, Age]])

        prediction = diabetes_model.predict(features)

        if prediction[0] == 1:
            st.error("🔴 The person has Diabetes")
        else:
            st.success("🟢 The person does NOT have Diabetes")


# ------------------------- HEART DISEASE -------------------------
if selected == "Heart Disease":
    st.header("Heart Disease Prediction")

    age = st.number_input("Age", 1, 120)
    sex = st.selectbox("Sex", [0, 1])  # 0=Female, 1=Male
    cp = st.selectbox("Chest Pain Type (0-3)", [0, 1, 2, 3])
    trestbps = st.number_input("Resting Blood Pressure", 0, 300)
    chol = st.number_input("Cholesterol", 0, 600)
    fbs = st.selectbox("Fasting Blood Sugar >120 mg/dl (1=True, 0=False)", [0, 1])
    restecg = st.selectbox("Resting ECG (0,1,2)", [0, 1, 2])
    thalach = st.number_input("Max Heart Rate", 0, 250)
    exang = st.selectbox("Exercise Induced Angina (1=Yes, 0=No)", [0, 1])
    oldpeak = st.number_input("ST Depression", 0.0, 10.0)
    slope = st.selectbox("Slope (0,1,2)", [0, 1, 2])
    ca = st.selectbox("Major Vessels (0-3)", [0, 1, 2, 3])
    thal = st.selectbox("Thal (1,2,3)", [1, 2, 3])

    if st.button("Predict Heart Disease"):
        features = np.array([[age, sex, cp, trestbps, chol, fbs, restecg,
                              thalach, exang, oldpeak, slope, ca, thal]])

        prediction = heart_model.predict(features)

        if prediction[0] == 1:
            st.error("🔴 The person has Heart Disease")
        else:
            st.success("🟢 The person does NOT have Heart Disease")


# ------------------------- PARKINSON'S -------------------------
if selected == "Parkinson's Disease":
    st.header("Parkinson's Disease Prediction")

    st.write("Enter the following voice-measurement values:")

    # 22 features
    fo = st.number_input("MDVP:Fo(Hz)")
    fhi = st.number_input("MDVP:Fhi(Hz)")
    flo = st.number_input("MDVP:Flo(Hz)")
    Jitter_percent = st.number_input("MDVP:Jitter(%)")
    Jitter_Abs = st.number_input("MDVP:Jitter(Abs)")
    RAP = st.number_input("MDVP:RAP")
    PPQ = st.number_input("MDVP:PPQ")
    DDP = st.number_input("Jitter:DDP")
    Shimmer = st.number_input("MDVP:Shimmer")
    Shimmer_dB = st.number_input("MDVP:Shimmer(dB)")
    APQ3 = st.number_input("Shimmer:APQ3")
    APQ5 = st.number_input("Shimmer:APQ5")
    APQ = st.number_input("MDVP:APQ")
    DDA = st.number_input("Shimmer:DDA")
    NHR = st.number_input("NHR")
    HNR = st.number_input("HNR")
    RPDE = st.number_input("RPDE")
    DFA = st.number_input("DFA")
    spread1 = st.number_input("spread1")
    spread2 = st.number_input("spread2")
    D2 = st.number_input("D2")
    PPE = st.number_input("PPE")

    if st.button("Predict Parkinson's"):
        features = np.array([[fo, fhi, flo, Jitter_percent, Jitter_Abs,
                              RAP, PPQ, DDP, Shimmer, Shimmer_dB,
                              APQ3, APQ5, APQ, DDA, NHR, HNR,
                              RPDE, DFA, spread1, spread2, D2, PPE]])

        prediction = parkinson_model.predict(features)

        if prediction[0] == 1:
            st.error("🔴 The person has Parkinson's Disease")
        else:
            st.success("🟢 The person does NOT have Parkinson's Disease")
          

if selected == "Health Insurance":

    st.header("Health Insurance Risk Prediction")

    st.write("Enter the required information below:")

    age = st.number_input("Age")
    sex = st.selectbox("Sex", ["male", "female"])
    income = st.number_input("Income")
    bmi = st.number_input("BMI")

    smoker = st.selectbox("Smoker", ["yes", "no"])
    alcohol = st.selectbox("Alcohol Frequency", ["none", "low", "medium", "high"])

    visits = st.number_input("Visits Last Year")
    hospital_3yrs = st.number_input("Hospitalizations Last 3 Years")
    bp_sys = st.number_input("Systolic BP")
    bp_dia = st.number_input("Diastolic BP")
    
    diabetes = st.selectbox("Diabetes", ["yes", "no"])
    hypertension = st.selectbox("Hypertension", ["yes", "no"])
    cancer = st.selectbox("Cancer", ["yes", "no"])
    copd = st.selectbox("COPD", ["yes", "no"])

    if st.button("Predict Insurance Risk"):
        
        input_data = np.array([[age, sex, income, bmi, smoker, alcohol,
                                visits, hospital_3yrs, bp_sys, bp_dia,
                                diabetes, hypertension, cancer, copd]])
        
        # Encode manually if needed
        # Predict
        prediction = insurance_model.predict(input_data)

        if prediction[0] == 1:
            st.error("🔴 High Risk Insurance Applicant")
        else:
            st.success("🟢 Low Risk Insurance Applicant")