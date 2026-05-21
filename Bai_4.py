branch_count = int(input("Nhập số lượng chi nhánh: "))

if branch_count < 0:
    print("Dữ liệu vào không hợp lệ.")
else:
    for i in range(branch_count):
        print("Chi nhánh", i + 1)
        for j in range(2):
            while True:
                students = int(input(f"Nhập số học viên đi học của lớp {j + 1}: "))
                if students < 0:
                    print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                else:
                    break

            if students == 0:
                print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
                continue
            elif students > 20:
                print(f"Chi nhánh {i + 1} - Lớp {j + 1}: Lớp học ổn định.")
            else:
                print(
                    f"Chi nhánh {i + 1} - Lớp {j + 1}: Lớp cần được nhắc nhở theo dõi"
                )
        print()

# Input: Số lượng chi nhánh cần kiểm tra
# Output: Đánh giá từng lợp của từng chi nhánh.

# Dùng vòng for để duyệt qua từng chi nhánh. Bên trong sẽ có vòng for nữa do mỗi chi nhánh có
# 2 lớp
# Ngoài ra trong inner loop sẽ có thêm vòng while để kiểm tra người dùng có nhập đúng dữ liệu
# số học viên không

# 1. Dùng if kiểm tra số chi nhánh có được nhập chính xác không (nếu không dừng chương trình)
# 2. Nếu đúng chương trình sẽ chạy đến outer loop để duyệt theo từng chi nhánh.
# 3. Ở mỗi vòng lặp sẽ chạy inner loop. Trong đó sẽ có vòng while để kiểm tra có nhập đúng
# số lượng học viên không. Và các điều kiện khác cần kiểm tra.
# 4. Khi tất cả thỏa mãn sẽ in đánh giá hay bỏ qua lớp đó dựa trên số học viên đi học
