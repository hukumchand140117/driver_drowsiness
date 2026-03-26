import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Driver Drowsiness Dashboard", layout="wide")

st.title("🚗 Driver Drowsiness Monitoring Dashboard")

# Load data
df = pd.read_csv("../drowsiness_log.csv")

st.subheader("📊 Raw Data Preview")
st.dataframe(df.tail(20))

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"])

# ------------------ METRICS ------------------
total_alerts = df["drowsy"].sum()
total_drowsy_time = df["eye_closed_seconds"].sum()

col1, col2 = st.columns(2)
col1.metric("🚨 Drowsiness Alerts", int(total_alerts))
col2.metric("😴 Total Drowsy Time (sec)", round(total_drowsy_time, 1))

# ------------------ EAR GRAPH ------------------
st.subheader("👁️ Eye Aspect Ratio Over Time")
fig1, ax1 = plt.subplots()
ax1.plot(df["timestamp"], df["ear"])
ax1.set_xlabel("Time")
ax1.set_ylabel("EAR")
st.pyplot(fig1)

# ------------------ Eye Closure Graph ------------------
st.subheader("⏱️ Eye Closure Duration Over Time")
fig2, ax2 = plt.subplots()
ax2.plot(df["timestamp"], df["eye_closed_seconds"])
ax2.set_xlabel("Time")
ax2.set_ylabel("Seconds")
st.pyplot(fig2)

# ------------------ Fatigue Score ------------------
fatigue_score = min(100, (total_drowsy_time / len(df)) * 100)

st.subheader("🧠 Fatigue Score")
st.progress(int(fatigue_score))
st.write(f"Fatigue Level: **{fatigue_score:.1f}%**")
