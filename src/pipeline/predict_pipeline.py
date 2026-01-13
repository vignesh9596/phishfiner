import os
import sys
import shutil
import pandas as pd
from flask import request
from dataclasses import dataclass

from src.logger import logging
from src.exception import CustomException
from src.constant import *
from src.utils.main_utils import MainUtils
from werkzeug.utils import secure_filename
print(">>> USING PREDICT_PIPELINE FROM:", __file__)
print(">>> FILE LOADED SUCCESSFULLY")


@dataclass
class PredictionFileDetail:
    prediction_output_dirname: str = "predictions"
    prediction_file_name: str = "predicted_file.csv"
    prediction_file_path: str = os.path.join(
        prediction_output_dirname, prediction_file_name
    )



class PredictionPipeline:
    def __init__(self, request: request):
        self.request = request
        self.utils = MainUtils()
        self.prediction_file_detail = PredictionFileDetail()
    

    def save_input_files(self) -> str:
        try:
            ROOT_DIR = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "..")
            )
            PREDICTION_DIR = os.path.join(ROOT_DIR, "prediction_artifacts")
            os.makedirs(PREDICTION_DIR, exist_ok=True)

        # Get uploaded file
            if "file" not in self.request.files:
                raise Exception("No file part in request")

            input_csv_file = self.request.files["file"]

            if input_csv_file.filename == "":
                raise Exception("No file selected for prediction")

        # ✅ sanitize filename
            file_name = secure_filename(input_csv_file.filename)

            pred_file_path = os.path.join(PREDICTION_DIR, file_name)

            input_csv_file.save(pred_file_path)

            logging.info(f"File saved at: {pred_file_path}")

            return pred_file_path

        except Exception as e:
            raise CustomException(e, sys)


    def predict(self, features: pd.DataFrame):
        try:
           model = self.utils.load_object("model.pkl")
           preds = model.predict(features)
           return preds

        except Exception as e:
            raise CustomException(e, sys)
    def get_predicted_dataframe(self, input_dataframe_path: str):
        """
        Generates predictions and saves output CSV
        """

        try:
            prediction_column_name: str = TARGET_COLUMN

            input_dataframe: pd.DataFrame = pd.read_csv(input_dataframe_path)

            predictions = self.predict(input_dataframe)

            input_dataframe[prediction_column_name] = predictions

            target_column_mapping = {0: "phising", 1: "safe"}
            input_dataframe[prediction_column_name] = input_dataframe[
                prediction_column_name
            ].map(target_column_mapping)

            os.makedirs(
                self.prediction_file_detail.prediction_output_dirname,
                exist_ok=True,
            )

            input_dataframe.to_csv(
                self.prediction_file_detail.prediction_file_path,
                index=False,
            )

            logging.info("Predictions completed successfully.")

        except Exception as e:
            raise CustomException(e, sys)

    def run_pipeline(self):
        try:
            input_csv_path = self.save_input_files()
            self.get_predicted_dataframe(input_csv_path)

            return self.prediction_file_detail

        except Exception as e:
            raise CustomException(e, sys)