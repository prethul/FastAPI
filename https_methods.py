from fastapi import FastAPI,Path,HTTPException
import json

app = FastAPI()

def load_file():
    with open('students.json','r') as data:
        data = json.load(data)
    return data    
        
@app.get("/")
def hello ():
    return "Student Management SystemAPI"

@app.get("/about")
def about ():
    return "Return about of the system"

@app.get("/view")
def view_student():
    data = load_file()
    return data

@app.get("/view/{student_id}")
def view_students(student_id: str = Path(..., description = "student_id of a student",example = "S001")):
    data = load_file()   
    if student_id in data:
        return data[student_id]
    else:
        raise HTTPException(status_code =404,detail ="student not found")