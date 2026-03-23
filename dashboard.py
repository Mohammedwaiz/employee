import streamlit as st
import pandas as pd
import plotly.express as px

# Set page config
st.set_page_config(page_title="Employee Loan Approval Dashboard", layout="wide", page_icon="🏦")

# Data from user request
data = {
    'Employee ID': [1, 2, 3, 4, 5, 6],
    'Income': ['High', 'High', 'High', 'Low', 'Low', 'Low'],
    'Credit Score': ['Good', 'Good', 'Poor', 'Good', 'Poor', 'Poor'],
    'Employment': ['Employed', 'Unemployed', 'Employed', 'Employed', 'Employed and Unemployed', 'Employed and Unemployed']
}

df = pd.DataFrame(data)

# Determine Loan Approval Logic
# Simple logic: 'Approved' if 'Employed' and 'Good' credit score, 'Needs Review' if 'Good' but 'Unemployed'. Otherwise 'Not Approved'
def determine_approval(row):
    # Rule 1: Good Credit and Employed -> Approved
    if row['Credit Score'] == 'Good' and row['Employment'] == 'Employed':
        return 'Approved'
    # Rule 2: Good Credit but Unemployed -> Needs Review
    elif row['Credit Score'] == 'Good' and row['Employment'] == 'Unemployed':
        return 'Needs Review'
    # Rule 3: Poor Credit -> Not Approved
    else:
        return 'Not Approved'

df['Loan Approved'] = df.apply(determine_approval, axis=1)

# Ensure Employee ID is a string for better visualization (categorical)
df['Employee ID'] = df['Employee ID'].astype(str)

# --- Dashboard Layout ---
st.title("🏦 Employee Loan Approval Dashboard")
st.markdown("Evaluate loan approvals systematically based on income, credit score, and employment status.")

st.markdown("---")

# Metrics
st.subheader("Overview Metrics")
col1, col2, col3, col4 = st.columns(4)

total_employees = len(df)
approved = len(df[df['Loan Approved'] == 'Approved'])
not_approved = len(df[df['Loan Approved'] == 'Not Approved'])
needs_review = len(df[df['Loan Approved'] == 'Needs Review'])

with col1:
    st.metric("Total Employees", total_employees)
with col2:
    st.metric("✅ Approved Loans", approved)
with col3:
    st.metric("❌ Not Approved Loans", not_approved)
with col4:
    st.metric("⚠️ Needs Review", needs_review)

st.markdown("---")

# Data Table
st.subheader("📋 Employee Data & Approval Status")
# Style the dataframe based on approval
def highlight_status(val):
    color = '#4CAF50' if val == 'Approved' else '#F44336' if val == 'Not Approved' else '#FFC107'
    return f'background-color: {color}; color: black'

st.dataframe(df.style.applymap(highlight_status, subset=['Loan Approved']), use_container_width=True)

# Visualizations
st.markdown("---")
st.subheader("📊 Visualizations")
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    # Pie chart for Distribution
    color_map = {'Approved': '#4CAF50', 'Not Approved': '#F44336', 'Needs Review': '#FFC107'}
    fig_status = px.pie(df, names='Loan Approved', title='Loan Approval Status Distribution', hole=0.4, color='Loan Approved', color_discrete_map=color_map)
    st.plotly_chart(fig_status, use_container_width=True)

with col_chart2:
    # Bar chart for Credit Score
    fig_credit = px.histogram(df, x='Credit Score', color='Loan Approved', title='Loan Approval by Credit Score', barmode='group', color_discrete_map=color_map)
    st.plotly_chart(fig_credit, use_container_width=True)

col_chart3, col_chart4 = st.columns(2)

with col_chart3:
    # Bar chart for Income
    fig_income = px.histogram(df, x='Income', color='Loan Approved', title='Loan Approval by Income Level', barmode='group', color_discrete_map=color_map)
    st.plotly_chart(fig_income, use_container_width=True)

with col_chart4:
    # Bar chart for Employment
    fig_emp = px.histogram(df, x='Employment', color='Loan Approved', title='Loan Approval by Employment Status', barmode='group', color_discrete_map=color_map)
    st.plotly_chart(fig_emp, use_container_width=True)
