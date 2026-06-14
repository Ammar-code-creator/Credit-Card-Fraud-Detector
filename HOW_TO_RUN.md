# FraudShield — Setup Guide

## Folder structure (what you should have)
```
fraud_app/
├── app.py
├── requirements.txt
├── fraud_model.pkl        ← download from Colab
├── scaler.pkl             ← download from Colab
├── HOW_TO_RUN.md
└── templates/
    └── index.html
```

---

## Step 1 — Get the model files from Colab

Run your notebook in Colab all the way through Cell 8 ("Save Model").
Then in a new Colab cell run:

```python
from google.colab import files
files.download('fraud_model.pkl')
files.download('scaler.pkl')
```

Two files will download to your PC. Put both inside the `fraud_app/` folder.

---

## Step 2 — Install dependencies (run once)

Open a terminal inside the `fraud_app/` folder:

```bash
pip install -r requirements.txt
```

---

## Step 3 — Run the app

```bash
python app.py
```

You should see:
```
✅  Model and scaler loaded successfully.
 * Running on http://127.0.0.1:5000
```

Open your browser at **http://localhost:5000** and you'll see the app.

---

## Step 4 — Deploy online (so others can use it)

### Option A — Render.com (recommended, free)
1. Push the `fraud_app/` folder to a GitHub repo.
2. Go to https://render.com → New → Web Service → connect your repo.
3. Set:
   - **Build command:** `pip install -r requirements.txt`
   - **Start command:** `gunicorn app:app`
4. Click Deploy. You'll get a public URL like `https://fraudshield.onrender.com`.

### Option B — Railway.app (also free)
1. Push to GitHub.
2. Go to https://railway.app → New Project → Deploy from GitHub.
3. Railway auto-detects Flask. Done.

> **Note:** Both platforms have free tiers. The app "sleeps" after 15 min of
> inactivity on free plans, so the first request after a while may be slow.

---

## Does it retrain when someone uses it?

**No.** The model loads once when the server starts.
Every user request just calls `model.predict()` which takes milliseconds.
Think of the `.pkl` files as a frozen snapshot of the trained model.
You would only need to retrain if you got new data and wanted to improve it.
