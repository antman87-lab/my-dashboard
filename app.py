import streamlit as st
import pandas as pd
import plotly.express as px

# Theme Colors
LIONS_BLUE = '#0076B6'
LIONS_SILVER = '#B0B7BC'

st.set_page_config(layout="wide", page_title="Interactive BI Dashboard")

# Custom Detroit Lions Styling
st.markdown(f"""
    <style>
    .stApp {{ background-color: {LIONS_SILVER}; }}
    [data-testid="stMetricValue"] {{ color: {LIONS_BLUE}; font-weight: bold; }}
    .insight-card {{ background-color: {LIONS_BLUE}; color: white; padding: 20px; border-radius: 10px; margin-top: 20px; }}
    </style>
    """, unsafe_allow_html=True)

# File Uploader for Interactive Refresh
uploaded_file = st.sidebar.file_uploader("Upload New Dataset (CSV)", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    # Fallback to demo data
    df = pd.read_csv('bi_students.csv')

# Filters
st.sidebar.header("Filter Options")
gpa_filter = st.sidebar.slider("Minimum GPA", float(df.gpa.min()), float(df.gpa.max()), float(df.gpa.min()))
filtered_df = df[df.gpa >= gpa_filter]

# KPI Row
st.title("🦁 Live Performance Dashboard")
k1, k2, k3 = st.columns(3)
k1.metric("Total Students", len(filtered_df))
k2.metric("Avg Study Hours", f"{filtered_df.hours_studied.mean():.1f}h")
k3.metric("Avg Exam Score", f"{filtered_df.exam_score.mean():.1f}%")

# Charts
c1, c2 = st.columns([2, 1])
with c1:
    fig = px.scatter(filtered_df, x="hours_studied", y="exam_score", color="attendance_pct", 
                     title="Study Hours vs Exam Score", color_continuous_scale='Blues')
    st.plotly_chart(fig, use_container_width=True)
with c2:
    fig2 = px.histogram(filtered_df, x="exam_score", title="Score Distribution", color_discrete_sequence=[LIONS_BLUE])
    st.plotly_chart(fig2, use_container_width=True)

# Automated Insights
st.markdown(f'<div class="insight-card"><h3>💡 Top Anomalies</h3>'
            f'• Highest score: {filtered_df.exam_score.max()}%<br>'
            f'• Most dedicated student: {filtered_df.hours_studied.max()} hours studied<br>'
            f'• Correlation Strength: {filtered_df.hours_studied.corr(filtered_df.exam_score):.2f}</div>', 
            unsafe_allow_html=True)
