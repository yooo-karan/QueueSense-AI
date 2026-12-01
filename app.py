
# ============================================
# QUEUESENSE AI
# Mathematics Behind Smarter Queues
# Class XI STEM Club Project
# ============================================

# SECTION 1: IMPORT LIBRARIES

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


# SECTION 2: PAGE CONFIGURATION

st.set_page_config(
    page_title="QueueSense AI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 QueueSense AI")
st.subheader("Mathematics Behind Smarter Queues")

st.write(
    "An interactive data analytics system "
    "for understanding and predicting queue behaviour."
)


# SECTION 3: LOAD DATA

st.sidebar.header("Data Management")

uploaded_file = st.sidebar.file_uploader(
    "Upload your research CSV",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        source = "Your uploaded research data"
    except Exception:
        st.error("Unable to read the uploaded CSV.")
        st.stop()
else:
    try:
        df = pd.read_csv("queue_data.csv")
        source = "Local research CSV"
    except FileNotFoundError:
        st.error(
            "queue_data.csv not found. "
            "Place it beside app.py."
        )
        st.stop()

st.info(f"Data source: {source}")


# SECTION 4: VALIDATE DATA

required_columns = [
    "duration_min",
    "arrivals",
    "served",
    "avg_wait_min",
    "max_queue"
]

if not all(col in df.columns for col in required_columns):
    st.error(
        "Your CSV is missing one or more required columns."
    )
    st.stop()

for col in required_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=required_columns)

df = df[
    (df["duration_min"] > 0) &
    (df["arrivals"] >= 0) &
    (df["served"] >= 0) &
    (df["avg_wait_min"] >= 0) &
    (df["max_queue"] >= 0)
]

if df.empty:
    st.error("No valid observations available.")
    st.stop()


# SECTION 5: MATHEMATICAL ANALYSIS

total_time = df["duration_min"].sum()

total_arrivals = df["arrivals"].sum()
total_served = df["served"].sum()

arrival_rate = total_arrivals / total_time
service_rate = total_served / total_time

mean_wait = df["avg_wait_min"].mean()
median_wait = df["avg_wait_min"].median()

std_wait = df["avg_wait_min"].std()

weighted_wait = np.average(
    df["avg_wait_min"],
    weights=np.maximum(df["arrivals"], 1)
)

correlation = df[
    ["max_queue", "avg_wait_min"]
].corr().iloc[0, 1]


# SECTION 6: DASHBOARD METRICS

st.divider()

st.header("Research Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Arrivals", int(total_arrivals))

c2.metric("Total Served", int(total_served))

c3.metric("Average Waiting Time",
          f"{mean_wait:.2f} min")

c4.metric("Maximum Queue",
          int(df["max_queue"].max()))

st.divider()


# SECTION 7: INTERACTIVE SIMULATOR

st.header("🎮 What-If Simulator")

st.write(
    "Change the arrival rate, service rate "
    "and queue size to explore different situations."
)

col1, col2, col3 = st.columns(3)

with col1:
    arrivals = st.slider(
        "Arrivals per minute",
        0.1, 5.0, 1.5, 0.1
    )

with col2:
    service = st.slider(
        "People served per minute",
        0.2, 8.0, 2.0, 0.1
    )

with col3:
    queue = st.slider(
        "People ahead in queue",
        0, 50, 8
    )

utilisation = arrivals / service

current_wait = queue / service

if arrivals < service:

    theoretical_wait = (
        arrivals /
        (service * (service - arrivals))
    )

    st.success(
        "The queue is stable under the model assumptions."
    )

else:

    theoretical_wait = None

    st.warning(
        "Arrival rate is equal to or greater than "
        "service rate. The queue may grow."
    )

m1, m2, m3 = st.columns(3)

m1.metric(
    "Utilisation",
    f"{utilisation * 100:.1f}%"
)

m2.metric(
    "Estimated wait for people ahead",
    f"{current_wait:.2f} min"
)

m3.metric(
    "Theoretical average queue wait",
    f"{theoretical_wait:.2f} min"
    if theoretical_wait is not None
    else "Not defined"
)


# SECTION 8: STATISTICS

st.divider()

st.header("📐 Statistical Analysis")

s1, s2, s3, s4 = st.columns(4)

s1.metric("Mean", f"{mean_wait:.2f} min")

s2.metric("Median", f"{median_wait:.2f} min")

s3.metric(
    "Standard Deviation",
    f"{std_wait:.2f} min"
    if pd.notna(std_wait)
    else "N/A"
)

s4.metric(
    "Correlation",
    f"{correlation:.2f}"
    if pd.notna(correlation)
    else "N/A"
)

st.write(
    f"Arrival rate: {arrival_rate:.2f} people/minute"
)

st.write(
    f"Service rate: {service_rate:.2f} people/minute"
)


# SECTION 9: INTERACTIVE GRAPHS

st.divider()

st.header("📊 Data Visualisation")

if "time_slot" in df.columns:

    fig1 = px.line(
        df,
        x="time_slot",
        y="avg_wait_min",
        markers=True,
        title="Waiting Time Across Observations"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    fig2 = px.bar(
        df,
        x="time_slot",
        y=["arrivals", "served"],
        barmode="group",
        title="Arrivals vs People Served"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

fig3 = px.scatter(
    df,
    x="max_queue",
    y="avg_wait_min",
    trendline="ols",
    title="Queue Length vs Waiting Time"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)


# SECTION 10: DATA TABLE

st.divider()

st.header("Collected Research Data")

st.dataframe(
    df,
    use_container_width=True
)


# DOWNLOAD BUTTON

csv_data = df.to_csv(index=False)

st.download_button(
    label="Download Research Data",
    data=csv_data,
    file_name="queuesense_analysis.csv",
    mime="text/csv"
)


# FINAL MESSAGE

st.divider()

st.success(
    "QueueSense AI: Turning real-world data "
    "into mathematical insights!"
)

st.caption(
    "Class XI STEM Club | Mathematics Project"
)
