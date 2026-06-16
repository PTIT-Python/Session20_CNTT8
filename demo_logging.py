import logging

logging.basicConfig(
    filename='output.log',       # Lưu log vào file tên là 'my_app.log'
    filemode='a',                # 'a' (append): Ghi tiếp vào cuối file. Dùng 'w' nếu muốn ghi đè từ đầu.
    level=logging.DEBUG,         # Ghi nhận TẤT CẢ các log từ DEBUG trở lên
    format='', # Định dạng nội dung
    datefmt='%Y-%m-%d %H:%M:%S',  # Định dạng thời gian
    encoding="utf-8"
)

user_balance = 0

user_input = int(input("Nhập vào số tiền: "))

user_balance += user_input

print(f"Đã nạp thành công {user_input} VNĐ")

logging.warning(f"✅ Đã nạp thành công {user_input} VNĐ")
