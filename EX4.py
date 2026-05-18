#phan tich
"""Phân tích Input/Output
Dữ liệu đầu vào (Input): Mặc định hàm input() nhận vào dạng chuỗi (str).

Mã bệnh nhân: Giữ nguyên dạng str.

Nhiệt độ cơ thể: Cần chuyển sang số thực (float).

Nhịp tim: Cần chuyển sang số nguyên (int).

Định dạng đầu ra (Output): In ra màn hình thông tin kèm kiểm tra kiểu dữ liệu (type()) theo đúng mẫu hiển thị trong ảnh.
"""
"""
Giải pháp 1 (Ép kiểu gián tiếp - Dùng biến trung gian): Nhận chuỗi trước, sau đó tạo một biến mới để lưu giá trị đã ép kiểu.

Giải pháp 2 (Ép kiểu trực tiếp - Lồng hàm): Bọc hàm float() và int() ngay bên ngoài hàm input().

"""
patient_id = input("Nhập mã bệnh nhân (Ví dụ: BN999): ").strip()
temperature = float(input("Nhập nhiệt độ cơ thể (Float): "))
heart_rate = int(input("Nhập nhịp tim (Integer): "))

print("\n---- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ----")
print(f"Mã bệnh nhân: {patient_id}")
print(f"Nhiệt độ cơ thể: {temperature} độ C")
print(f" => Kiểu dữ liệu hệ thống ghi nhận: {type(temperature)}")
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print(f" => Kiểu dữ liệu hệ thống ghi nhận: {type(heart_rate)}")
print("-----------------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")