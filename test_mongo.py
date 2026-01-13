from dotenv import load_dotenv
load_dotenv()

from src.data_access.phising_data import PhisingData

ph = PhisingData(database_name="phising")
print(ph.get_collection_names())
