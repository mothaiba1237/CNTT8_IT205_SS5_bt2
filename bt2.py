# PHÂN TÍCH LỖI

# total_students không được reset khi sang chi nhánh mới
# nên dữ liệu bị cộng dồn giữa các chi nhánh.
# CN1 = 83
# CN2 = 83 + 60 = 143
# CN3 = 143 + 97 = 240
# Cách sửa:
# Reset total_students = 0 trong mỗi chi nhánh.


# SỬA LỖI

branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):

    total_students = 0

    for classroom in range(1, class_count + 1):

        student_count = int(
            input(f"Nhập số học viên lớp {classroom}: ")
        )

        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")