import streamlit as st
import pandas as pd
import pickle

# Load model and columns
model = pickle.load(open("FinalModel.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

st.set_page_config(page_title="Salary Prediction", page_icon="💼")

st.title("💼 Salary Prediction App")

# -------------------------------
# Dropdown options (from dataset)
# -------------------------------

job_titles = [
    "Backend Developer", "Cybersecurity Analyst", "Product Manager",
    "AI Engineer", "Data Scientist", "DevOps Engineer",
    "Software Engineer", "Data Analyst", "Cloud Engineer",
    "Machine Learning Engineer", "Business Analyst", "Frontend Developer"
]

education_levels = ["Master", "High School", "Bachelor", "PhD", "Diploma"]

industries = [
    "Finance", "Consulting", "Media", "Manufacturing",
    "Technology", "Government", "Healthcare",
    "Education", "Telecom", "Retail"
]

company_sizes = ["Large", "Small", "Medium", "Enterprise", "Startup"]

locations = [
    "Australia", "Canada", "Sweden", "Remote", "Singapore",
    "USA", "UK", "India", "Netherlands", "Germany"
]

remote_options = ["No", "Hybrid", "Yes"]

# -------------------------------
# User Inputs
# -------------------------------

job_title = st.selectbox("Job Title", job_titles)
education = st.selectbox("Education Level", education_levels)
industry = st.selectbox("Industry", industries)
company_size = st.selectbox("Company Size", company_sizes)
location = st.selectbox("Location", locations)
remote = st.selectbox("Remote Work", remote_options)

experience = st.number_input("Experience (Years)", min_value=0, max_value=30, value=1)
skills = st.number_input("Skills Count", min_value=0, max_value=50, value=5)

# -------------------------------
# Predict Button
# -------------------------------

if st.button("Predict Salary"):

    # Create input dataframe
    input_df = pd.DataFrame([[0]*len(columns)], columns=columns)

    # Fill numeric
    input_df["experience_years"] = experience
    input_df["skills_count"] = skills

    # One-hot encoding manually
    for col in [
        f"job_title_{job_title}",
        f"education_level_{education}",
        f"industry_{industry}",
        f"company_size_{company_size}",
        f"location_{location}",
        f"remote_work_{remote}"
    ]:
        if col in input_df.columns:
            input_df[col] = 1

    # Prediction
    result = model.predict(input_df)[0]

    # -------------------------------
    # Currency Mapping
    # -------------------------------
    currency_map = {
        "India": "₹", "USA": "$", "UK": "£",
        "Canada": "$", "Australia": "$",
        "Germany": "€", "Netherlands": "€",
        "Sweden": "kr", "Singapore": "$", "Remote": "$"
    }

    currency = currency_map.get(location, "$")

    # Convert values
    monthly = int(result)
    yearly = monthly * 12

    # -------------------------------
    # Output
    # -------------------------------
    st.success(f"Monthly Salary: {currency} {monthly:,}")
    st.success(f"Yearly Salary: {currency} {yearly:,}")