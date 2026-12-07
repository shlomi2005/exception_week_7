from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

quotes = [{"saba": "aba aba bab"}, {"shashsa": "dadw"}]


@app.get("/")
def show():
    return {"message": "Hello from my first server!"}


@app.get("/quotes")
def all_quotes():
    return quotes


@app.get("/quotes/count")
def show_count():
    return len(quotes)


students = [
    {"id": 1, "name": "Dana", "age": 24, "city": "Haifa"},
    {"id": 2, "name": "Avi", "age": 31, "city": "Tel Aviv"},
    {"id": 3, "name": "Noa", "age": 22, "city": "Haifa"},
]

# תרגיל 5 חוברת 4


@app.get("/students/stats")
def students_stats():
    total_grades = 0
    for student in students:
        total_grades += student["age"]
    return {"count": len(students), "average_age": round(total_grades/len(students), 1)}


# תרגיל 1 חוברת 4

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    raise HTTPException(status_code=404, detail="student " +
                        str(student_id) + " not found")


# תרגיל 2 חוברת 4

@app.get("/students")
def list_students(city: str = None):
    if city is None:
        return students
    students_city = []
    for student in students:
        if student["city"] == city:
            students_city.append(student)
    return students_city


# תרגיל 3 חוברת 4
class StudentIn(BaseModel):
    name: str
    age: int
    city: str


@app.post("/students", status_code=201)
def create_student(student: StudentIn):
    if student.age < 16:
        raise HTTPException(status_code=400, detail="age must be at least 16")
    new_student = {"id": len(students)+1, "name": student.name,
                   "age": student.age, "city": student.city}
    students.append(new_student)
    return new_student
