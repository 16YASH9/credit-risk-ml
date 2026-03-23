# Credit Risk Prediction System (2026)

# Overview

This project is an end-to-end Machine Learning system built to predict the credit risk of a loan applicant. The goal is to help financial institutions make better decisions by identifying whether a customer is likely to default or not, along with a risk score.

Instead of just building a basic model, this project focuses on a **real-world workflow** — from data preprocessing to model training, evaluation, and deployment using a simple web interface.

---

# Problem Statement

When a customer applies for a loan, banks need to assess the risk involved.

This project solves two problems:

* **Classification** → Will the customer default? (Yes / No)

---

# Approach

The system uses a combination of:

* Data preprocessing
* Feature engineering
* Handling class imbalance
* Training machine learning models
* Evaluating performance using proper metrics

Two models are used:

* A **classification model** to predict default risk

---

# Features Used

Some important features used in this project:

* Age
* Credit Amount
* Loan Duration
* Loan-to-Income Ratio
* Credit per Duration

Additional engineered features were created to improve model performance.

---

# Tech Stack

* Python
* Pandas, NumPy
* Scikit-learn
* Imbalanced-learn (SMOTE)
* Joblib
* Streamlit (for UI)

---

# Key Highlights

* Handled **class imbalance using SMOTE**
* Applied **feature engineering** to improve predictions
* Built both **classification and regression models**
* Created a simple and interactive **Streamlit web app**
* Structured the project in a clean and modular way

---

# Application (UI)

The Streamlit app allows users to:

* Enter financial details
* Get instant prediction
* View:

  * Default Risk (High / Low)
  * Probability of default
  * Risk Score

---

# How to Run

# 1. Install dependencies

```bash
python -m pip install -r requirements.txt
```

# 2. Train the models

```bash
python main.py
```

# 3. Run the app

```bash
streamlit run app/app.py
```

---

# Project Structure

```
credit-risk-ml/
│
├── data/
├── src/
├── models/
├── app/
├── main.py
├── requirements.txt
└── README.md
```

---

# What I Learned

While working on this project, I gained practical understanding of:

* Handling real-world tabular data
* Dealing with imbalanced datasets
* Building multiple ML models for the same problem
* Structuring an end-to-end ML pipeline
* Deploying models using a simple web interface

---

# Future Improvements

* Add SHAP for model explainability
* Hyperparameter tuning
* Build API using FastAPI
* Deploy the project online

---

# Conclusion

This project is a complete demonstration of how machine learning can be applied in the finance domain. It not only focuses on model accuracy but also on usability and real-world relevance.

---
