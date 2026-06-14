"""
Phân tích giải pháp (Bản thô sơ):
- Chỗ đếm nước khoáng dùng passengers / 10 rồi nhét vào math.ceil() để làm tròn lên luôn cho đúng luật.
- Giờ hạ cánh ETA thì dùng strptime() đổi chuỗi depart_time sang kiểu datetime rồi cộng với timedelta(minutes=duration_min).
- Chỗ tạo thư mục aviation_logs phải chạy lệnh os.path.exists() kiểm tra trước, nếu có rồi thì bỏ qua không tạo nữa để tránh văng lỗi FileExistsError làm sập app.
- Sửa lại đống biến viết tắt lôm côm trong đề bài thành tiếng Anh chuẩn dễ hiểu: flight_list, flight, current_id, etc.
"""

import math
import os
import datetime

flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120}, 
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}   
]

def check_duplicate_id(flight_id, flight_list):
    clean_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight["flight_id"] == clean_id:
            return True
    return False

def display_logistics(flight_list):
    if len(flight_list) == 0:
        print("Hiện tại không có chuyến bay nào trong hệ thống.")
        return
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for index, flight in enumerate(flight_list):
        water_boxes = math.ceil(flight["passengers"] / 10)
        print(f"{index + 1}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | Số khách: {flight['passengers']} | Dự phòng: {water_boxes} thùng nước.")

def add_new_flight(flight_list):
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    flight_id = input("Nhập mã chuyến bay: ").strip().upper()
    if flight_id == "":
        print("Lỗi: Mã chuyến bay không được để trống!")
        return
        
    if check_duplicate_id(flight_id, flight_list):
        print(f"Lỗi: Mã chuyến bay {flight_id} đã tồn tại trong hệ thống!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
        if passengers < 0:
            print("Lỗi: Số lượng hành khách không được là số âm!")
            return
            
        depart_time_str = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ").strip()
        datetime.datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
        
        duration_min = int(input("Nhập số phút bay: "))
        if duration_min <= 0:
            print("Lỗi: Số phút bay phải lớn hơn 0!")
            return
            
    except ValueError:
        print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS hoặc kiểm tra lại kiểu số số khách/phút bay!")
        return

    new_flight = {
        "flight_id": flight_id,
        "passengers": passengers,
        "depart_time": depart_time_str,
        "duration_min": duration_min
    }
    flight_list.append(new_flight)
    print(f">> Thêm chuyến bay {flight_id} thành công!")

def calculate_flight_eta(flight_list):
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    search_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    
    target_flight = None
    for flight in flight_list:
        if flight["flight_id"] == search_id:
            target_flight = flight
            break
            
    if target_flight is None:
        print(f"Lỗi: Không tìm thấy chuyến bay mang mã {search_id}!")
        return

    depart_time = datetime.datetime.strptime(target_flight["depart_time"], "%Y-%m-%d %H:%M:%S")
    eta_time = depart_time + datetime.timedelta(minutes=target_flight["duration_min"])
    
    print(f"-> Chuyến bay {search_id} cất cánh lúc: {target_flight['depart_time']}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_time.strftime('%Y-%m-%d %H:%M:%S')}")

def initialize_log_directory():
    print("\n----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    if not os.path.exists("aviation_logs"):
        print("[SYSTEM] Thư mục 'aviation_logs' chưa tồn tại. Đang tiến hành khởi tạo...")
        os.mkdir("aviation_logs")
        print("[SYSTEM] Tạo thư mục thành công!")
    else:
        print("Thư mục đã tồn tại, bỏ qua bước khởi tạo")

while True:
    print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
    print("1. Hiển thị lịch trình và Thống kê hậu cần")
    print("2. Tiếp nhận chuyến bay mới")
    print("3. Tính thời gian hạ cánh dự kiến (ETA)")
    print("4. Khởi tạo thư mục lưu trữ log hệ thống")
    print("5. Thoát chương trình")
    
    try:
        choice = input("Nhập lựa chọn của bạn: ").strip()
        if choice == "":
            print("Vui lòng chọn một số từ 1 đến 5!")
            continue
            
        match choice:
            case "1":
                display_logistics(flights)
            case "2":
                add_new_flight(flights)
            case "3":
                calculate_flight_eta(flights)
            case "4":
                initialize_log_directory()
            case "5":
                print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn lại số từ 1 đến 5.")
    except Exception:
        print("Hệ thống gặp lỗi không xác định, vui lòng thao tác lại!")