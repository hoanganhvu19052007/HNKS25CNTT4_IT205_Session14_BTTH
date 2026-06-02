grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)},
]


# Hàm xem điểm học sinh (Chức năng 1)
def display_grades(book):
    print("--- BẢNG ĐIỂM HỌC SINH ---")
    print(
        f'{"Mã SV":<5} | {"Tên Học Sinh":<20} | {"Điểm Toán":<5} | {"Điểm Anh":<6} | {" ĐTB":<5}'
    )
    print("-" * 58)
    # dùng for để duyệt qua danh sách học sinh
    for student in book:
        # lấy ra điểm toán
        math_scores = student["info"][0]
        # lấy ra điểm tiếng anh
        english_scores = student["info"][1]
        # tính điểm trùng bình
        avg_scores = (math_scores + english_scores) / 2
        print(
            f"{student['id']:<5} | {student['name']:<20} | {math_scores:<9} | {english_scores:<8} | {avg_scores}"
        )
    print("-" * 58)


# Thêm hồ sơ học sinh mới (Chức năng 2)
def add_student(book):
    # dùng while để cho người dùng nhập đến khi nào đúng thì thôi
    while True:
        # nhập vào mã học sinh mới
        new_id = input("Nhập mã học sinh mới: ").upper().strip()
        # biến cờ để tìm học sinh
        found = False
        # dùng for duyệt qua danh sách để xem mã học sinh đã tồn tại chưa
        for student in book:
            if student["id"] == new_id:
                # nếu tìm thấy thì gán biến found thành True
                found = True
                break
        # nếu tìm thấy
        if found:
            # in ra lỗi
            print(f"Lỗi: Mã học sinh {new_id} đã tồn tại! Vui lòng nhập mã khác.")
        # nếu không tìm thấy thì break khỏi while
        else:
            break
    # nhập vào tên học sinh
    name = input("Nhập tên học sinh: ").strip().title()
    # nhập vào điểm toán
    math_score = float(input("Nhập điểm Toán: "))
    # nhập vào điểm tiếng anh
    english_score = float(input("Nhập điểm Anh: "))
    # tạo điểm số thành tuple
    scores = (math_score, english_score)
    # tạo học sinh mới
    new_student = {"id": new_id, "name": name, "info": scores}
    # thêm học sinh mới vào danh sách
    book.append(new_student)
    # in ra thông báo thành công
    print(f"Thành công: Đã thêm học sinh {new_id} vào hệ thống!")

# cập nhật điểm số (chức năng 3)
def update_scores(book):
    while True:
        # nhập vào mã học sinh cần cập nhật
        update_id = input("Nhập mã học sinh cần cập nhật: ").upper().strip()
        # biến cờ để tìm học sinh
        found = False
        # dùng for duyệt qua danh sách để tìm mã học sinh cần cập nhật
        for student in book:
            if student["id"] == update_id:
                # nếu tìm thấy thì gán biến found thành True
                found = True
                break
        # nếu không tìm thấy
        if found == False:
            print(f"Không tìm thấy mã sinh viên {update_id}. Vui lòng nhập mã khác!")
        # nếu tìm thấy
        else:
            break
    # nhập điểm toán mới
    new_math_score = float(input("Nhập vào điểm Toán mới: "))
    # nhập điểm tiếng anh mới
    new_english_score = float(input("Nhập vào điểm Tiếng Anh mới: "))
    # tạo tuple mới để ghi đè, vì tuple không thể sửa đổi trực tiếp
    student["info"] = (new_math_score, new_english_score)

    print(f"Thành công: Đã cập nhật điểm cho học sinh {update_id}!")

# xóa hồ sơ học sinh(chức năng 4)
def delete_student(book):
    # nhập mã học sinh cần xóa
    student_id = input("Nhập mã học sinh cần xóa: ").upper().strip()
    found = False
    # dùng for duyệt qua danh sách học sinh
    for student in book:
        if student["id"] == student_id:
            found = True
            # dùng remove để xóa học sinh khỏi danh sách
            book.remove(student)
            print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
            return
    if found == False:
        print("Lỗi: Không tìm thấy học sinh!")


while True:
    print("""=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================""")
    choice = input("Chọn chức năng (1-5): ")
    match choice:
        case "1":
            display_grades(grade_book)
        case "2":
            add_student(grade_book)
        case "3":
            update_scores(grade_book)
        case "4":
            delete_student(grade_book)
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ!")

    