from fastapi import FastAPI, HTTPException
from models_val import Student
from typing import List

students_db: List[Student] = []

app = FastAPI()

@app.get('/students', response_model=List[Student])
def get_students():
    return students_db

@app.get('/students/{stu_id}',response_model=Student)
def get_student(stu_id: int):
    for index, student in enumerate(students_db):
        if student.id == stu_id:
            return students_db[index]
    raise HTTPException(status_code=404,detail = 'Student Not Found')

@app.post('/add_student',response_model = Student)
def add_student(new_stu: Student):
    for index, student in enumerate(students_db):
       if student.id == new_stu.id:
           raise HTTPException(status_code=400, detail='Student already exists')
    students_db.append(new_stu)
    return new_stu

@app.put('/updated_student/{stu_id}',response_model=Student)
def update_student(stu_id:int,updated_student:Student):
    for index, student in enumerate(students_db):
        if student.id == stu_id:
            students_db[index] == updated_student
    raise HTTPException(status_code=404,detail = 'Student Not Found')