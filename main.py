from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class Newcourse(BaseModel):
    id: int = Field(...)
    code: str = Field(...)
    name: str = Field(..., min_length=1)
    duration: int = Field(..., gt=0)
    fee: int = Field(..., ge=0)

@app.post("/courses", status_code=status.HTTP_201_CREATED)
def add_new_course(course_data: Newcourse):
    for i in courses:
        if i["code"] == course_data.code:
            raise HTTPException(
                status_code=409,
                detail="Code mới đang trùng với code cũ"
            )
    
    courses.append(course_data.model_dump()) 
    return {
        "message": "Course created successfully",
        "data": courses
    }

@app.get("/courses")
def show_list():
    return courses

@app.get("/courses/{course_id}")
def get_course_by_id(course_id: int):
    for i in courses:
        if i["id"] == course_id:
            return i
    raise HTTPException(
        status_code=404,
        detail="Course not found."
    )

@app.put("/courses/{course_id}")
def update_course(course_id: int, updated_data: Newcourse):
    for i in courses:
        if i["id"] == course_id:
            i["code"] = updated_data.code
            i["name"] = updated_data.name
            i["duration"] = updated_data.duration
            i["fee"] = updated_data.fee
            return courses
    raise HTTPException(
        status_code=404,
        detail="Course not found."
    )

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for i in courses:
        if i["id"] == course_id:
            courses.remove(i)
            return courses
    raise HTTPException(
        status_code=404,
        detail="Course not found."
    )