from flask import Flask, request
from pymongo import MongoClient, WriteConcern, ReadPreference

# create app with flask
app = Flask(__name__)

uri = "mongodb+srv://qas3_db_user:<password>@cluster0.aaeuif0.mongodb.net/?appName=Cluster0"
# connect to mongodb cluster (via srv connection string)
client = MongoClient(uri)

# grab database
db = client["ev_db"]

@app.get("/")
def ping():
    return "<p>Server is active and running!</p>"


@app.post("/insert-fast")
def write_fast_unsafe():

    # get the collection within the route so we can
    # set the write concern on a collection level
    collection = db.get_collection("vehicles", write_concern=WriteConcern(w=1, j=False))

    # parse json body from the request
    data = request.json
    # and attempt to insert it into the collection (using w=1)
    result = collection.insert_one(data)

    return {"inserted_id": str(result.inserted_id)}, 201


@app.post("/insert-safe")
def write_durable():
   
    # w="majority" makes sure the write has been acknowledged
    # by the majority of nodes before proceeding
    collection = db.get_collection("vehicles", write_concern=WriteConcern(w="majority", j=True))


    data = request.json

    result = collection.insert_one(data)

    return {"inserted_id": str(result.inserted_id)}, 201


@app.get("/count-tesla-primary")
def read_strongly_consistent():
    
    # get the collection within the route so we can
    # set the read preference on a collection level
    collection = db.get_collection("vehicles", read_preference=ReadPreference.PRIMARY)

    # count the number of documents with Make = TESLA
    count = collection.count_documents({"Make": "TESLA"})

    return {"count": count}, 200


@app.get("/count-bmw-secondary")
def read_eventually_consistent():

    # SECONDARY_PREFERRED can fall back to the primary if needed
    collection = db.get_collection("vehicles", read_preference=ReadPreference.SECONDARY_PREFERRED)

    count = collection.count_documents({"Make": "BMW"})

    return {"count": count}, 200