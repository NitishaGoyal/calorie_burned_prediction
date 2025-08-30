Calorie Burned Predictor

A Flask web application that predicts calories burned during exercise based on user inputs such as gender, age, height, weight, workout duration, heart rate, and body temperature.

The project explores multiple regression models (Linear Regression, Multiple Linear Regression, Polynomial Regression, Support Vector Regression, Decision Tree Regression, and Random Forest Regression). The best-performing model (based on R² score) was saved as a pickle file and integrated into this Flask app.

 Features:

Trains and evaluates multiple regression models

Compares performance using R² score

Pickles and loads the best-performing model

Flask web app with a clean UI for predictions

Gradient-based CSS styling with animations

API testing using Postman

Deployed publicly on Render

📂 Project Structure
calorie_burned_predictor/
│── app.py                # Flask app entry point
│── models/
│   └── best_model.pkl    # Saved ML model
│── data/
│   ├── calories.csv
│   ├── exercise.csv
│   └── merged_calorie_data.csv
│── templates/
│   └── index.html        # Frontend (form + results)
│── static/
│   └── style.css         # Styling (animations, gradient)
│── notebooks/
│   └── exploration.ipynb # Model training & evaluation
│── requirements.txt      # Dependencies
│── Procfile              # Deployment config (not required for Render, but kept)
│── README.md             # Project documentation

Installation & Setup:
1. Clone the repository
git clone https://github.com/NitishaGoyal/calorie_burned_predictor.git
cd calorie_burned_predictor

2. Create virtual environment & install dependencies
python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
pip install -r requirements.txt

3. Run the Flask app locally
python app.py

4. Access the app locally

Go to: http://127.0.0.1:5000/

 Deployment on Render:

This app is deployed on Render.
Access it here:
https://calorie-burned-predictor.onrender.com/predict

 API Testing with Postman:

Postman is a tool used to test APIs without needing a frontend.

Example Test for /predict

Method: POST

URL: http://127.0.0.1:5000/predict (or the Render link)

Body :

gender=1
age=25
height=175
weight=70
duration=30
heart_rate=120
body_temp=37


Example Response:

{
  "Calories Burned": "245.32 kcal"
}

 UI Styling (CSS Highlights):

Gradient background: linear-gradient(to right, #6dd5fa, #ffffff)

Animated buttons with hover scaling

Smooth fade-in effect for prediction results

 Machine Learning Approach:

Data preprocessing & merging from multiple CSVs

Model training using:

Linear Regression

Multiple Linear Regression

Polynomial Regression

Support Vector Regression

Decision Tree Regression

Random Forest Regression

Evaluation with R² score

Saved best-performing model with pickle

 Requirements:

See requirements.txt for full details. Key dependencies:

Flask

Numpy

Scikit-learn

 Future Improvements:

Add user authentication

Deploy with Docker

Extend dataset with more exercise types

Make frontend fully mobile responsive
