# Phân tích lỗi:
# - total_points khai báo ngoài hàm nên là biến global
# - Python thấy có phép gán nên coi total_points trong hàm là biến local
# - Biến local chưa có giá trị nên gây UnboundLocalError
# - Nếu chỉ print(total_points) thì không lỗi
# - Có thể dùng global total_points để sửa
# - Clean code hơn là dùng tham số và return

total_points = 100

def add_reward_points(current_points, points_earned):
    total = current_points + points_earned
    return total

total_points = add_reward_points(total_points, 50)

print("Đã cộng thêm 50 điểm.")
print("Tổng điểm hiện tại của khách hàng:", total_points)