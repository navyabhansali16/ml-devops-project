from flask import Flask, request, jsonify

import pandas as pd
import pickle

app = Flask(__name__)

# Load saved files
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

with open("columns.pkl", "rb") as f:
    columns = pickle.load(f)


@app.route("/")
def home():
    return "Customer Churn Prediction API Running"


@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    user_dict = {

        'SeniorCitizen': data['SeniorCitizen'],
        'tenure': data['tenure'],
        'MonthlyCharges': data['MonthlyCharges'],
        'TotalCharges': data['TotalCharges']
    }

    # One-hot encoding manually

    user_dict['gender_Male'] = (
        1 if data['gender'] == "Male" else 0
    )

    user_dict['Partner_Yes'] = (
        1 if data['Partner'] == "Yes" else 0
    )

    user_dict['Dependents_Yes'] = (
        1 if data['Dependents'] == "Yes" else 0
    )

    user_dict['PhoneService_Yes'] = (
        1 if data['PhoneService'] == "Yes" else 0
    )

    user_dict['InternetService_Fiber optic'] = (
        1 if data['InternetService'] == "Fiber optic" else 0
    )

    user_dict['InternetService_No'] = (
        1 if data['InternetService'] == "No" else 0
    )

    user_dict['OnlineSecurity_Yes'] = (
        1 if data['OnlineSecurity'] == "Yes" else 0
    )

    user_dict['TechSupport_Yes'] = (
        1 if data['TechSupport'] == "Yes" else 0
    )

    user_dict['Contract_One year'] = (
        1 if data['Contract'] == "One year" else 0
    )

    user_dict['Contract_Two year'] = (
        1 if data['Contract'] == "Two year" else 0
    )

    # Create DataFrame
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

    if prediction == 1:
        result = "LIKELY TO CHURN"
    else:
        result = "LIKELY TO STAY"

    return jsonify({
        "prediction": result
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )