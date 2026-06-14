import datetime
from math import *
import os

shipments = [
    {"id": "TRK-001","from_lat": 21.0285,"from_lon": 105.8542,"to_lat": 10.8231,"to_lon": 106.6297,"depart": "2026-06-10 08:00:00","deadline": "2026-06-11 12:00:00",},
    {"id": "TRK-002","from_lat": 21.0285,"from_lon": 105.8542,"to_lat": 16.0544,"to_lon": 108.2022,"depart": "2026-06-10 09:30:00","deadline": "2026-06-10 15:00:00",},
]

print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")

os.makedirs("logs", exist_ok=True)
print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")
print("-" * 75)

for s in shipments:
    x = s["to_lat"] - s["from_lat"]
    y = s["to_lon"] - s["from_lon"]
    d = sqrt(x**2 + y**2) * 111

    hours_needed = d / 60
    dep_time = datetime.datetime.strptime(s["depart"], "%Y-%m-%d %H:%M:%S")
    deadline_time = datetime.datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")

    eta = dep_time + datetime.timedelta(hours=hours_needed)

    eta_str = eta.strftime("%Y-%m-%d %H:%M:%S")

    if eta > deadline_time:
        deadline_clock = deadline_time.strftime("%H:%M:%S")
        status = f"🔴 CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline_clock})"
    else:
        status = "🟢 AN TOÀN (Kịp tiến độ trước deadline)"

    print(f"[{'CHUYẾN XE ' + s['id']}]")
    print(f" + Khoảng cách vận chuyển: {d:.2f} km")
    print(f" + Thời gian khởi hành: {s['depart']}")
    print(f" + Dự kiến cập bến (ETA): {eta_str}")
    print(f" + Trạng thái: {status}\n")

print("========================================================")