# import streamlit as st
# import numpy as np
# import pickle

# st.title("Multiple Disease Prediction System")

# diabetes_model = pickle.load(open("diabetes_model.sav", "rb"))
# diabetes_scaler = pickle.load(open("diabetes_scaler.sav", "rb"))

# heart_model = pickle.load(open("heart_model.sav", "rb"))
# heart_scaler = pickle.load(open("heart_scaler.sav", "rb"))

# parkinson_model = pickle.load(open("parkinson_model.sav", "rb"))
# parkinson_scaler = pickle.load(open("parkinson_scaler.sav", "rb"))

# option = st.sidebar.selectbox("Select Disease", ["Diabetes", "Heart Disease", "Parkinson's"])

# if option == "Diabetes":
#     Preg = st.number_input("Pregnancies")
#     Glu = st.number_input("Glucose")
#     BP = st.number_input("Blood Pressure")
#     Skin = st.number_input("Skin Thickness")
#     Ins = st.number_input("Insulin")
#     BMI = st.number_input("BMI")
#     DPF = st.number_input("Diabetes Pedigree Function")
#     Age = st.number_input("Age")

#     if st.button("Predict"):
#         arr = np.array([[Preg, Glu, BP, Skin, Ins, BMI, DPF, Age]])
#         arr = diabetes_scaler.transform(arr)
#         pred = diabetes_model.predict(arr)
#         st.success("Diabetic" if pred[0] else "Not Diabetic")

# elif option == "Heart Disease":
#     age = st.number_input("Age")
#     sex = st.number_input("Sex (1=Male, 0=Female)")
#     cp = st.number_input("Chest Pain Type")
#     bp = st.number_input("Resting BP")
#     chol = st.number_input("Cholesterol")
#     fbs = st.number_input("Fasting Blood Sugar")
#     restecg = st.number_input("Rest ECG")
#     thalach = st.number_input("Max Heart Rate")
#     exang = st.number_input("Exercise Angina")
#     oldpeak = st.number_input("Oldpeak")
#     slope = st.number_input("Slope")
#     ca = st.number_input("CA")
#     thal = st.number_input("Thal")

#     if st.button("Predict"):
#         arr = heart_scaler.transform([[age, sex, cp, bp, chol, fbs, restecg,
#                                        thalach, exang, oldpeak, slope, ca, thal]])
#         pred = heart_model.predict(arr)
#         st.success("Heart Disease Detected" if pred[0] else "No Heart Disease")

# else:
#     st.write("Enter 22 features for Parkinson’s dataset:")
#     inputs = []
#     for i in range(22):
#         inputs.append(st.number_input(f"Feature {i+1}"))

#     if st.button("Predict"):
#         arr = parkinson_scaler.transform([inputs])
#         pred = parkinson_model.predict(arr)
#         st.success("Parkinson's Detected" if pred[0] else "Healthy")