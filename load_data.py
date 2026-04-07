from pymongo import MongoClient
import pandas as pd

uri = "mongodb+srv://qas3_db_user:<password>@cluster0.aaeuif0.mongodb.net/?appName=Cluster0"

# connect to mongodb cluster (via srv connection string)
client = MongoClient(uri)

try:
    # Send a ping to confirm a successful connection
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")

    # grab database
    db = client["ev_db"]

    # Access a collection
    collection = db["vehicles"]

    print("Beginning read")

    for chunk in pd.read_csv("Electric_Vehicle_Population_Data.csv", chunksize=5000):
        records = chunk.to_dict(orient="records")
        collection.insert_many(records)

    print("Done! Data uploaded to MongoDB.")

except Exception as e:
    print(e)