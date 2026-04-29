import streamlit as st
import psutil
import numpy as np
import pickle
import pandas as pd
import time
import os
from interface import render_ui

# ❌ REMOVE STREAMLIT MENU
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

st.set_page_config(layout="wide")

# Load model
model = pickle.load(open("model.pkl", "rb"))

# System data
path = "C:\\" if os.name == "nt" else "/"

cpu = psutil.cpu_percent()
ram = psutil.virtual_memory().percent
disk = psutil.disk_usage(path).percent

# Store history
if "history" not in st.session_state:
    st.session_state.history = []

st.session_state.history.append({
    "CPU": cpu,
    "RAM": ram
})

df = pd.DataFrame(st.session_state.history)

# Prediction
input_data = np.array([[cpu, ram, disk]])
pred = model.predict(input_data)[0]
prob = model.predict_proba(input_data)[0]
confidence = max(prob)

# UI
render_ui(cpu, ram, disk, pred, confidence, df)

# Auto refresh
time.sleep(2)
st.rerun()