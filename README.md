❤️ Heart Disease Prediction App
A Machine Learning web application that predicts the likelihood of heart disease based on patient health parameters. Built with Flask and a trained classification model, deployed on Render.
🔗 Live Demo: https://heart-disease-prediction-app-et9s.onrender.com/

🧠 How It Works

The user fills in a form with their health parameters (age, blood pressure, cholesterol, etc.)
The inputs are passed to a pre-trained Machine Learning model (heart_disease_model.pkl)
The model processes the data and returns a prediction — whether the patient is likely to have heart disease or not
The result is displayed instantly on the web interface


✨ Features

🔬 ML-Powered Prediction — Uses a trained classification model for accurate results
📋 Health Parameter Form — Clean input form for all required medical features
⚡ Instant Results — Prediction displayed in real time after form submission
🌐 Web Interface — Accessible from any browser, no installation needed
☁️ Cloud Deployed — Hosted on Render for public access


🖥️ Tech Stack
LayerTechnologyBackendPython, FlaskML ModelScikit-learnModel FormatPickle (.pkl)FrontendHTML, CSSDeploymentRender

📋 Input Features
The model takes the following clinical parameters as input:
FeatureDescriptionAgeAge of the patientSexGender (Male / Female)Chest Pain TypeType of chest pain (0–3)Resting Blood PressureResting BP in mm HgCholesterolSerum cholesterol in mg/dlFasting Blood Sugar> 120 mg/dl (1 = True, 0 = False)Resting ECGResting electrocardiographic results (0–2)Max Heart RateMaximum heart rate achievedExercise Induced Angina(1 = Yes, 0 = No)ST DepressionOldpeak — ST depression induced by exerciseSlopeSlope of peak exercise ST segmentMajor VesselsNumber of major vessels (0–3) colored by fluoroscopyThalThalassemia (0 = Normal, 1 = Fixed defect, 2 = Reversible defect)

📁 Project Structure
Heart_Disease_Prediction/
├── static/                    # CSS and static assets
├── templates/                 # HTML templates (form + result pages)
├── app.py                     # Flask application — routes & prediction logic
├── train_model.py             # Script used to train and save the ML model
├── heart_disease_model.pkl    # Pre-trained serialized ML model
├── requirements.txt           # Python dependencies
├── Procfile                   # For Render deployment
└── .gitignore

🚀 Getting Started
Prerequisites

Python 3.x
pip

Installation
bash# 1. Clone the repository
git clone https://github.com/MayankPandey2611/Heart_Disease_Prediction.git
cd Heart_Disease_Prediction

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the Flask app
python app.py
Visit http://127.0.0.1:5000/ in your browser.

🤖 Model Training
The model was trained using the train_model.py script on the Cleveland Heart Disease dataset. To retrain the model:
bashpython train_model.py
This will generate a fresh heart_disease_model.pkl file.

The dataset used is the well-known UCI Heart Disease dataset containing 303 patient records and 13 clinical features.


☁️ Deployment
This app is deployed on Render using a Procfile.
To deploy your own instance:

Push your code to GitHub
Create a new Web Service on Render and connect your repository
Set the build command:

   pip install -r requirements.txt

Set the start command:

   gunicorn app:app

Add environment variables if needed (e.g., FLASK_ENV=production)


⚠️ Disclaimer

This application is built for educational purposes only. The predictions made by this model should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider for medical decisions.


🤝 Contributing
Contributions and improvements are welcome! Feel free to fork the repo and submit a pull request.

👤 Author
Mayank Pandey
GitHub: @MayankPandey2611
Portfolio: mayankpandeyportfolio.vercel.app

📄 License
This project is open source and available under the MIT License.
