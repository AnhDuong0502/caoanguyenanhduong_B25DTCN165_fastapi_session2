from fastapi import FastAPI

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"},
]

app = FastAPI(
    title=" Quản lý sinh viên",
    description="API lấy danh sách sinh viên đang học",
    version="1.0.0",
)


@app.get(path="/students/active", tags=["Students"])
def get_active_student():
    active_student = []
    for student in students:
        if student["status"] == "active":
            active_student.append(student)

    if len(active_student):
        return {"messeage": "Danh sách sinh viên đang học", "data": []}

    return {"messeage": "Danh sách sinh viên đang học", "data": active_student}


# Input của bài toán là id, name, status.
# Output là Trả về danh sách các sinh viên đang học có status = "active" dưới dạng JSON.
# Điều kiện xác định sinh viên đang học Sinh viên được xem là đang học khi:
# status == "active"
