from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("model/heart_disease_model.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    probability = None

    if request.method == "POST":
        data = {
    "age": int(request.form.get("age", 0)),
    "sex": int(request.form.get("sex", 0)),
    "cp": int(request.form.get("cp", 0)),
    "trestbps": int(request.form.get("trestbps", 0)),
    "chol": int(request.form.get("chol", 0)),
    "fbs": int(request.form.get("fbs", 0)),
    "restecg": int(request.form.get("restecg", 0)),
    "thalach": int(request.form.get("thalach", 0)),
    "exang": int(request.form.get("exang", 0)),
    "oldpeak": float(request.form.get("oldpeak", 0)),
    "slope": int(request.form.get("slope", 0)),
    "ca": int(request.form.get("ca", 0)),
    "thal": int(request.form.get("thal", 0))
}


        input_df = pd.DataFrame([data])

        pred = model.predict(input_df)[0]
        proba = model.predict_proba(input_df)[0][1]

        probability = round(proba * 100, 2)

        prediction = (
            "High Risk of Heart Disease"
            if pred == 1
            else "Low Risk of Heart Disease"
        )

    return render_template(
        "index.html",
        prediction=prediction,
        probability=probability
    )

if __name__ == "__main__":
    app.run(debug=True)
