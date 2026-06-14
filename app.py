from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np
import os

app = Flask(__name__)

# ── Load model & scaler once at startup ───────────────────────────────────────
BASE = os.path.dirname(os.path.abspath(__file__))

try:
    model  = joblib.load(os.path.join(BASE, 'fraud_model.pkl'))
    scaler = joblib.load(os.path.join(BASE, 'scaler.pkl'))
    print("✅  Model and scaler loaded successfully.")
except FileNotFoundError as e:
    print(f"❌  {e}")
    print("    Place fraud_model.pkl and scaler.pkl in the same folder as app.py")
    model = scaler = None


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Model not loaded. See server console.'}), 500

    data = request.get_json()
    if not data or 'features' not in data:
        return jsonify({'error': 'Send JSON with a "features" key.'}), 400

    features = data['features']          # list of 30 values: Time, V1-V28, Amount
    if len(features) != 30:
        return jsonify({'error': f'Expected 30 features, got {len(features)}.'}), 400

    try:
        X = np.array(features, dtype=float).reshape(1, -1)

        # Scale Time (col 0) and Amount (col 29) — same as training
        X[0, 0]  = scaler.transform([[X[0, 0],  0]])[0][0]   # Time
        X[0, 29] = scaler.transform([[0, X[0, 29]]])[0][1]   # Amount

        prob      = float(model.predict_proba(X)[0][1])
        label     = 'Fraud' if prob > 0.5 else 'Legitimate'
        risk_pct  = round(prob * 100, 2)

        return jsonify({
            'prediction': label,
            'fraud_probability': prob,
            'risk_percentage': risk_pct,
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/health')
def health():
    return jsonify({'status': 'ok', 'model_loaded': model is not None})


if __name__ == '__main__':
    app.run(debug=True, port=5000)
