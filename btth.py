from fastapi import FastAPI, HTTPException

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000,
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000,
    },
]

app = FastAPI(
    title=" API lấydanh sách khóa học",
    description="Đây là các API quản lý danh sách khóa học",
    version="1.0.0",
    contact={"email": "Caoanhnguyenduong@gmail.com"},
)


@app.get(
    path="/health",
    tags=["Kiểm tra hệ thống"],
    summary="Đây là API kiểm tra xem hệ thống có hoạt động hay không",
)
def check_system():
    return {"message": "API is running"}


@app.get(
    path="/courses",
    tags=["Danh sách khóa học"],
    summary="Đây là API giúp xem toàn bộ danh sách khóa học",
)
def show_all():
    return {"Danh sách khóa học:": courses}


@app.get(
    path="/courses/{course_id}",
    tags=["Danh sách khóa học"],
    summary="Đây là API giúp xem chi tiết 1 khóa học khóa học",
)
def show_course(course_id: int):
    if course_id <= 0:
        raise HTTPException(status_code=400, detail="course_id phải lớn hơn 0")

    for course in courses:
        if course["id"] == course_id:
            return course

    raise HTTPException(status_code=404, detail="Không tìm thấy khóa học")
