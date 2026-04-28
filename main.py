# code here
from fastapi import FastAPI
import pandas as pd
# create object
app = FastAPI()


# create endpoint
@app.get("/")
def handleGetAll():
    return {
        "message" : "hello world"
    }

# create endpoint for handling request 
@app.get("/data")
def handleGetData():
    # baca data dari csv
    df = pd.read_csv("bikeshare_trips.csv")
    # hapus missing values
    df = df.dropna()
    # mengconvert data menjadi json(dict)
    result_conv = df.to_dict(orient="records")
    #result_conv = df.to_dict()
    # memberikan response
    return {
        "data": result_conv
    }

#creating endpoint getting data for specific filter
@app.get("/data/{trip_id}")
def handleGetDataFilter(trip_id: int):
    # baca data dari csv
    df = pd.read_csv("bikeshare_trips.csv")
    # hapus missing values
    df = df.dropna()
    #filter data sesuai trip_id
    df = df[ df["trip_id"] == trip_id]
    #df.query(f"trip_id == {trip_id}")
    # mengconvert data menjadi json(dict)
    result_conv = df.to_dict(orient="records")
    #result_conv = df.to_dict()
    # memberikan response
    return {
        "data": result_conv
    }

# detele endpoint 
@app.delete("/data/{trip_id}")
def handleDeleteData(trip_id: int):
    # baca data dari csv
    df = pd.read_csv("bikeshare_trips.csv")
    # hapus missing values
    df = df.dropna()
    #menghapus data sesuai trip_id
    #df = df[ df["trip_id"] == trip_id]
    df.drop(columns=["trip_id"])
    # mengconvert data menjadi json(dict)
    result_conv = df.to_dict(orient="records")
    #result_conv = df.to_dict()
    #me replace csv existing export ulang dari hasil filter
    
    # memberikan response
    return {
        "data": result_conv
    }