# ✈️ RevOpt: Airline Revenue Forecasting & Scenario Simulator

import streamlit as st
import pandas as pd
import plotly.express as px
from prophet import Prophet
import matplotlib.pyplot as plt

# 🌐 Page Config
st.set_page_config(page_title="✈️ RevOpt: Revenue Forecasting", layout="wide")

# 🖼️ Header Styling
st.markdown("""
<style>
.typing-header {
  font-size: 32px; font-weight: bold; color: #0078D4;
  border-right: 3px solid #0078D4; white-space: nowrap;
  overflow: hidden; animation: typing 3s steps(30, end) forwards, blink 0.75s step-end infinite;
}
@keyframes typing { from { width: 0 } to { width: 200% } }
@keyframes blink { 50% { border-color: transparent } }
</style>
""", unsafe_allow_html=True)

# 🖼️ Logo + Animated Header
col1, col2 = st.columns([1, 5])
with col1:
    st.image("logo.png", width=100)
with col2:
    st.markdown("<div class='typing-header'>RevOpt: Revenue Forecasting & Scenario Simulator</div>", unsafe_allow_html=True)

# 📘 App Overview
st.markdown("""
###  ✈️  Overview

RevOpt is a Python-powered dashboard built for airline finance teams to simulate revenue under dynamic cost conditions.  
It combines time-series forecasting (Prophet) with interactive scenario modeling to support strategic decisions around ticket pricing, load factor, and fuel cost.

**Key Features:**
- 📈 Revenue forecasting using historical data and Prophet  
- 🎛️ Scenario simulator with real-time KPI updates  
- 📊 Visual insights including profit margin trends, route-level revenue, and cost breakdowns  
- 🧠 Executive summary block for strategic planning  
- 💼 Recruiter-facing polish with branded UI, QR badges, and resume integration
""")


# 📘 Intro
st.markdown("""
This dashboard helps **airline finance teams** simulate revenue under dynamic cost conditions.  
Built with Prophet, Streamlit, and scenario sliders for strategic planning.
""")

# 📂 Load Revenue Data
df = pd.read_csv("airline_revenue.csv")
df.rename(columns={"date": "ds", "revenue": "y"}, inplace=True)

# 📈 Forecast with Prophet
model = Prophet()
model.fit(df)
future = model.make_future_dataframe(periods=90)
forecast = model.predict(future)

# 🎛️ Scenario Controls (Sidebar)
st.sidebar.header("🧮 Scenario Simulator")
ticket_price = st.sidebar.slider("Ticket Price (₹)", 3000, 10000, 5000)
load_factor = st.sidebar.slider("Load Factor (%)", 50, 100, 85)
fuel_cost = st.sidebar.slider("Fuel Cost per KM (₹)", 2, 10, 5)
total_seats = st.sidebar.slider("Seats per Flight", 100, 300, 180)
num_flights = st.sidebar.slider("Flights per Month", 100, 1000, 500)

# 💰 Calculations
projected_revenue = ticket_price * (load_factor / 100) * total_seats * num_flights
projected_cost = fuel_cost * num_flights * 1000  # assuming 1000 KM per flight
projected_profit = projected_revenue - projected_cost

# 📌 Executive Summary
st.markdown(f"""
> 📌 **Strategic Insight:**  
With a ticket price of ₹{ticket_price} and a load factor of {load_factor}%,  
you’re projecting ₹{projected_profit:,.0f} in monthly profit across {num_flights} flights.
""")

# 📊 KPI Cards with Icons
col1, col2, col3 = st.columns(3)
col1.metric("💰 Revenue", f"₹{projected_revenue:,.0f}")
col2.metric("🛠️ Cost", f"₹{projected_cost:,.0f}")
col3.metric("📈 Profit", f"₹{projected_profit:,.0f}")

# 📈 Revenue Forecast Chart
st.subheader("📈 Revenue Forecast")
fig_forecast = px.line(forecast, x="ds", y="yhat", title="Projected Revenue Over Time", labels={"ds": "Date", "yhat": "Revenue (₹)"})
st.plotly_chart(fig_forecast, use_container_width=True)

# 📉 Revenue vs Cost Chart
forecast["cost"] = projected_cost  # static cost line
fig_combo = px.line(forecast, x="ds", y=["yhat", "cost"], title="Revenue vs Cost Forecast", labels={"value": "₹", "ds": "Date"})
st.plotly_chart(fig_combo, use_container_width=True)

# 📈 Profit Margin Trend
forecast["profit_margin"] = ((forecast["yhat"] - forecast["cost"]) / forecast["yhat"]) * 100
fig_margin = px.line(forecast, x="ds", y="profit_margin", title="Projected Profit Margin (%)", labels={"ds": "Date", "profit_margin": "Margin (%)"})
st.plotly_chart(fig_margin, use_container_width=True)

# 📊 Route-Level Revenue Breakdown (Simulated)
st.subheader("📊 Revenue by Route")
route_df = pd.DataFrame({
    "Route": ["Mumbai–Delhi", "Mumbai–Bangalore", "Delhi–Chennai", "Hyderabad–Kolkata"],
    "Revenue": [12_00_000, 9_50_000, 10_80_000, 8_70_000]
})
fig_route = px.bar(route_df, x="Route", y="Revenue", text="Revenue", title="Simulated Route-Level Revenue")
st.plotly_chart(fig_route, use_container_width=True)

# 🧮 Cost Breakdown Pie Chart
st.subheader("🧮 Cost Breakdown")
costs = {
    "Fuel": projected_cost * 0.6,
    "Crew": projected_cost * 0.25,
    "Airport Fees": projected_cost * 0.15
}
fig_pie = px.pie(names=list(costs.keys()), values=list(costs.values()), title="Estimated Cost Components")
st.plotly_chart(fig_pie, use_container_width=True)

# 📌 Footer Branding
st.markdown("---")
st.markdown("**✈️ From Runways to Regression Models — Aviation Expertise Meets Data Intelligence.**")

st.markdown("""
### 🔗 Connect with Me  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-vthenge-blue?logo=linkedin)](https://www.linkedin.com/in/vthenge)  
[![Email](https://img.shields.io/badge/Email-vikrantthenge@outlook.com-red?logo=gmail)](mailto:vikrantthenge@outlook.com)  
[![GitHub](https://img.shields.io/badge/GitHub-vikrantthenge-black?logo=github)](https://github.com/vikrantthenge)
""", unsafe_allow_html=True)

st.markdown("[🚀 Live App](https://your-streamlit-url)")
