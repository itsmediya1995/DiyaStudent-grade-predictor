import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("student_model.pkl")

st.title("🎓 Student Grade Predictor")

gender = st.selectbox("Gender", ["Male", "Female"])

attendance = st.slider("Attendance Rate", 0, 100, 80)

study_hours = st.slider("Study Hours Per Week", 0, 40, 15)

previous_grade = st.slider("Previous Grade", 0, 100, 75)

activities = st.slider("Extracurricular Activities", 0, 5, 1)

parental_support = st.selectbox(
    "Parental Support",
    ["Low", "Medium", "High"]
)

# Convert text to numbers

gender = 0 if gender == "Male" else 1

support_map = {
    "Low": 0,
    "Medium": 1,
    "High": 2
}

parental_support = support_map[parental_support]

if st.button("Predict Grade"):

    data = np.array([
        [
            gender,
            attendance,
            study_hours,
            previous_grade,
            activities,
            parental_support
        ]
    ])

    prediction = model.predict(data)

    st.success(
        f"Predicted Final Grade: {prediction[0]:.2f}"
    )