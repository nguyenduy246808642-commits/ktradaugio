student_list = [
    {
    "id": 'SV001',
    "name": 'Nguyen Van A',
    "math_score": 8.5,
    "physic_score": 7.0,
    "chemistry_score": 9.0,
    "avg_score":8.17,
    "rank":"Giỏi"
    }
]

def display_list():
    if not student_list:
        print("Danh sách hiện tại đang rỗng")
    else:
        print("------------------------------ Danh sách sinh viên hiện tại ------------------------------")
        print(f"{'STT':<5} | {'Mã SV':<10} | {'Họ và tên':<20} | {'Toán':<6} | {'Lý':<6} | {'Hóa':<6} | {'TB':<6} | {'Xếp loại':<10}")
        print("-"*90)
        for index, value in enumerate(student_list):
            print(
                f"{index + 1:<5} | "
                f"{value['id']:<10} | "
                f"{value['name']:<20} | "
                f"{value['math_score']:<6} | "
                f"{value['physic_score']:<6} | "
                f"{value['chemistry_score']:<6} | "
                f"{value['avg_score']:<6.2f} | "
                f"{value['rank']:<10}"
            )

def check_score(score):
    return 0 < score <=10

def caculate_avg(math_sc, physic_sc, chemistry_sc):
    return (math_sc + physic_sc + chemistry_sc)/3

def get_rank(avg_score):
    if avg_score >= 8 and avg_score <= 10:
        return "Giỏi" 
    elif avg_score >=7 and avg_score <= 8:
        return "Khá"
    elif avg_score >= 5 and avg_score <=7:
        return "Trung bình"
    else:
        return "Yếu"

def input_score(subject_name):
    while True:
        try:
            score = float(input(f"Nhập điểm môn {subject_name}: "))
            if check_score(score):
                return score
            print("Điểm phải làm trong khoảng từ 0 - 10")
        except:
            print("Vui lòng nhập đúng điểm hợp lệ!")


def add_student():
    while True:
        add = input("Nhập mã sinh viên muốn thêm: ").strip().upper()
        check = False
        for student in student_list:
            if add == student['id']:
                check = True
                break
        if check:
            print("Id đã tồn tại")
        else:
            break
        
    add_name = input("Nhập tên sinh viên: ").upper().strip()

    math_sc = input_score("Toán")
    physic_sc = input_score("Lý")
    chemistry_sc = input_score("Hóa")

    avg_score = caculate_avg(math_sc, physic_sc, chemistry_sc)
    rank = get_rank(avg_score)

    student = {
        "id": add,
        "name": add_name,
        "math_score": math_sc,
        "physic_score": physic_sc,
        "chemistry_score": chemistry_sc,
        "avg_score": avg_score,
        "rank": rank
    }
    student_list.append(student)

    print("Thêm sinh viên thành công!")

def new_input_score(subject_name_new):
    while True:
        try:
            new_score = float(input(f"Nhập điểm mới môn {subject_name_new}: "))
            if check_score(new_score):
                return new_score
            print("Điểm phải nằm trong khoảng từ 0- 10")
        except:
            print("Vui lòng nhập đúng điểm hợp lệ")

    
def update_student():
    input_id_update = input("Nhập mã sinh viên muốn cập nhật: ").strip().upper()

    for student in student_list:
        if input_id_update == student['id']:

            new_score_math = new_input_score("Toán")
            new_score_physic = new_input_score("Lý")
            new_score_chemistry = new_input_score("Hóa")

            avg_new_score = caculate_avg(
                new_score_math,
                new_score_physic,
                new_score_chemistry
            )

            new_rank = get_rank(avg_new_score)

            student["math_score"] = new_score_math
            student["physic_score"] = new_score_physic
            student["chemistry_score"] = new_score_chemistry
            student["avg_score"] = round(avg_new_score, 2)
            student["rank"] = new_rank

            print("Đã cập nhật điểm số sinh viên thành công")
            return

    print("Không tìm thấy mã sinh viên")

def delete_student():
    id_delete = input("Nhập mã sinh viên muốn xóa: ").upper().strip()
    check = False
    while True:
        for i in student_list:
            if id_delete == i['id']:
                check = True
                break
        if check == True:
            student_list.remove(i)
            print("Đã xóa thành công")
            break
        else:
            print("Không tìm thấy sinh viên cần xóa")
            break

def main():
    while True:
        print("\n--- HỆ THỐNG QUẢN LÝ SINH VIÊN ---")
        print("1. Hiển Thị sinh viên: ")
        print("2. Tiếp nhận sinh viên")
        print("3. Cập nhật kết quả học tập")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Thống kê điểm")
        print("7. Phân loại học lực")
        print("8. Thoát")

        choice = input("Nhập lựa chọn: ")

        match choice:
            case '1':
                display_list()
            case '2':
                add_student()
            case '3':
                update_student()
            case '4':
                delete_student()
            case '8':
                break

main()