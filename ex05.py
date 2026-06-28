"""
1. Chủ đề đã chọn: Quản lý khóa học (Course Management)

2. Lý do chọn: Chủ đề khóa học có đầy đủ các hành động cơ bản của một hệ
thống quản lý (xem danh sách, xem chi tiết, thêm, sửa, xóa, thống kê) và
dễ mở rộng thêm các endpoint sáng tạo (khóa học mới nhất, khóa học phổ
biến) nên phù hợp để luyện tập thiết kế routing.

3. Bảng thiết kế routing:

    Method | Endpoint              | Mục đích
    -------|------------------------|----------------------------------
    GET    | /courses               | Lấy danh sách tất cả khóa học
    GET    | /courses/detail        | Xem chi tiết một khóa học
    POST   | /courses               | Thêm khóa học mới
    PUT    | /courses/update        | Cập nhật thông tin khóa học
    DELETE | /courses/delete        | Xóa một khóa học
    GET    | /courses/statistics    | Xem thống kê tổng quan khóa học
    GET    | /courses/newest        | Xem các khóa học mới nhất (mở rộng)
    GET    | /courses/popular       | Xem các khóa học phổ biến (mở rộng)

4. Giải thích lựa chọn HTTP method:
   - GET dùng cho các hành động chỉ đọc dữ liệu (danh sách, chi tiết,
     thống kê, mới nhất, phổ biến).
   - POST dùng để thêm mới một khóa học vào hệ thống.
   - PUT dùng để cập nhật toàn bộ/một phần thông tin khóa học đã tồn tại.
   - DELETE dùng để xóa khóa học khỏi hệ thống.

5. Quy ước đặt tên: Endpoint được nhóm chung dưới tiền tố "/courses" để
thể hiện rõ đây là các API thuộc cùng một nhóm tài nguyên (course). Tên
hàm xử lý được đặt theo dạng "verb_resource" (ví dụ: get_course_list,
add_new_course) để dễ đọc và dễ tra cứu trong Swagger UI.
"""

from fastapi import FastAPI

app = FastAPI(title="Course Management API")


@app.get("/courses")
def get_course_list():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": ["Python cơ bản", "FastAPI nâng cao", "OOP với Python"]
    }


@app.get("/courses/detail")
def get_course_detail():
    return {
        "message": "Xem chi tiết khóa học thành công",
        "data": {
            "name": "FastAPI nâng cao",
            "instructor": "Nguyen Van A",
            "duration_weeks": 6
        }
    }


@app.post("/courses")
def add_new_course():
    return {"message": "Thêm khóa học mới thành công"}


@app.put("/courses/update")
def update_course():
    return {"message": "Cập nhật thông tin khóa học thành công"}


@app.delete("/courses/delete")
def delete_course():
    return {"message": "Xóa khóa học thành công"}


@app.get("/courses/statistics")
def get_course_statistics():
    return {
        "message": "Lấy thống kê khóa học thành công",
        "data": {
            "total_courses": 12,
            "total_students": 350,
            "average_rating": 4.6
        }
    }


@app.get("/courses/newest")
def get_newest_courses():
    return {
        "message": "Lấy danh sách khóa học mới nhất thành công",
        "data": ["FastAPI nâng cao", "Database với SQL"]
    }


@app.get("/courses/popular")
def get_popular_courses():
    return {
        "message": "Lấy danh sách khóa học phổ biến thành công",
        "data": ["Python cơ bản", "OOP với Python"]
    }