# app.py
from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load model
model = pickle.load(open('model/water_model.pkl', 'rb'))

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        rainfall = float(request.form['rainfall'])
        population = float(request.form['population'])
        temp = float(request.form['temp'])
        water_usage = float(request.form['water_usage'])

        features = pd.DataFrame([{
            'rainfall': rainfall,
            'population': population,
            'temperature': temp,
            'water_usage': water_usage
        }])
        prediction = model.predict(features)[0]

        return render_template('result.html', prediction=prediction)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
