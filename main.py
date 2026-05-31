from fastapi import FastAPI

from pydantic import BaseModel

app = FastAPI()

 
students=[

  {"id":1,"name":"rajesh","age":23,"color":"green"},

  {"id":2,"name":"uday","age":34,"color":"blue"}
 ]

class Student(BaseModel):

 
   name:str

   age:int

   color:str



@app.get("/")

def home():

  return{"message":"student api created success"}


@app.get("/students")

def get_students():

    return{"students":students}




@app.post("/students")

def add_Student(student:Student):

    students.append(student.dict())

    return {"message":"student added success","student":student}


@app.put("/students/{student_id}")

def update_student(student_id:int,update_student:Student):

    for student in students:

      if student["id"] == student_id:

        student["name"] = update_Student.name

        student["age"] = update_Student.age

        student["color"] = update_Student.color

    return {"student":"student update success","studnet":student}

    return {"message":"student not found"}


    @app.delete("/students/{student_id}")

    def delete_student(student_id:int):

      for student in students:

        if student["id"] == student_id:

          students.remove(student)

      return{"message":"student deleted success"}

      return{"message":"student nit found"}
