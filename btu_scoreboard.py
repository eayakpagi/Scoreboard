import streamlit as st
import pandas as pd

# ------------------------
# PAGE CONFIGURATION
# ------------------------
st.set_page_config(page_title="BTU Performance Scoreboard", layout="wide")

st.title("🎓 Bolgatanga Technical University - Institutional Scoreboard")
st.markdown("Track and review KPIs for Governing Council, Vice Chancellor, Director of Finance, and Statutory Committees.")

# ------------------------
# KPI DATA (UPDATED)
# ------------------------
data = {
    "Stakeholder": [
        # Governing Council
        "Governing Council", "Governing Council", "Governing Council", "Governing Council", "Governing Council",
        # Vice Chancellor
        "Vice Chancellor", "Vice Chancellor", "Vice Chancellor", "Vice Chancellor", "Vice Chancellor",
        # Director of Finance
        "Director of Finance", "Director of Finance", "Director of Finance", "Director of Finance", "Director of Finance",
        # Academic Board
        "Academic Board", "Academic Board",
        # Finance Committee
        "Finance Committee", "Finance Committee",
        # Audit Committee
        "Audit Committee",
        # Entity Tender Committee
        "Entity Tender Committee", "Entity Tender Committee",
        # Development Committee
        "Development Committee", "Development Committee"
    ],
    "KPI Category": [
        # Governing Council
        "Governance Effectiveness", "Strategic Oversight", "Member Competence", "Stakeholder Engagement", "Ethics & Compliance",
        # VC
        "Academic Performance", "Research & Innovation", "Student Affairs", "Infrastructure", "Strategic Plan Progress",
        # Finance
        "Liquidity & Solvency", "Operational Efficiency", "Revenue Sources", "Cost Management", "Capital Investment",
        # Academic Board
        "Curriculum Quality", "Academic Accreditation",
        # Finance Committee
        "Budget Review", "Financial Sustainability",
        # Audit Committee
        "Audit Oversight",
        # Entity Tender Committee
        "Procurement Compliance", "Tender Evaluation Efficiency",
        # Development Committee
        "Infrastructure Planning", "Capital Project Monitoring"
    ],
    "Example KPIs": [
        # Governing Council
        "Meeting Attendance, Timeliness of Decisions",
        "Strategic Plan Monitoring, Risk Oversight",
        "Training Participation, Performance Reviews",
        "Communication Transparency, Stakeholder Meetings",
        "Conflict of Interest Declarations, Ethics Training",
        # VC
        "Student-Staff Ratio, Graduation Rate",
        "Research Output, Grants Attracted",
        "Enrollment Growth, Employability Rate",
        "Capital Project Completion, ICT Improvements",
        "% of Strategic Objectives Achieved",
        # Finance
        "Current Ratio, Quick Ratio",
        "Operating Surplus, Cost per Student",
        "Revenue Diversification, Govt Funding %",
        "Staff Cost Ratio, Operating Margin",
        "CapEx Ratio, Asset Turnover",
        # Academic Board
        "New Programmes Reviewed, Curriculum Updates",
        "% of Programmes with Valid Accreditation",
        # Finance Committee
        "Budget Approval Timeliness, Review Depth",
        "Financial Health Monitoring, Debt Review",
        # Audit Committee
        "Audit Recommendations Follow-up, Risk Controls",
        # Entity Tender Committee
        "Adherence to Public Procurement Act, Timely Tendering",
        "Average Time to Award Contract, Bid Evaluation Quality",
        # Development Committee
        "Master Plan Implementation, Project Prioritization",
        "Project Milestone Tracking, Budget Adherence"
    ]
}

df = pd.DataFrame(data)

# ------------------------
# SIDEBAR FILTER
# ------------------------
st.sidebar.header("🔍 Filter Options")
stakeholders = st.sidebar.multiselect("Select Stakeholder(s):", options=df["Stakeholder"].unique(), default=df["Stakeholder"].unique())
filtered_df = df[df["Stakeholder"].isin(stakeholders)]

# ------------------------
# SCOREBOARD DISPLAY
# ------------------------
st.subheader("📊 Institutional KPI Dashboard")
st.dataframe(filtered_df, use_container_width=True)

# ------------------------
# KPI Rating (Optional Interactive Section)
# ------------------------
st.markdown("---")
st.subheader("⭐ Optional: Rate a KPI")

with st.form("rate_kpi_form"):
    stakeholder_choice = st.selectbox("Select Stakeholder", df["Stakeholder"].unique())
    kpi_choices = df[df["Stakeholder"] == stakeholder_choice]["KPI Category"].tolist()
    kpi_choice = st.selectbox("Select KPI Category", kpi_choices)
    rating = st.slider("Rate performance on this KPI (1 = Poor, 5 = Excellent)", 1, 5, 3)
    comments = st.text_area("Add any comments (optional):")
    submitted = st.form_submit_button("Submit Rating")

    if submitted:
        st.success(f"✅ Rating submitted for '{kpi_choice}' under {stakeholder_choice}.")
        st.info(f"Rating: {rating} | Comments: {comments if comments else 'No comments provided.'}")

# ------------------------
# Footer
# ------------------------
st.markdown("---")
st.markdown("© 2025 Bolgatanga Technical University | Performance Dashboard by Registrar's Office")

