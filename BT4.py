# 1. Phân tích Input / Output
# Input

# Người dùng nhập:

# Số lượng chi nhánh
# Kiểu dữ liệu: int
# Điều kiện: > 0
# Số học viên đi học của từng lớp
# Mỗi chi nhánh có 2 lớp học
# Kiểu dữ liệu: int
# Điều kiện:
# < 0 → không hợp lệ, phải nhập lại
# = 0 → lớp vắng toàn bộ, bỏ qua đánh giá
# > 0 → đánh giá trạng thái lớp
# Output

# Hệ thống hiển thị:

# Thông báo lỗi khi nhập số âm
# Số học viên không hợp lệ. Vui lòng nhập lại.
# Thông báo lớp vắng toàn bộ
# Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.
# Trạng thái lớp học
# Nếu số học viên đi học >= 20
# Lớp học ổn định
# Nếu số học viên đi học < 20
# Lớp cần được nhắc nhở theo dõi

# Ví dụ:

# Chi nhánh 1 - Lớp 1: Lớp học ổn định
# Chi nhánh 1 - Lớp 2: Lớp cần được nhắc nhở theo dõi
# 2. Đề xuất giải pháp
# Ý tưởng xử lý
# Bước 1: Nhập số lượng chi nhánh.
# Bước 2: Dùng vòng lặp for để duyệt từng chi nhánh.
# Bước 3: Vì mỗi chi nhánh luôn có 2 lớp, dùng vòng lặp for lồng nhau để duyệt lớp.

# Trong mỗi lớp:

# Dùng vòng lặp while True để ép nhập lại nếu dữ liệu âm.
# Nếu số học viên < 0
# Hiển thị lỗi
# Nhập lại
# Nếu số học viên = 0
# In thông báo lớp vắng
# break khỏi vòng nhập lại
# Nếu số học viên > 0
# Đánh giá trạng thái lớp:
# >= 20 → ổn định
# < 20 → cần theo dõi
# In kết quả
# break
room_count = int(input("Nhập số lượng phòng học: "))

if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
    print("Chương trình kết thúc")
    
else:

    for room_index in range(1, room_count + 1):

        print(f"\n--- Phòng học {room_index} ---")
        row_count = int(input("Nhập số hàng ghế: "))

        seat_count = int(input("Nhập số ghế trên mỗi hàng: "))

        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        print("Sơ đồ chỗ ngồi:")

        for _ in range(row_count):
            print("*" * seat_count)