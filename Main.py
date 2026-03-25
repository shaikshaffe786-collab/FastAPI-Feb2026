#pip install fastapi, pydantic, uvicorn
#python -m uvicorn Main:app --reload
#Import jason
import json
from fastapi import FastAPI, HTTPException, Path, Query

app=FastAPI()

#localhost:8000/hello
@app.get("/hello")
def say_Hello():
    return "Hey Is it updated,thanks for the update, done"

#localhost:8000/bye
@app.get("/bye")
def say_bye():
    return "Bye Everyone"

def load_students_data():
          #load students data from json file
          with open("students.json") as f:
              students_data = json.load(f)
              
              return students_data


def load_students_data():
    #load students data from json file
    with open("students.json") as f:
        students_data = json.load(f)
        
        return students_data


#Get all students on website
#/students
@app.get("/students")
def get_students():
    #Get all students data from json file
    return load_students_data()

#students/ST001
#Path parameters => Passed via curley braces {}
@app.get("/students/{student_id}")
def get_student_with_id(student_id: str=Path(...,), description="The ID of the student to retrieve details for", example="ST001"):
    data = load_students_data()

    if student_id not in data:
         raise HTTPException(status_code=404, detail="Student details not found")
    
    return data[student_id]

# #students/ST001
# #Query parameters 
# @app.get("/studentsQ/")
# def get_student_with_id(student_id: str=Query(...,), description="Student ID", example="ST001"):
#     data = load_students_data()

#     if student_id not in data:
#          raise HTTPException(status_code=404, detail="Student details not found")
    
#     return data[student_id] 