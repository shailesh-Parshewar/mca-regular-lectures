from fastapi import FastAPI, HTTPException
import mysql.connector
from pydantic import BaseModel
LMAO = str
class Student(BaseModel):
    name: LMAO
    email: LMAO
    password : LMAO

def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root", # user apla wala tak
        password="Djkstra@45ys", # password apla wala tak
        database="fastapiDb" # database apla wala tak
    )
    return connection

app = FastAPI()

@app.get("/")
def root():
    return { "message" : "server running"}

@app.get("/health")
def health():
    try:
        db = get_db_connection()
        if db.is_connected():
            db.close()
            return { "message": "OK", "db" : "connected"}
        
    except mysql.connnector.Error as e:
        return { "message": "error", "error": str(e)}
        
    return { "health": "OK", "db": "disconnected"}