from fastapi import FastAPI, Query
from pydantic import BaseModel, Field
from typing import Optional

class CourseCreate(BaseModel):
    id : int
    code : str
    name : str
    duration : int = Field(gt=0)
    fee : float = Field(gt=0)

class CourseUpdate(BaseModel):
    code : Optional[str] = None
    name : Optional[str] = None
    duration : Optional[int] = Field(gt=0)
    fee : Optional[float] = Field(gt=0)

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

@app.post("/courses")
def create_course(new_course = CourseCreate):
    for course in courses:
        if course["id"] == new_course.id:
            return {
                "message": "Khóa học đã tồn tại",
                "data": course
            }
    courses.append({
        "id": new_course.id,
        "code": new_course.code,
        "name": new_course.name,
        "duration": new_course.duration,
        "fee": new_course.fee
    })
    return {
        "message": "Đã thêm khóa học thành công",
        "data": new_course
    }

@app.get("/courses")
def get_courses(
    keyword: Optional[str] = None,
    min_fee: Optional[float] = Query(None,gt=0),
    max_fee: Optional[float] = Query(None,gt=0)
):
    results = courses
    
    # 1. Lọc theo từ khóa (Không phân biệt chữ hoa, chữ thường)
    if keyword:
        kw = keyword.lower()
        results = [c for c in results if kw in c["name"].lower() or kw in c["code"].lower()]
        
    # 2. Lọc theo học phí nhỏ nhất
    if min_fee is not None:
        results = [c for c in results if c["fee"] >= min_fee]
        
    # 3. Lọc theo học phí lớn nhất
    if max_fee is not None:
        results = [c for c in results if c["fee"] <= max_fee]
        
    return {
        "message": "Danh sách khóa học kết hợp bộ lọc",
        "count": len(results),
        "data": results
    }

@app.get("/courses/{course_id}")
def get_course_by_id(course_id):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Chi tiết khóa học cần tìm",
                "data": course
            }
    return {
        "message": "Không tìm thấy khóa học",
        "data": None
    }

@app.put("/courses/{course_id}")
def update_course(course_id, update_course = CourseUpdate):
    for course in courses:
        if course["id"] == course_id:
            course["code"] == update_course.code
            course["name"] == update_course.name
            course["duration"] == update_course.duration
            course["fee"] == update_course.fee
            return {
                "message": "Đã cập nhật thành công khóa học",
                "data": update_course
            }
    return {
        "message": "Không tìm thấy khóa học",
        "data": None
    }

@app.delete("/courses/{course_id}")
def delete_course_by_id(course_id):
    for course in courses:
        if course["id"] == course_id:
            courses.remove(course)
            return {
                "message": "Đã xóa khóa học thành công",
                "data": courses
            }
    return {
        "message": "Không tìm thấy khóa học",
        "data": None
    }

