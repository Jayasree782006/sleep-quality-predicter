import pandas as pd
from flask import Flask, request, render_template_string

app = Flask(__name__)

# =========================
# LOAD DATASETS
# =========================

try:
    df1 = pd.read_csv("Sleep_health_and_lifestyle_dataset.csv")
    df2 = pd.read_csv("sleep_Efficiency.csv")  # your file name
    print("Datasets Loaded Successfully ✅")
except:
    print("Error loading datasets ❌")

# =========================
# HTML UI (COLORFUL)
# =========================

html = """
<!DOCTYPE html>
<html>
<head>
<title>Sleep Quality Predictor</title>

<style>
body {
    background: linear-gradient(to right, #1e3c72, #2a5298);
    font-family: Arial;
    color: white;
    text-align: center;
}

.container {
    margin-top: 40px;
}

input {
    padding: 10px;
    margin: 10px;
    border-radius: 10px;
    border: none;
    width: 200px;
}

button {
    padding: 10px 20px;
    background: #00c6ff;
    border: none;
    border-radius: 10px;
    color: white;
    font-size: 16px;
}

.result {
    margin-top: 30px;
    padding: 20px;
    background: rgba(255,255,255,0.1);
    border-radius: 15px;
}
</style>
</head>

<body>

<div class="container">

<h1>🌙 Sleep Quality Predictor</h1>

<form method="post">
<input name="sleep" placeholder="Sleep Duration (hrs)" required><br>
<input name="stress" placeholder="Stress Level (1-10)" required><br>
<input name="activity" placeholder="Activity Level" required><br>
<input name="age" placeholder="Age" required><br>

<button type="submit">Predict</button>
</form>

{% if q %}
<div class="result">
<h2>🧠 Prediction Result</h2>

<h3>Sleep Quality: {{q}}</h3>
<h3>Sleep Efficiency: {{e}}</h3>

{% if q == "Poor" %}
<p>⚠️ Reduce stress, avoid mobile before sleep.</p>
{% elif q == "Average" %}
<p>🙂 Maintain routine for better sleep.</p>
{% else %}
<p>✅ Excellent sleep habits! Keep going.</p>
{% endif %}

</div>
{% endif %}

</div>

</body>
</html>
"""

# =========================
# ROUTE
# =========================

@app.route("/", methods=["GET", "POST"])
def home():
    q = None
    e = None

    if request.method == "POST":
        sleep = float(request.form["sleep"])
        stress = float(request.form["stress"])
        activity = float(request.form["activity"])
        age = float(request.form["age"])

        # SIMPLE LOGIC (BASED ON PROJECT)
        if sleep < 5 or stress > 8:
            q = "Poor"
        elif sleep < 7:
            q = "Average"
        else:
            q = "Good"

        # Efficiency Calculation
        e = round((sleep / 8) * 100, 2)

    return render_template_string(html, q=q, e=e)

# =========================
# RUN
# =========================

if __name__ == "__main__":
    app.run(debug=True)