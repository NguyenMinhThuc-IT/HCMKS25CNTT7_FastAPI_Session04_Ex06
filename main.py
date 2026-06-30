from fastapi import FastAPI, Query, HTTPException, status
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI(title="Hệ thống Quản lý Khóa học")

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_all_courses():
    """
    Trả về toàn bộ danh sách khóa học hiện có trong hệ thống.
    """
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }
@app.get("/courses/search")
def search_courses(
    mode: Optional[str] = Query(None, description="Lọc theo hình thức học: online/offline"),
    category: Optional[str] = Query(None, description="Lọc theo nhóm khóa học: backend/frontend")
):
    """
    Tìm kiếm và lọc khóa học dựa trên hai tham số tùy chọn: mode và category.
    """
    filtered_courses = courses

    # Tình huống 1: Lọc theo hình thức học (mode) nếu có truyền vào
    if mode is not None:
        filtered_courses = [c for c in filtered_courses if c["mode"].lower() == mode.lower()]

    # Tình huống 2: Lọc theo nhóm khóa học (category) nếu có truyền vào
    if category is not None:
        filtered_courses = [c for c in filtered_courses if c["category"].lower() == category.lower()]

    return {
        "message": "Kết quả tìm kiếm khóa học",
        "data": filtered_courses
    }

@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    """
    Tìm kiếm thông tin chi tiết một khóa học cụ thể dựa vào ID trên URL.
    """
    # Duyệt qua danh sách để tìm khóa học có id trùng khớp
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }
    
    # Nếu vòng lặp kết thúc mà không tìm thấy, trả về lỗi HTTP 404 Not Found kèm thông báo
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Không tìm thấy khóa học"
    )