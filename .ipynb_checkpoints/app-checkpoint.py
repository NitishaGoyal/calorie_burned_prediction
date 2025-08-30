from flask import Flask, request, render_template
import numpy as np
import pickle

app = Flask(__name__)

# Load the saved model and transformer
with open('best_model.pkl', 'rb') as file:
    poly_reg, model = pickle.load(file)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        gender = int(request.form['gender'])  # 1 for male, 0 for female
        age = float(request.form['age'])
        height = float(request.form['height'])
        weight = float(request.form['weight'])
        duration = float(request.form['duration'])
        heart_rate = float(request.form['heart_rate'])
        body_temp = float(request.form['body_temp'])

        # Create feature array
        input_data = np.array([[gender, age, height, weight, duration, heart_rate, body_temp]])
        input_data_poly = poly_reg.transform(input_data)

        prediction = model.predict(input_data_poly)

        calories = float(prediction[0])
        return render_template('index.html', prediction_text=f'Calories Burned: {calories:.2f} kcal')

if __name__ == '__main__':
    app.run(debug=True)
