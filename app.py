from flask import Flask, render_template, request
from model import analyze_task

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        task = request.form["task"]
        time_spent = int(request.form["time"])

        result = analyze_task(task, time_spent)

    return render_template("index.html", result=result)
import os
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)