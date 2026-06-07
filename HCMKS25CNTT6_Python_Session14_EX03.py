#  Phân tích Input/Output các hàm
# display_students(student_list)	Input(List học viên)   Output(Không trả về)
# validate_score(score_input)	Input(Chuỗi điểm nhập vào)	Output(True hoặc False)
# find_student_by_id(student_list, student_id)	Input(Danh sách + mã học viên)	 Output(Dictionary học viên hoặc None)
# add_student(student_list)	 Input(Danh sách học viên)	 Output(Không trả về)
# update_score(student_list)	Inout(Danh sách học viên)	Output(Không trả về)
# get_rank(average_score)	Input(Điểm trung bình)	 Output(Chuỗi xếp loại)
# evaluate_students(student_list)	Input(Danh sách học viên)	Output(Không trả về)
# display_menu() Input(Không)     Output(Không trả về)

# Vì sao nên tách thành nhiều hàm?
# Dễ đọc và dễ bảo trì
# Dễ tìm và sửa lỗi
# Tái sử dụng được code
# Tránh lặp code
# Mỗi hàm chỉ thực hiện một nhiệm vụ duy nhất


# Source Code

students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]
for std in students:
    std["average_score"] = 0

def show_std():
    if len(students) == 0:
        print ("Danh sách rỗng!")
    else:
        print ("DANH SÁCH HỌC VIÊN")
        for i, std in enumerate (students, start=1):
            print (f"{i}. Mã: {std['student_id']} | Tên: {std['name']} | Toán: {std['math_score']} | Anh: {std["english_score"]}")


def check_space(prompt):
    while True:
        value = input(prompt).strip()
        if len(value) == 0:
            print ("Không được để trống. Vui lòng nhập lại.")
        else:
            return value


def change_into_float(prompt):
    while True:
        value = check_space(prompt)
        if value.replace('.', '', 1).isdigit() == True:
            value = float(value)
            if value > 0.0 and value < 10.0:
                return value
            else:
                print ("Chỉ được nhập từ 0 đến 10")
        else:
            print ("Điểm không hợp lệ!")
            

def add_std():
    list_id = []
    for std in students:
        take_id = std['student_id']
        list_id.append(take_id)
    
    while True:
        new_id = check_space("Nhập id học viên mới: ")
        if new_id.strip().upper() in list_id:
            print ("Mã học viên đã tồn tại. Vui lòng nhập lại.")
        else:
            break

    name_std = check_space("Nhập tên học viên mới: ")

    ma_score = change_into_float("Nhập điểm Toán: ")
    eng_score = change_into_float("Nhập điểm Tiếng Anh: ")
        
    new_std = {
        "student_id": new_id.strip().upper(),
        "name": name_std.strip().title(),
        "math_score": ma_score,
        "english_score": eng_score
    }
    students.append(new_std)
    print ("Thêm học viên thành công!")


def find_std_by_id():
    position_update = None
    id_find = check_space("Nhập id để tìm: ")
    for i, std in enumerate (students):
        if id_find.strip().upper() == std['student_id']:
            position_update = i
            return position_update

def update_score():
    if len(students) == 0:
        print ("Danh sách rỗng!")
    else:
        position_after_check = find_std_by_id()
        if position_after_check == None:
            print ("Không tìm thấy mã học viên!")
        else:
            students[position_after_check]['math_score'] = change_into_float("Nhập điểm Toán mới: ")
            students[position_after_check]['english_score'] = change_into_float("Nhập điểm Tiếng Anh mới: ")
            print ("Cập nhật thành công!")


def get_rank():
    for std in students:
        average = (std['math_score'] + std['english_score']) / 2
        std['average_score'] = average

def evaluate_std():
    get_rank()
    if len(students) == 0:
        print ("Danh sách rỗng!")
    else:
        print ("DANH SÁCH HỌC VIÊN")
        for i, std in enumerate (students, start=1):
            if std['average_score'] >= 8.0:
                rank = "Giỏi"
            elif std['average_score'] >= 6.5 and std['average_score'] < 8.0:
                rank = "Khá"
            elif std['average_score'] >= 5.0 and std['average_score'] < 6.5:
                rank = "Trung bình"
            else:
                rank = "Yếu"
            print (f"{i}. Mã: {std['student_id']} | Tên: {std['name']} | Toán: {std['math_score']} | Anh: {std["english_score"]} | Xếp loại: {rank}")


def main ():
    while True:
        print ("""
            ===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
        1. Hiển thị danh sách học viên
        2. Thêm học viên mới
        3. Cập nhật điểm thi theo mã học viên
        4. Đánh giá học lực của toàn bộ học viên
        5. Thoát chương trình""")
    
        choice = input("Nhập lựa chọn: ")
        match choice:
            case "1":
                show_std()

            case "2":
                add_std()

            case "3":
                update_score()

            case "4":
                evaluate_std()

            case "5":
                print ("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print ("Lựa chọn không hợp lệ!")

main()
