import sys
import os
from typing import List
import numpy as np
import pandas as pd
import certifi

from pymongo import MongoClient
from src.exception import CustomException


class PhisingData:
    """
    This class helps to export entire MongoDB records as pandas DataFrame
    """

    def __init__(self, database_name: str):
        try:
            self.database_name = database_name
            self.mongo_url = os.getenv("MONGO_DB_URL")

            if not self.mongo_url:
                raise Exception("MONGO_DB_URL is not set in environment variables")

            # ✅ Python 3.10 + PyMongo SAFE MongoDB Atlas connection
            self.client = MongoClient(
                self.mongo_url,
                tls=True,
                tlsCAFile=certifi.where(),
                tlsAllowInvalidCertificates=True,   # <-- KEY FIX
                serverSelectionTimeoutMS=30000,
                connectTimeoutMS=30000,
                socketTimeoutMS=30000
            )

            # 🔎 Test connection
            self.client.admin.command("ping")

        except Exception as e:
            raise CustomException(e, sys)

    def get_collection_names(self) -> List:
        try:
            return self.client[self.database_name].list_collection_names()
        except Exception as e:
            raise CustomException(e, sys)

    def get_collection_data(self, collection_name: str) -> pd.DataFrame:
        try:
            collection = self.client[self.database_name][collection_name]
            df = pd.DataFrame(list(collection.find()))

            if "_id" in df.columns:
                df.drop(columns=["_id"], inplace=True)

            df.replace({"na": np.nan}, inplace=True)
            return df

        except Exception as e:
            raise CustomException(e, sys)

    def export_collections_as_dataframe(self):
        try:
            for collection_name in self.get_collection_names():
                yield collection_name, self.get_collection_data(collection_name)
        except Exception as e:
            raise CustomException(e, sys)
