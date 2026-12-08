from fastapi import FastAPI,Path,HTTPException,Query, Body
import json
from pydantic import BaseModel,Field
from typing import Annotated,Optional
from fastapi.responses import JSONResponse
app = FastAPI()

class Student(BaseModel):
    id : Annotated[str,Field(...,description ="Student_id of a student",example ="S001")]
    name:Annotated[str,Field(...,description = "Student name")]
    age: Annotated[int ,Field(...,gt = 0,lt =50, description ="Student_id of a student",example ="S001")]
    student_class : Annotated[int ,Field(...,gt = 0,lt =13, description ="Student_id of a student",example ="S001")]
    roll : Annotated[int ,Field(...,gt = 0,lt =101)]
    Math_marks: Annotated[int ,Field(...,gt = 0,lt =101)]
    English_marks: Annotated[int ,Field(...,gt = 0,lt =101)]
    Science_marks: Annotated[int ,Field(...,gt = 0,lt =101)]
    phone: Annotated[str,Field(...,example ="019384746374")]
    
class StudentUpdate(BaseModel):
    name:Annotated[Optional[str],Field(default = None)]
    age: Annotated[Optional[str],Field(default = None)]
    student_class : Annotated[Optional[int],Field(default = None)]
    roll : Annotated[Optional[int],Field(default = None)]
    Math_marks: Annotated[Optional[int],Field(default = None)]
    English_marks: Annotated[Optional[int],Field(default = None)]
    Science_marks: Annotated[Optional[int],Field(default = None)]
    phone: Annotated[Optional[str],Field(default = None)]   
    

def load_file():
    with open('students.json','r') as data:
        data = json.load(data)
    return data    
        
def save_file(data):
    with open('students.json','w') as f:
        json.dump(data,f)
             
        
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
    

@app.get("/sort")
def view_sort_student(sorted_by : str = Query(..., description = "Sort on the basis of class,age,roll,marks,"),order : str = Query('asc', description = "Choose the order")):
    valid_fields = ["name","age", "student_class","roll","Math marks","English marks","Science marks"]
    
    if sorted_by not in valid_fields:
        raise HTTPException(status_code =404,detail =f"Invalid field.. select from{valid_fields}")
    
    if order not in ['asc','desc']:
        raise HTTPException(status_code = 404,detail ="Put the right order")
        
    data = load_file()
    
    if order == 'asc':
        sorted_data = list(data.values())
        sorted_data.sort(key = lambda x : x[sorted_by])
        return sorted_data
    else:
        sorted_data = list(data.values())
        sorted_data.sort(key = lambda x : x[sorted_by],reverse=True)
        return sorted_data
        
        
# post method
@app.post("/create")

def create_student(student : Student):
    
    data = load_file()    
    
    if student.id in data:
        raise HTTPException(status_code = 400,detail ="Duplicate student id")
    
    data[student.id] = student.model_dump(exclude =["id"]) 
    
    save_file(data)
    
    return JSONResponse(status_code = 201, content = {'message' : 'student created successfully'})


@app.put("/edit/{student_id}")

def update_student(student_id : str ,student : StudentUpdate):
    
    data = load_file()    
    
    if student.id not in data:
        raise HTTPException(status_code = 404,detail ="Student not exist")
    
    data[student.id].update(student.model_dump(exclude_unset = True)) 
    
    save_file(data)
    
    return JSONResponse(status_code = 201, content = {'message' : 'student created successfully'})



@app.delete("/edit/{student_id}")

def update_student(student_id : str ,student : StudentUpdate):
    
    data = load_file()    
    
    if student.id not in data:
        raise HTTPException(status_code = 404,detail ="Student not exist")
    
    data[student.id].update(student.model_dump(exclude_unset = True)) 
    
    save_file(data)
    
    return JSONResponse(status_code = 201, content = {'message' : 'student created successfully'})