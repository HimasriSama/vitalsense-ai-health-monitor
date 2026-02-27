from flask import Flask, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

def generate_health_data():

    heart_rate = random.randint(70,110)
    spo2 = random.randint(90,100)
    temperature = round(random.uniform(36.5,38.8),1)

    # Risk Detection
    if heart_rate > 105 and spo2 < 93 and temperature > 38:
        risk = "HIGH"
    elif heart_rate > 95 or spo2 < 95:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    risk_score = random.randint(30,90)

    return {
        "heart_rate": heart_rate,
        "spo2": spo2,
        "temperature": temperature,
        "risk": risk,
        "risk_score": risk_score
    }

@app.route("/health-data")
def health_data():
    return jsonify(generate_health_data())

if __name__ == "__main__":
    app.run(debug=True)