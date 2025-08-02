from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import joblib

app = Flask(__name__)
model = joblib.load('heart_disease_model.pkl')

feature_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs',
                 'restecg', 'thalach', 'exang', 'oldpeak',
                 'slope', 'ca', 'thal']

@app.route('/')
def home():
    return render_template('index.html', feature_names=feature_names)

@app.route('/predict', methods=['POST'])
def predict():
    input_data = [float(x) for x in request.form.values()]
    
    if len(input_data) != len(feature_names):  # Debugging check
        return "Error: Form inputs do not match feature count!", 400

    input_df = pd.DataFrame([input_data], columns=feature_names)
    prediction = model.predict(input_df)

    if prediction[0] == 'Absence':
        result = "The person does NOT have heart disease"
        result_class = "result-green"
    else:
        result = "The person HAS heart disease"
        result_class = "result-red"

    return render_template('index.html',
                           prediction_text=result,
                           result_class=result_class,
                           feature_names=feature_names)

if __name__ == '__main__':
    app.run(debug=True)
