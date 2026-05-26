from flask import Flask, render_template, request
import pickle
import pandas as pd

# Load model files
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

app = Flask(__name__)


# =====================================================
# HOME PAGE
# =====================================================

@app.route("/")
def home():
    return render_template("index.html")


# =====================================================
# PREDICTION ROUTE
# =====================================================

@app.route("/predict", methods=["POST"])
def predict():

    # =========================
    # GET FORM DATA
    # =========================

    tenure = int(request.form["tenure"])

    monthly_charges = float(
        request.form["MonthlyCharges"]
    )

    total_charges = float(
        request.form["TotalCharges"]
    )

    senior_citizen = int(
        request.form["SeniorCitizen"]
    )

    gender = request.form["gender"]

    partner = request.form["Partner"]

    dependents = request.form["Dependents"]

    phone_service = request.form["PhoneService"]

    internet_service = request.form["InternetService"]

    online_security = request.form["OnlineSecurity"]

    tech_support = request.form["TechSupport"]

    contract = request.form["Contract"]


    # =========================
    # CREATE USER DICTIONARY
    # =========================

    user_dict = {

        'SeniorCitizen': senior_citizen,

        'tenure': tenure,

        'MonthlyCharges': monthly_charges,

        'TotalCharges': total_charges
    }


    # =========================
    # ONE-HOT ENCODING
    # =========================

    user_dict['gender_Male'] = (
        1 if gender == "Male" else 0
    )

    user_dict['Partner_Yes'] = (
        1 if partner == "Yes" else 0
    )

    user_dict['Dependents_Yes'] = (
        1 if dependents == "Yes" else 0
    )

    user_dict['PhoneService_Yes'] = (
        1 if phone_service == "Yes" else 0
    )

    user_dict['InternetService_Fiber optic'] = (
        1 if internet_service == "Fiber optic" else 0
    )

    user_dict['InternetService_No'] = (
        1 if internet_service == "No" else 0
    )

    user_dict['OnlineSecurity_Yes'] = (
        1 if online_security == "Yes" else 0
    )

    user_dict['TechSupport_Yes'] = (
        1 if tech_support == "Yes" else 0
    )

    user_dict['Contract_One year'] = (
        1 if contract == "One year" else 0
    )

    user_dict['Contract_Two year'] = (
        1 if contract == "Two year" else 0
    )


    # =========================
    # CREATE DATAFRAME
    # =========================

    user_data = pd.DataFrame([user_dict])


    # Add missing columns
    for column in columns:

        if column not in user_data.columns:

            user_data[column] = 0


    # Arrange columns
    user_data = user_data[columns]


    # Scale data
    user_data = scaler.transform(user_data)


    # Prediction
    prediction = model.predict(user_data)[0]


    # Result
    if prediction == 1:
        result = "Customer is LIKELY TO CHURN"
    else:
        result = "Customer is LIKELY TO STAY"


    return render_template(
        "index.html",
        prediction_text=result
    )


# =====================================================
# RUN APP
# =====================================================

if __name__ == "__main__":
    app.run(debug=True)