import streamlit as st
from datetime import datetime
import pandas as pd

# ---------------------------
# In-memory storage (temporary)
# ---------------------------
if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=["Type", "Name", "Amount", "Date"])

# ---------------------------
# Helper functions
# ---------------------------
def log_transaction(type_, name, amount):
    st.session_state.data = pd.concat([
        st.session_state.data,
        pd.DataFrame([[type_, name, amount, datetime.now().isoformat()]],
                     columns=st.session_state.data.columns)
    ], ignore_index=True)

# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(page_title="AtlasOG", layout="wide")
st.title("🌍 AtlasOG Dashboard - Minimal Wealth Engine")

tab = st.sidebar.radio("Navigate", ["Investments", "Cashflow & Goals", "Compounding Tracker"])

data = st.session_state.data

# ---------------------------
# Investments Tab
# ---------------------------
if tab == "Investments":
    st.header("📊 Investments Tracker")
    name = st.text_input("Investment Name")
    amount = st.number_input("Amount Invested ($)", min_value=0.0)
    if st.button("Add Investment"):
        log_transaction("Investment", name, amount)
        st.success(f"Investment {name} logged!")

    st.subheader("Your Investments")
    investments = data[data["Type"]=="Investment"]
    for _, row in investments.iterrows():
        st.write(f"{row['Name']}: ${row['Amount']} | Logged: {row['Date']}")

# ---------------------------
# Cashflow & Goals Tab
# ---------------------------
elif tab == "Cashflow & Goals":
    st.header("💰 Cashflow Tracker")
    name = st.text_input("Income/Expense Source")
    amount = st.number_input("Amount ($, positive=income, negative=expense)")
    if st.button("Add Cashflow"):
        log_transaction("Cashflow", name, amount)
        st.success("Cashflow logged!")

    st.subheader("Weekly Target Tracker")
    total_income = data[data["Type"]=="Cashflow"]["Amount"].sum()
    weekly_goal = 1000
    progress = min(total_income / weekly_goal, 1.0)
    st.progress(progress)
    st.write(f"Current Weekly Income: ${total_income:.2f} / $1000 goal")

# ---------------------------
# Compounding Tracker
# ---------------------------
elif tab == "Compounding Tracker":
    st.header("📈 Automated Wealth Compounding")
    investments = data[data["Type"]=="Investment"]
    total = investments["Amount"].sum()
    projected_weekly = total * 0.05  # 5% weekly growth simulation
    st.write(f"Total Investment Capital: ${total:.2f}")
    st.write(f"Projected Micro-Scale Weekly Growth: ${projected_weekly:.2f}")
    st.write(f"Projected Weeks to $1000/week: {1000/projected_weekly:.1f} weeks" if projected_weekly>0 else "Add investments to start compounding!")

st.success("✅ AtlasOG is running autonomously with minimal tasks!")
