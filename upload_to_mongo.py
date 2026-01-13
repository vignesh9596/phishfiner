import pandas as pd
from pymongo import MongoClient
from urllib.parse import quote_plus
import certifi

# CSV path (as per your folder)
csv_path = "upload_data_to_db/phising_08012020_120000.csv"
df = pd.read_csv(csv_path)
print("CSV loaded:", df.shape)

# MongoDB credentials
username = "phish_user"
password = quote_plus("Phish1234")  # IMPORTANT

# MongoDB URI (from your screenshot)
uri = f"mongodb+srv://phish_user:Phish1234@clusterphish.djk1kbg.mongodb.net/?appName=Clusterphish"

# Connect
client = MongoClient(uri,tls=True, tlsCAFile=certifi.where())

# Test connection
print(client.admin.command("ping"))

# Database & Collection
db = client["phishing"]
collection = db["phishing"]

# Insert data
collection.insert_many(df.to_dict("records"), ordered=False)

print("Dataset uploaded successfully to MongoDB Atlas")
