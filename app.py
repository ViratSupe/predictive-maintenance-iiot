import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# 1. Load the Brains
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, 'rul_model.joblib')
scaler_path = os.path.join(BASE_DIR, 'scaler.joblib')

model = joblib.load(model_path)
scaler = joblib.load(scaler_path)
# 2. Page Configuration
st.set_page_config(page_title="Industrial IIoT | Predictive Maintenance", layout="wide")

st.title("🏭 Turbine Engine Health Monitor")
st.markdown("### Predict Remaining Useful Life (RUL) based on Sensor Data")

# 3. Sidebar for Inputs
st.sidebar.header("Manual Sensor Input")
st.sidebar.write("Adjust simulated sensor values below:")

# We'll create sliders for the top 3 important sensors you found
s_11 = st.sidebar.slider("Sensor 11 (Static Pressure)", 46.0, 49.0, 47.5)
s_9 = st.sidebar.slider("Sensor 9 (Fan Speed)", 8000.0, 9200.0, 8400.0)
s_4 = st.sidebar.slider("Sensor 4 (High Pressure Temp)", 1300.0, 1500.0, 1400.0)
time_cycles = st.sidebar.number_input("Current Cycle Age", value=100)

# 4. Prediction Logic
# 4. Prediction Logic
if st.button("Analyze Engine Health"):
    # 1. Create a dataframe with the EXACT columns and order the model expects
    input_data = pd.DataFrame(columns=model.feature_names_in_)
    input_data.loc[0] = 0  # Fill with 0s initially so no missing values exist
    
    # 2. Update with the user inputs from the sliders
    input_data['s_11'] = s_11
    input_data['s_9'] = s_9
    input_data['s_4'] = s_4
    input_data['time_cycles'] = time_cycles
    
    # 3. Handle Scaling correctly
    # The scaler only knows about the specific sensor columns it was trained on
    scale_cols = scaler.feature_names_in_
    missing_cols = ['s_1', 's_10', 's_18', 's_19', 'setting_3']
    for col in missing_cols:
        if col not in input_data.columns:
            input_data[col] = 0.0
    
    # Extract just those columns, scale them, and put them back into input_data
    input_data[scale_cols] = scaler.transform(input_data[scale_cols])
    expected_cols = model.feature_names_in_
    input_data = input_data[expected_cols]
    
    # 4. Predict!
    prediction = model.predict(input_data)[0]
    
    # 5. Display Results
    st.metric(label="Predicted Remaining Useful Life", value=f"{int(prediction)} Cycles")
    
    # Visual Logic
    if prediction < 50:
        st.error("⚠️ CRITICAL WARNING: Maintenance Required Immediately!")
    elif prediction < 100:
        st.warning("⚠️ Alert: Schedule Maintenance Soon")
    else:
        st.success("✅ System Healthy")
