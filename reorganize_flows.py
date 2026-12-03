import json
import sys

# Node coordinate map: node_id -> (x, y)
COORDINATES = {
    # ZONE 1: ESP32 KEEP-ALIVE & WATCHDOG
    "node_mqtt_keepalive": (160, 140),
    "node_trigger_keepalive": (420, 120),
    "node_func_keepalive": (680, 140),
    "ui_keepalive_badge": (960, 140),

    # ZONE 2: TELEMETRY (DHT22 & LDR) + AREA CHART
    "e0b5f9042d4edd1f": (160, 260),  # MQTT In Nhiệt độ
    "909e85b45a85be7a": (420, 260),  # Change Lấy temp
    "bc3da47d772d3288": (680, 260),  # Gauge Nhiệt độ °C

    "5a29f4dca9d5f167": (160, 320),  # MQTT In Độ ẩm
    "d5e922bb07975837": (420, 320),  # Change Lấy hum
    "c5890c745e4d17f1": (680, 320),  # Gauge Độ ẩm %

    "6226a93520e551d7": (160, 380),  # MQTT In Ánh sáng
    "6a7ff65f3101e209": (420, 380),  # Change Lấy light_percent
    "c22e6a7281d04106": (680, 380),  # Gauge Ánh sáng %

    "chart_farm_telemetry": (960, 320), # Biểu đồ Môi Trường Vườn Rau

    # ZONE 3: OVERHEAT ALERTS (TOAST & TELEGRAM)
    "3eb4adae7b935abd": (160, 500),  # Switch > 35°C
    "5ff7a4937fb002a0": (420, 480),  # Change Tạo câu thông báo
    "d58fd76c6d94e15b": (680, 480),  # Delay Giới hạn 5 giây
    "0a4c3aa69f456041": (960, 480),  # UI Toast Cảnh báo nhiệt độ

    "tg_alert_rate_limit": (420, 540), # Delay Rate-limit Telegram 30s
    "tg_alert_func": (680, 540),       # Function Tạo tin nhắn Quá nhiệt
    "tg_http_send": (960, 540),        # HTTP Request Gửi Telegram Alert

    # ZONE 4: REAL-TIME CLOCK & DLI PHOTO-ENGINE
    "ui_rtc_clock": (160, 680),        # UI Đồng Hồ Thời Gian Thực & Múi Giờ
    "node_dli_engine": (420, 680),     # Function Động Cơ DLI & Bù Sáng
    "ui_dli_card": (680, 650),         # UI Template Quang Sinh Học DLI
    "858d3d38d79e4bf1": (680, 710),    # UI Switch Đèn Quang Hợp
    "bc389f479df13ddf": (960, 710),    # MQTT Out Gửi lệnh LED

    # ZONE 5: ADAPTIVE PUMP SCHEDULER
    "pump_ticker_1s": (160, 850),      # Inject Ticker 1s
    "pump_input_hm": (160, 910),       # UI Nhập Giờ và Phút
    "pump_btn_demo": (160, 970),       # UI Nút Demo Bơm 30s
    "pump_sched_engine": (420, 910),   # Function Động cơ Lịch Bơm Thông Minh
    "pump_display_status": (680, 870), # UI Hiển thị Chế độ & Đếm ngược
    "6e7b72059b393a25": (680, 940),    # UI Switch Máy Bơm
    "5167edd21dd1b50d": (960, 940),    # MQTT Out Gửi lệnh Bơm

    # ZONE 6: 2-WAY TELEGRAM BOT
    "tg_poll_inject": (160, 1100),     # Inject Polling Telegram (2s)
    "tg_get_updates_req": (380, 1100), # Function Tạo Request getUpdates
    "tg_http_poll": (600, 1100),       # HTTP Request Gọi Telegram getUpdates
    "tg_process_cmds": (840, 1100),    # Function Xử lý Lệnh Telegram
    "tg_http_reply": (1080, 1100),     # HTTP Request Gửi Trả lời Telegram

    "tg_mqtt_actuators": (160, 1180),  # MQTT In Theo dõi Lệnh Bơm & Đèn
    "tg_func_save_state": (420, 1180), # Function Cập nhật Trạng thái Actuator

    # ZONE 7: DATABASE CSV & REST APIS
    "node_func_collect_db": (160, 1310), # Function Database: Thu thập CSV
    "node_file_db": (450, 1310),         # File Lưu sensor_database.csv
    "node_debug_db": (720, 1310),        # Debug Ghi nhận bản ghi

    "node_http_get_db": (160, 1380),     # HTTP In GET /api/database
    "node_read_file_db": (450, 1380),    # File In Đọc Database File
    "node_resp_db": (720, 1380),         # HTTP Response Xuất CSV Database

    "q5_http_in": (160, 1450),           # HTTP In /api/environment
    "q5_http_resp": (450, 1450),         # HTTP Response 200 OK
    "q5_debug": (720, 1450),             # Debug API Môi Trường

    # ZONE 8: DASHBOARD GLOBAL CSS
    "cc5232299949a4d2": (160, 1570),    # UI Template Global CSS
}

