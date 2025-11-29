from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

with open('models/weater_model.pkl', 'rb') as file:
    model = pickle.load(file)
    
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    temp = float(request.form['temperature'])
    humidity = float(request.form['humidity'])
    wind_speed = float(request.form['wind_speed'])
    
    new_data = pd.DataFrame({
        'temperature': [temp],
        'humidity': [humidity],
        'wind_speed': [wind_speed]
    })
    
    prediction = model.predict(new_data)[0]
    result = 'Sunny ☀️' if prediction == 1 else 'Rainy 🌧️'
    
    return render_template('index.html', result=result)


if __name__ == '__main__':
    app.run(debug=True, port=5002)