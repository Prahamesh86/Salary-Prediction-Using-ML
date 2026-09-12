# 💼 Salary Prediction System using Machine Learning

## 📌 Project Overview

The **Salary Prediction System** is a Machine Learning web application that predicts employee salaries based on professional and demographic factors such as job title, experience, education, skills, industry, company size, location, and remote work preferences.

The project is built using **Python, Scikit-Learn, Pandas, and Streamlit** and provides an interactive user interface for real-time salary prediction.

---

# 🎯 Problem Statement

Determining the expected salary for a specific job role can be challenging for both job seekers and employers.

This project aims to solve this problem by using Machine Learning algorithms to predict salaries based on various employee-related attributes.

---

# 📊 Dataset Overview

The dataset contains employee and job-related information with the following features:

| Feature          | Description               |
| ---------------- | ------------------------- |
| job_title        | Employee Job Role         |
| experience_years | Years of Experience       |
| education_level  | Educational Qualification |
| skills_count     | Number of Skills          |
| industry         | Industry Type             |
| company_size     | Company Size              |
| location         | Employee Location         |
| remote_work      | Work Mode (Yes/No/Hybrid) |
| salary           | Target Variable           |

---

# 🧹 Data Preprocessing

The following preprocessing techniques were applied:

* Missing Value Handling
* Duplicate Record Removal
* Outlier Detection and Treatment
* One-Hot Encoding
* Feature Engineering
* Data Validation

---

# 🤖 Machine Learning Models Used

The following models were trained and evaluated:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. Gradient Boosting Regressor

### Best Performing Model

✅ Linear Regression

---

# 📈 Model Evaluation

The models were evaluated using:

* R² Score
* Model Comparison
* Performance Analysis

The best-performing model was selected and saved for deployment.

---

# 💻 Technologies Used

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Scikit-Learn
* Pickle
* Streamlit

### Development Tools

* Jupyter Notebook
* VS Code

---

# 🚀 Features

* User Login System
* Dynamic Salary Prediction
* Monthly Salary Prediction
* Yearly Salary Prediction
* Country-wise Currency Support
* Interactive Streamlit Dashboard
* Admin Dashboard
* Real-Time Prediction
* Responsive User Interface

---

# 🌍 Supported Locations

* India
* USA
* UK
* Canada
* Australia
* Germany
* Netherlands
* Sweden
* Singapore
* Remote

---

# 📂 Project Structure

```text
Salary-Prediction-System/
│
├── app.py
├── FinalModel.pkl
├── columns.pkl
├── job_salary_prediction_dataset.csv
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation Guide

## Step 1: Clone Repository

```bash
git clone https://github.com/your-username/Salary-Prediction-System.git
```

## Step 2: Open Project Folder

```bash
cd Salary-Prediction-System
```

## Step 3: Create Virtual Environment (Optional)

### Windows

```bash
python -m venv venv
```

Activate Environment:

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

OR

```bash
pip install streamlit pandas numpy scikit-learn
```

---

# ▶️ Run the Application

Execute the following command:

```bash
streamlit run app.py
```

If Streamlit is not recognized:

```bash
python -m streamlit run app.py
```

---


---

# 📋 How to Use the Application

### Step 1

Launch the application using:

```bash
streamlit run app.py
```

### Step 2

Login using your username.

### Step 3

Navigate to the **Prediction** page.

### Step 4

Enter:

* Job Title
* Education Level
* Industry
* Company Size
* Location
* Remote Work Preference
* Experience Years
* Skills Count

### Step 5

Click:

```text
🚀 Predict Salary
```

### Step 6

View:

* Monthly Salary Prediction
* Yearly Salary Prediction
* Currency Based on Selected Country

---

# 📊 Admin Dashboard

The Admin Dashboard provides:

* Total Dataset Records
* Number of Countries
* Number of Job Roles
* Dataset Preview
* Country Distribution Analysis
* Education Distribution Analysis
* Company Size Analysis

---

# 🚀 Future Enhancements

* Resume Analyzer
* Job Recommendation System
* Live Currency Conversion
* Salary Trend Visualization
* Cloud Deployment (AWS/Azure)
* Deep Learning Integration

---

# 👨‍💻 Developed By

## Prathamesh Sonawane

### Skills

* Python
* SQL
* Power BI
* Machine Learning
* Data Analytics
* Streamlit

---

## ⭐ If you found this project useful, please give it a star on GitHub.
