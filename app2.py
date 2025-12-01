import streamlit as st
import pickle
import numpy as np

# Load models
diabetes_model = pickle.load(open("diabetes_model.sav", "rb"))
heart_model = pickle.load(open("heart_model.sav", "rb"))
parkinson_model = pickle.load(open("parkinson_model.sav", "rb"))
insurance_model = pickle.load(open("medicalinsurance_model.sav", "rb"))


st.title("🧬 Multiple Disease + Health Insurance Prediction System")

st.write("Select any option to start prediction:")

# Buttons
# selected = st.sidebar.selectbox(
#     "Choose Disease",
#     ["Diabetes ","Heart Disease ","Parkinson's Disease"]
# )
col1, col2 = st.columns(2)
with col1:
    diabetes_btn = st.button("Diabetes Prediction")
    heart_btn = st.button("Heart Disease Prediction")
with col2:
    parkinson_btn = st.button("Parkinson’s Prediction")
    insurance_btn = st.button("Health Insurance Prediction")
if diabetes_btn:
    st.header("Diabetes Prediction")

    Pregnancies = st.number_input("Pregnancies", 0, 20)
    Glucose = st.number_input("Glucose Level", 0, 300)
    BloodPressure = st.number_input("Blood Pressure", 0, 200)
    SkinThickness = st.number_input("Skin Thickness", 0, 100)
    Insulin = st.number_input("Insulin", 0, 900)
    BMI = st.number_input("BMI", 0.0, 70.0)
    DiabetesPedigreeFunction = st.number_input("DPF", 0.0, 3.0)
    Age = st.number_input("Age", 1, 120)

    if st.button("Predict Diabetes"):
        data = np.array([[Pregnancies, Glucose, BloodPressure,
                          SkinThickness, Insulin, BMI,
                          DiabetesPedigreeFunction, Age]])
        result = diabetes_model.predict(data)

        if result[0] == 1:
            st.error("🔴 Diabetes Detected")
        else:
            st.success("🟢 No Diabetes")


if heart_btn:
    st.header("Heart Disease Prediction")

    age = st.number_input("Age", 1, 120)
    sex = st.selectbox("Sex", [0, 1])
    cp = st.selectbox("Chest Pain Type", [0, 1, 2, 3])
    trestbps = st.number_input("Resting BP", 0, 300)
    chol = st.number_input("Cholesterol", 0, 600)
    fbs = st.selectbox("Fasting Blood Sugar > 120", [0, 1])
    restecg = st.selectbox("Rest ECG", [0, 1, 2])
    thalach = st.number_input("Max Heart Rate", 0, 250)
    exang = st.selectbox("Exercise Induced Angina", [0, 1])
    oldpeak = st.number_input("ST Depression", 0.0, 10.0)
    slope = st.selectbox("Slope", [0, 1, 2])
    ca = st.selectbox("CA", [0, 1, 2, 3])
    thal = st.selectbox("Thal", [1, 2, 3])

    if st.button("Predict Heart Disease"):
        data = np.array([[age, sex, cp, trestbps, chol, fbs, restecg,
                          thalach, exang, oldpeak, slope, ca, thal]])

        result = heart_model.predict(data)

        if result[0] == 1:
            st.error("🔴 Heart Disease Detected")
        else:
            st.success("🟢 No Heart Disease")


if parkinson_btn:
    st.header("parkinson's Disease prediction")
    st.write("Fill the below medical voice parameters:")

    col1, col2, col3 = st.columns(3)

    with col1:
        fo = st.number_input("MDVP:Fo(Hz)")
        fhi = st.number_input("MDVP:Fhi(Hz)")
        flo = st.number_input("MDVP:Flo(Hz)")
        jitter_percent = st.number_input("Jitter(%)")
        jitter_abs = st.number_input("Jitter(Abs)")
        rap = st.number_input("MDVP:RAP")
        ppq = st.number_input("MDVP:PPQ")
        ddp = st.number_input("Jitter:DDP")

    with col2:
        shimmer = st.number_input("Shimmer")
        shimmer_db = st.number_input("Shimmer(dB)")
        apq3 = st.number_input("Shimmer:APQ3")
        apq5 = st.number_input("Shimmer:APQ5")
        mdvp_apq = st.number_input("MDVP:APQ")
        dda = st.number_input("Shimmer:DDA")
        nhr = st.number_input("NHR")
        hnr = st.number_input("HNR")

    with col3:
        rpde = st.number_input("RPDE")
        dfa = st.number_input("DFA")
        spread1 = st.number_input("Spread1")
        spread2 = st.number_input("Spread2")
        d2 = st.number_input("D2")
        ppe = st.number_input("PPE")

    if st.button("Predict Parkinson's"):
        input_data = np.array([[fo, fhi, flo, jitter_percent, jitter_abs, rap, ppq, ddp,
                                shimmer, shimmer_db, apq3, apq5, mdvp_apq, dda,
                                nhr, hnr, rpde, dfa, spread1, spread2, d2, ppe]])

        result = parkinson_model.predict(input_data)

        if result[0] == 1:
            st.error("🔴 Parkinson’s Disease Detected")
        else:
            st.success("🟢 No Parkinson’s Disease")         



if insurance_btn == "Health Insurance":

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