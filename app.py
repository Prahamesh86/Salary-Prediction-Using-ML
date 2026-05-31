import streamlit as st
import pandas as pd
import pickle

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Salary Predictor App", layout="wide")

# ---------------- SESSION ----------------
if "login" not in st.session_state:
    st.session_state.login = False

# ---------------- LOAD ----------------
model = pickle.load(open("FinalModel.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

df = pd.read_csv("job_salary_prediction_dataset.csv")

job_titles = sorted(df["job_title"].unique())
education_levels = sorted(df["education_level"].unique())
industries = sorted(df["industry"].unique())
company_sizes = sorted(df["company_size"].unique())
locations = sorted(df["location"].unique())
remote_options = sorted(df["remote_work"].unique())

# ---------------- STYLE ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(rgba(0,0,0,0.75), rgba(0,0,0,0.75)),
    url("https://images.unsplash.com/photo-1492724441997-5dc865305da7");
    background-size: cover;
}
h1,h2,h3,h4,p,label {color:white !important;}
.stButton>button {
    background: linear-gradient(45deg,#00ffe5,#00bbf9);
    color:black;
    border-radius:10px;
    height:50px;
}
</style>
""", unsafe_allow_html=True)

# ================= LOGIN =================
if not st.session_state.login:

    st.markdown("<h1 style='text-align:center;'>🔐 Login</h1>", unsafe_allow_html=True)

    username = st.text_input("👤 Enter Username")

    if st.button("Login"):
        if username:
            st.session_state.login = True
            st.session_state.user = username.title()
            st.rerun()

# ================= MAIN APP =================
else:

    st.sidebar.title(f"👋 {st.session_state.user}")
    menu = st.sidebar.radio("", ["🏠 Home", "📊 Prediction", "ℹ️ About", "🚪 Logout"])

    # ---------------- LOGOUT ----------------
    if menu == "🚪 Logout":
        st.session_state.login = False
        st.rerun()

    # ---------------- HOME ----------------
    elif menu == "🏠 Home":

        st.markdown(f"<h1 style='text-align:center;'>Welcome {st.session_state.user} 👋</h1>", unsafe_allow_html=True)

        st.markdown("<h2 style='text-align:center; color:#00ffd5;'>💼 Smart Salary Prediction System</h2>", unsafe_allow_html=True)
        st.markdown("<h3 style='text-align:center;'>🚀 Predict Salary using Machine Learning</h3>", unsafe_allow_html=True)

        st.markdown("<h2 style='text-align:center; color:#00ffd5;'>👨‍💻 Prathamesh Sonawane</h2>", unsafe_allow_html=True)

        st.write("### 🔥 Features")
        st.write("✔ ML Salary Prediction")
        st.write("✔ Real-time output")
        st.write("✔ Multi-country dataset")

    # ---------------- PREDICTION ----------------
    elif menu == "📊 Prediction":

        st.title("💰 Salary Prediction")

        col1, col2 = st.columns(2)

        with col1:
            job_title = st.selectbox("Job Title", job_titles)
            education = st.selectbox("Education", education_levels)
            industry = st.selectbox("Industry", industries)

        with col2:
            company_size = st.selectbox("Company Size", company_sizes)
            location = st.selectbox("Location", locations)
            remote = st.selectbox("Remote Work", remote_options)

        exp = st.slider("Experience (Years)", 0, 30, 2)
        skills = st.slider("Skills Count", 0, 50, 5)

        if st.button("🚀 Predict Salary"):

            input_df = pd.DataFrame([[0]*len(columns)], columns=columns)

            input_df["experience_years"] = exp
            input_df["skills_count"] = skills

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

            result = int(model.predict(input_df)[0])

            # 🔥 CURRENCY MAP
            currency_map = {
                "India": "₹",
                "USA": "$",
                "UK": "£",
                "Canada": "$",
                "Australia": "$",
                "Germany": "€",
                "Netherlands": "€",
                "Sweden": "kr",
                "Singapore": "$",
                "Remote": "$"
            }

            currency = currency_map.get(location, "$")

            st.success(f"💰 Monthly Salary: {currency} {result:,}")
            st.success(f"📈 Yearly Salary: {currency} {result*12:,}")

    # ---------------- ABOUT ----------------
    elif menu == "ℹ️ About":

        st.title("📊 About Project")

        st.write("✔ Salary prediction using Machine Learning")
        st.write("✔ Built using Python, Pandas, Scikit-learn & Streamlit")

        st.write("### 🧠 Models Used")
        st.write("- Linear Regression (Best)")
        st.write("- Decision Tree")
        st.write("- Random Forest")
        st.write("- Gradient Boosting")

        st.markdown("<h2 style='color:#00ffd5;'>👨‍💻 Prathamesh Sonawane</h2>", unsafe_allow_html=True)