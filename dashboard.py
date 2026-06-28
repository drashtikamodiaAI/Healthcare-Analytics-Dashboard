import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="Healthcare Analytics Dashboard",
    page_icon="🏥",
    layout="wide"
)

# ----------------------------
# Load Dataset
# ----------------------------
df = pd.read_csv("healthcare_dataset.csv")
# ----------------------------
# Sidebar Filters
# ----------------------------

st.sidebar.header("Dashboard Filters")

gender = st.sidebar.selectbox(
    "Select Gender",
    ["All"] + sorted(df["Gender"].unique().tolist())
)

condition = st.sidebar.selectbox(
    "Medical Condition",
    ["All"] + sorted(df["Medical Condition"].unique().tolist())
)

if gender != "All":
    df = df[df["Gender"] == gender]

if condition != "All":
    df = df[df["Medical Condition"] == condition]
# ----------------------------
# Dashboard Title
# ----------------------------
st.title("🏥 Healthcare Analytics Dashboard")
st.write("Built using Python, Pandas and Streamlit")

# ----------------------------
# KPI Cards
# ----------------------------

col1,col2,col3,col4,col5,col6 = st.columns(6)

with col1:
    st.metric("Patients", len(df))

with col2:
    st.metric("Male", (df["Gender"]=="Male").sum())

with col3:
    st.metric("Female", (df["Gender"]=="Female").sum())

with col4:
    st.metric("Average Age", round(df["Age"].mean(),1))

with col5:
    st.metric("Avg Billing",
              f"${df['Billing Amount'].mean():,.0f}")

with col6:
    st.metric("Conditions",
              df["Medical Condition"].nunique())
    left,right = st.columns(2)

left, right = st.columns(2)

with left:
    st.subheader("📊 Medical Condition Distribution")

    condition_counts = (
        df["Medical Condition"]
        .value_counts()
        .reset_index()
    )

    condition_counts.columns = ["Condition", "Patients"]

    fig = px.bar(
        condition_counts,
        x="Condition",
        y="Patients",
        color="Patients",
        text_auto=True,
        title="Patients by Medical Condition"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("🩸 Blood Group Distribution")

    blood = (
        df["Blood Type"]
        .value_counts()
        .reset_index()
    )

    blood.columns = ["Blood Group", "Patients"]

    fig = px.pie(
        blood,
        names="Blood Group",
        values="Patients",
        hole=0.45
    )

    st.plotly_chart(fig, use_container_width=True)



st.subheader("📋 Patient Dataset")
search = st.text_input("🔍 Search Hospital")

if search:
    filtered_df = df[df["Hospital"].str.contains(search, case=False)]
else:
    filtered_df = df

st.dataframe(filtered_df)
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download Filtered Data",
    csv,
    "filtered_healthcare_data.csv",
    "text/csv"
)
st.divider()

st.subheader("💰 Billing Amount Distribution")

fig = px.histogram(
    df,
    x="Billing Amount",
    nbins=30,
    color_discrete_sequence=["#00CC96"]
)

st.plotly_chart(fig, use_container_width=True)
st.subheader("🏥 Insurance Providers")

insurance = (
    df["Insurance Provider"]
    .value_counts()
    .reset_index()
)

insurance.columns = ["Provider", "Patients"]

fig = px.bar(
    insurance,
    x="Provider",
    y="Patients",
    color="Patients",
    text_auto=True
)

st.plotly_chart(fig, use_container_width=True)
st.subheader("👨 Gender Distribution")

gender = (
    df["Gender"]
    .value_counts()
    .reset_index()
)

gender.columns = ["Gender", "Patients"]

fig = px.pie(
    gender,
    names="Gender",
    values="Patients",
    hole=0.5
)

st.plotly_chart(fig, use_container_width=True)
st.subheader("🚑 Admission Type")

admission = (
    df["Admission Type"]
    .value_counts()
    .reset_index()
)

admission.columns = ["Admission", "Patients"]

fig = px.bar(
    admission,
    x="Admission",
    y="Patients",
    color="Patients",
    text_auto=True
)

st.plotly_chart(fig, use_container_width=True)
st.divider()

st.caption(
    "Healthcare Analytics Dashboard | Built by Drashti Kamodia | Python • Pandas • Plotly • Streamlit"
)