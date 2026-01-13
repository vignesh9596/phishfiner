import os

from flask import Flask, render_template, jsonify, request, send_file
from src.exception import CustomException
from src.logger import logging as lg
import sys

from src.pipeline.train_pipeline import TrainingPipeline
from src.pipeline.predict_pipeline import PredictionPipeline


from dotenv import load_dotenv
load_dotenv()


print("APP.PY STARTED")

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")
@app.route("/train-page")
def train_page():
    return render_template("train.html")

from flask import request
@app.route("/train", methods=["POST"])
def train_route():
    try:
        file = request.files["file"]

        os.makedirs("artifacts", exist_ok=True)
        upload_path = os.path.join("artifacts", file.filename)
        file.save(upload_path)

        train_pipeline = TrainingPipeline()
        train_pipeline.run_pipeline()

        return "Training Completed Successfully"

    except Exception as e:
        print(e)
        return str(e), 500




@app.route("/predict", methods=["POST", "GET"])
def predict():
    try:
        if request.method == "POST":
            prediction_pipeline = PredictionPipeline(request)
            prediction_file_detail = prediction_pipeline.run_pipeline()

            lg.info("prediction completed. Downloading prediction file.")
            abs_path = os.path.abspath(
            prediction_file_detail.prediction_file_path)
            return send_file(      abs_path,        as_attachment=True        )
        else:
            return render_template("prediction.html")
    except Exception as e:
        raise CustomException(e, sys)


if __name__ == "__main__":
    print("🚀 Flask server started")
    print("👉 Open this link in your browser:")
    print("   http://127.0.0.1:8080/")
    app.run(host="127.0.0.1", port=8080, debug=True,threaded=True)

