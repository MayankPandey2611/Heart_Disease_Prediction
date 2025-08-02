import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
heart_data = pd.read_csv(r"C:\Users\91626\Desktop\Heart_Disease_App\Heart_Disease_Prediction.csv")



# Rename columns for consistency
heart_data.rename(columns={
    'Age': 'age',
    'Sex': 'sex',
    'Chest pain type': 'cp',
    'BP': 'trestbps',
    'Cholesterol': 'chol',
    'FBS over 120': 'fbs',
    'EKG results': 'restecg',
    'Max HR': 'thalach',
    'Exercise angina': 'exang',
    'ST depression': 'oldpeak',
    'Slope of ST': 'slope',
    'Number of vessels fluro': 'ca',
    'Thallium': 'thal',
    'Heart Disease': 'target'
}, inplace=True)

# Split features and target
X = heart_data.drop(columns='target', axis=1)
Y = heart_data['target']

# Train-test split
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, stratify=Y, random_state=2)

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, Y_train)

# Accuracy
print("Training Accuracy:", accuracy_score(model.predict(X_train), Y_train))
print("Test Accuracy:", accuracy_score(model.predict(X_test), Y_test))

# Save the model
joblib.dump(model, 'heart_disease_model.pkl')
print("✅ Model saved as heart_disease_model.pkl")