# 8 Section Comment Nodes
COMMENT_NODES = [
    {
        "id": "cmt_zone_1",
        "type": "comment",
        "z": "5c5eb8737ea4ad75",
        "name": "📡 1. KẾT NỐI VÀ THEO DÕI TRẠNG THÁI ESP32 (WATCHDOG & UPTIME)",
        "info": "Theo dõi esp32/status, giám sát Uptime và tự động kích hoạt Watchdog 12s khi ESP32 ngoại tuyến.",
        "x": 300,
        "y": 80,
        "wires": []
    },
    {
        "id": "cmt_zone_2",
        "type": "comment",
        "z": "5c5eb8737ea4ad75",
        "name": "🌡️ 2. THU THẬP DỮ LIỆU CẢM BIẾN MÔI TRƯỜNG & BIỂU ĐỒ REALTIME",
        "info": "Nhận dữ liệu Nhiệt độ, Độ ẩm, Ánh sáng (đã qua lọc số 15 mẫu); hiển thị đồng hồ Gauge và Area Chart toàn dải.",
        "x": 300,
        "y": 210,
        "wires": []
    },
    {
        "id": "cmt_zone_3",
        "type": "comment",
        "z": "5c5eb8737ea4ad75",
        "name": "🚨 3. HỆ THỐNG CẢNH BÁO QUÁ NHIỆT (UI TOAST & TELEGRAM NOTIFICATION)",
        "info": "Phát hiện nhiệt độ bất thường, gửi cảnh báo Toast lên Dashboard và đẩy tin nhắn khẩn cấp qua Telegram Bot.",
        "x": 300,
        "y": 440,
        "wires": []
    },
    {
        "id": "cmt_zone_4",
        "type": "comment",
        "z": "5c5eb8737ea4ad75",
        "name": "☀️ 4. ĐỒNG HỒ THỜI GIAN THỰC & ĐỘNG CƠ DLI QUANG SINH HỌC (ĐÈN GROW)",
        "info": "Quản lý múi giờ RTC, bộ chỉnh giờ linh hoạt; tích lũy Daily Light Integral 15.0 mol/m² và tự động kiểm toán bù sáng lúc 17h00.",
        "x": 300,
        "y": 610,
        "wires": []
    },
    {
        "id": "cmt_zone_5",
        "type": "comment",
        "z": "5c5eb8737ea4ad75",
        "name": "💧 5. ĐỘNG CƠ LẬP LỊCH BƠM THÍCH ỨNG (NGÀY/ĐÊM & GHI ĐÈ KHẨN CẤP)",
        "info": "Chu kỳ bơm 15p/15p ban ngày, giãn x1.5 ban đêm, nút Demo 30s và cơ chế ghi đè sục oxy làm mát khi nhiệt độ > 32°C.",
        "x": 300,
        "y": 790,
        "wires": []
    },
    {
        "id": "cmt_zone_6",
        "type": "comment",
        "z": "5c5eb8737ea4ad75",
        "name": "🤖 6. TRỢ LÝ GIÁM SÁT & ĐIỀU KHIỂN 2 CHIỀU QUA TELEGRAM BOT",
        "info": "Polling Telegram 2s, xử lý lệnh /status, /dli, /bat_bom, /tat_bom, /bat_den, /tat_den, /set_gio và cập nhật trạng thái thiết bị.",
        "x": 300,
        "y": 1040,
        "wires": []
    },
    {
        "id": "cmt_zone_7",
        "type": "comment",
        "z": "5c5eb8737ea4ad75",
        "name": "💾 7. LƯU TRỮ LỊCH SỬ DỮ LIỆU SENSOR (CSV) & REST API GIAO TIẾP",
        "info": "Tự động ghi lịch sử sensor vào file CSV, cung cấp endpoint GET /api/database và REST API /api/environment.",
        "x": 300,
        "y": 1250,
        "wires": []
    },
    {
        "id": "cmt_zone_8",
        "type": "comment",
        "z": "5c5eb8737ea4ad75",
        "name": "🎨 8. TÙY BIẾN GIAO DIỆN DASHBOARD (CSS & THEME TỐI ƯU GỌN GÀNG)",
        "info": "CSS tùy biến thẻ card, màu sắc gradient, tối ưu chiều cao giao diện điều khiển giúp hiển thị cân đối hoàn hảo.",
        "x": 300,
        "y": 1510,
        "wires": []
    }
]

def reorganize():
    with open(r'C:\Users\nguye\.node-red\flows.json', 'r', encoding='utf-8') as f:
        flows = json.load(f)

    # 1. Remove any old comment nodes if previously added
    existing_comment_ids = {c["id"] for c in COMMENT_NODES}
    flows = [n for n in flows if n.get("id") not in existing_comment_ids]

    # 2. Update coordinates and UI widget settings
    updated_count = 0
    for node in flows:
        nid = node.get("id")
        if nid in COORDINATES:
            x, y = COORDINATES[nid]
            node["x"] = x
            node["y"] = y
            updated_count += 1
            
        # UI optimization: Make Đèn and Bơm switches sit side-by-side (width=5 each)
        if nid == "858d3d38d79e4bf1": # Đèn Quang Hợp
            node["width"] = 5
            node["height"] = 1
        elif nid == "6e7b72059b393a25": # Máy Bơm
            node["width"] = 5
            node["height"] = 1

    # 3. Add comment nodes to flows
    flows.extend(COMMENT_NODES)

    # 4. Save to both C:\Users\nguye\.node-red\flows.json and node_red_flows.json
    with open(r'C:\Users\nguye\.node-red\flows.json', 'w', encoding='utf-8') as f:
        json.dump(flows, f, indent=2, ensure_ascii=False)
        
    with open(r'node_red_flows.json', 'w', encoding='utf-8') as f:
        json.dump(flows, f, indent=2, ensure_ascii=False)

    print(f"Successfully reorganized {updated_count} nodes and added {len(COMMENT_NODES)} section comment headers!")

if __name__ == "__main__":
    reorganize()

