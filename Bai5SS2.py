from fastapi import FastAPI
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]
app = FastAPI()
@app.get("/books")
def get_list_book():
    return {"message":"Danh sách hiện tại",
            "data":books}   
@app.get("/books/detail")
def get_book_detail():
    return {"message":"Chi tiết sách",
            "data": books[1]}
@app.post("/books")
def add_books():
    return {"message":"Thêm sách thành công"}
@app.put("/books/update")
def update_books():
    return {"message":"Cập nhật sách thành công"}
@app.delete("/books/delete")
def delete_books():
    return {"message":"Xóa sách thành công"}
@app.get("/books/statistics")
def statistics_books():
    return {"message":"Thông kê danh sách sách",
            "total_books":len(books)}
