# ===== app.py =====

import streamlit as st
import pickle
import numpy as np

# Load model
with open("placement_model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("🎓 College Placement Prediction")

st.write("Enter student details:")

# Example inputs – adjust count/order to your dataset
feature_1 = st.number_input("CGPA", min_value=0.0, max_value=10.0)
feature_2 = st.number_input("Internships", min_value=0)
feature_3 = st.number_input("Projects", min_value=0)
feature_4 = st.number_input("Aptitude Score", min_value=0.0)
feature_5 = st.number_input("Soft Skills Score", min_value=0.0)

if st.button("Predict"):
    input_data = np.array([[feature_1, feature_2, feature_3, feature_4, feature_5]])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("✅ Student is likely to be Placed")
    else:
        st.error("❌ Student is unlikely to be Placed")
