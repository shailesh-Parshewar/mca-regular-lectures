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


@app.post("/students", status_code=201)
def insert_student(student: Student):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        query = """
INSERT INTO Students (name, email, course) VALUES (%s, %s, "MCA")
"""
        cursor.execute(query, (student.name, student.email))
        connection.commit()
        connection.close()
        return { "message" : "created", "student_id" : cursor.lastrowid}
    except mysql.connector.Error as e:
        return { "message" : "error", "error": str(e)}


@app.get("/students")
def get_all_students():
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        query = "select * from students"
        cursor.execute(query)
        students=  cursor.fetchall()
        cursor.close()
        connection.close()

        return { "message" : "OK", "data" : students}
    except Exception as e:
        return { "message": "error", "error": str(e)}