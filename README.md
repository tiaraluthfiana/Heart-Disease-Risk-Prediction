# ❤️ Heart Disease Risk Prediction

A machine learning web app that predicts a person's risk of heart disease from clinical and lifestyle inputs.

## Overview

Heart disease is one of the leading causes of death worldwide, and early risk screening can help people seek care sooner. This project trains a classification model on a heart disease dataset and serves it through a simple web app: enter patient information, get a predicted risk result.

> ⚠️ **Disclaimer:** This project is for learning and portfolio purposes only. It is not a medical device and must not be used for diagnosis or treatment decisions.

## Features

- Model training and evaluation in a Jupyter Notebook
- Saved trained model, loaded by the app for inference
- Web form for entering patient data and viewing the predicted risk

## Dataset

- **Source:** `<dataset name / link, e.g. UCI Heart Disease or Kaggle>`
- **Size:** `<number of rows> rows, <number of features> features`
- **Target:** presence / absence of heart disease
- **Features:** `<e.g. age, sex, chest pain type, resting blood pressure, cholesterol, max heart rate, ...>`

## Model

| Item | Detail |
|---|---|
| Algorithm | `<e.g. Logistic Regression / Random Forest>` |
| Preprocessing | `<e.g. scaling, encoding, train/test split>` |

**Results:**

| Metric | Score |
|---|---|
| Accuracy | `<xx%>` |
| Recall | `<xx%>` |
| Precision | `<xx%>` |
| ROC-AUC | `<x.xx>` |

## Tech Stack

- Python
- Pandas, NumPy
- Scikit-learn
- Flask (web app, HTML templates)
- Jupyter Notebook

## Project Structure

```
Heart-Disease-Risk-Prediction/
├── data/                # Dataset
├── model/               # Trained model file(s)
├── templates/           # HTML templates for the web app
├── app.py               # Web app entry point
├── train_model.ipynb    # Data exploration, training, evaluation
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/tiaraluthfiana/Heart-Disease-Risk-Prediction.git
cd Heart-Disease-Risk-Prediction
```

### 2. Create a virtual environment (optional)

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install flask pandas numpy scikit-learn joblib
```

### 4. (Optional) Retrain the model

Open `train_model.ipynb` and run all cells. The trained model is saved to `model/`.

### 5. Run the app

```bash
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## Future Work

- Add a `requirements.txt` for reproducible setup
- Compare more models and tune hyperparameters
- Add model explainability (e.g., feature importance / SHAP)
- Deploy the app online

## Author

**Tiara Luthfiana Puspa Marizka**
Informatics graduate, Telkom University Surabaya

[GitHub](https://github.com/tiaraluthfiana)
