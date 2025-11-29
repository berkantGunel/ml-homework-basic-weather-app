# Weather Prediction ML Homework 🌦️

Machine Learning homework project: A Flask web application that predicts weather conditions (Sunny/Rainy) based on temperature, humidity, and wind speed using a trained Logistic Regression model.

## Project Structure

```
Basic_Weather_App/
├── app.py                  # Flask web application
├── templates/              # HTML templates
│   └── index.html         # Main web interface
├── models/                 # Trained ML models
│   └── weater_model.pkl   # Logistic Regression model
├── notebooks/              # Jupyter notebooks
│   └── sahte_hava.ipynb   # Model training notebook
├── requirements.txt        # Python dependencies
└── README.md              # Project documentation
```

## Features

- 🌡️ Temperature-based prediction
- 💧 Humidity analysis
- 🌬️ Wind speed consideration
- 🎨 Modern, responsive UI
- ⚡ Real-time predictions

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/ml-homework-weather-app.git
cd ml-homework-weather-app
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Run the Flask application:

```bash
python app.py
```

2. Open your browser and navigate to:

```
http://127.0.0.1:5002
```

3. Enter weather parameters:

   - Temperature (°C)
   - Humidity (%)
   - Wind Speed (km/h)

4. Click "Predict" to see the weather forecast!

## Requirements

- Python 3.8+
- Flask
- scikit-learn
- pandas
- pickle

## Model Details

- **Algorithm**: Logistic Regression
- **Input Features**: Temperature, Humidity, Wind Speed
- **Output**: Binary classification (Sunny ☀️ / Rainy 🌧️)

## Author

Machine Learning Homework Project

## License

Educational purposes only
