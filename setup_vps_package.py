import os
import shutil
import urllib.request
import zipfile
import json

SOURCE_DIR = r"C:\Users\nguye\Downloads\Nhom1_IoT\Nhom1_IoT"
TARGET_DIR = r"C:\Users\nguye\Downloads\Nhom1_IoT\New folder"
VPS_IP = "161.118.246.42"

print(f"Starting VPS package setup in: {TARGET_DIR}")

# 1. Copy folders and files
os.makedirs(TARGET_DIR, exist_ok=True)

# Copy src/
src_source = os.path.join(SOURCE_DIR, "src")
src_target = os.path.join(TARGET_DIR, "src")
if os.path.exists(src_source):
    shutil.copytree(src_source, src_target, dirs_exist_ok=True)
    print("Copied src/ directory.")

# Copy .vscode/
vscode_source = os.path.join(SOURCE_DIR, ".vscode")
vscode_target = os.path.join(TARGET_DIR, ".vscode")
if os.path.exists(vscode_source):
    shutil.copytree(vscode_source, vscode_target, dirs_exist_ok=True)
    print("Copied .vscode/ directory.")

# Copy individual files from SOURCE_DIR
files_to_copy = [
    "diagram.json",
    "wokwi.toml",
    "platformio.ini",
    "node_red_flows.json",
    "README.md",
    "HDCD.md",
    "Nhom1_IoT.slnx",
    ".gitignore",
    "sensor_database.csv",
    "update_presentation.py",
    "reorganize_flows.py"
]

for f in files_to_copy:
    p_src = os.path.join(SOURCE_DIR, f)
    if os.path.exists(p_src):
        shutil.copy2(p_src, os.path.join(TARGET_DIR, f))
        print(f"Copied {f}")

# Also copy flows.json from .node-red if available
nr_flows = r"C:\Users\nguye\.node-red\flows.json"
if os.path.exists(nr_flows):
    shutil.copy2(nr_flows, os.path.join(TARGET_DIR, "flows.json"))
    print("Copied flows.json from .node-red")

# Also copy PowerPoint if available
pptx_src = r"C:\Users\nguye\Downloads\Nhom1_Baocaotiendo.pptx.pptx"
if os.path.exists(pptx_src):
    shutil.copy2(pptx_src, os.path.join(TARGET_DIR, "Nhom1_Baocaotiendo.pptx.pptx"))
    print("Copied Nhom1_Baocaotiendo.pptx.pptx")

# 2. Update src/main.cpp with VPS IP
main_cpp_path = os.path.join(src_target, "main.cpp")
if os.path.exists(main_cpp_path):
    with open(main_cpp_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Replace mqtt_server with VPS IP
    old_ip_line = 'const char* mqtt_server = "192.168.1.76";'
    new_ip_line = f'const char* mqtt_server = "{VPS_IP}"; // IP Public VPS Windows 10 LTSC'
    if old_ip_line in content:
        content = content.replace(old_ip_line, new_ip_line)
        with open(main_cpp_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Updated src/main.cpp with VPS IP: {VPS_IP}")
    else:
        # Search for any mqtt_server assignment
        import re
        content = re.sub(r'const char\* mqtt_server = ".*?";', new_ip_line, content)
        with open(main_cpp_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Updated src/main.cpp with regex VPS IP: {VPS_IP}")

# 3. Create payload_that_5_topic.txt in TARGET_DIR
payload_txt_path = os.path.join(TARGET_DIR, "payload_that_5_topic.txt")
payload_content = f"""================================================================================
BÁO CÁO ĐỒ ÁN IOT - VƯỜN RAU THỦY CANH TỰ ĐỘNG (NHÓM 1)
BẢNG DỮ LIỆU PAYLOAD THỰC TẾ CỦA 5 TOPIC MQTT HỆ THỐNG
================================================================================
Địa chỉ VPS Public: {VPS_IP}
Hệ điều hành VPS: Windows 10 Enterprise LTSC
Hệ thống trung tâm: Node-RED & MQTT Mosquitto Broker (Port 1883)
Reverse Proxy: Caddy Web Server (Port 80)

--------------------------------------------------------------------------------
1. TOPIC: esp32/dht22/temperature  (farm/sensor/temp)
--------------------------------------------------------------------------------
- Hướng truyền: Uplink (ESP32 -> MQTT Broker {VPS_IP}:1883 -> Node-RED)
- Giao thức & Định dạng: MQTT QoS 1, Chuỗi JSON
- Chu kỳ gửi: 2000 ms (2 giây / lần)
[PAYLOAD MẪU THỰC TẾ]:
{{"temperature":26.8}}

--------------------------------------------------------------------------------
2. TOPIC: esp32/ldr/light  (farm/sensor/light)
--------------------------------------------------------------------------------
- Hướng truyền: Uplink (ESP32 -> MQTT Broker {VPS_IP}:1883 -> Node-RED)
- Thuật toán biên: Bộ lọc Moving Average 15 mẫu ADC
[PAYLOAD MẪU THỰC TẾ]:
{{"light_percent":78.45,"light_raw":882,"light_avg":882.40,"light_raw_percent":78.46}}

--------------------------------------------------------------------------------
3. TOPIC: esp32/status  (farm/keep_alive)
--------------------------------------------------------------------------------
- Hướng truyền: Uplink (ESP32 Heartbeat 5s & Broker Last Will LWT)
[PAYLOAD MẪU THỰC TẾ KHI ONLINE]:
{{"status":"online","device":"ESP32_Farm","uptime":360}}
[PAYLOAD MẪU THỰC TẾ KHI OFFLINE - LWT]:
{{"status":"offline","device":"ESP32_Farm"}}

--------------------------------------------------------------------------------
4. TOPIC: esp32/relay/pump  (farm/control/pump)
--------------------------------------------------------------------------------
- Hướng truyền: Downlink (Node-RED Scheduler / Dashboard / Bot -> ESP32)
- Định dạng: Chuỗi văn bản thuần (Plain Text)
[PAYLOAD MẪU THỰC TẾ]:
ON
hoặc
OFF

--------------------------------------------------------------------------------
5. TOPIC: esp32/relay/grow_light  (farm/control/led)
--------------------------------------------------------------------------------
- Hướng truyền: Downlink (Node-RED DLI Engine / Dashboard / Bot -> ESP32)
- Định dạng: Chuỗi văn bản thuần (Plain Text)
[PAYLOAD MẪU THỰC TẾ]:
ON
hoặc
OFF
================================================================================
"""
with open(payload_txt_path, "w", encoding="utf-8") as f:
    f.write(payload_content)
print("Created payload_that_5_topic.txt in TARGET_DIR")

# Also create payload_that_5_topic.txt in SOURCE_DIR for completeness
with open(os.path.join(SOURCE_DIR, "payload_that_5_topic.txt"), "w", encoding="utf-8") as f:
    f.write(payload_content)

# 4. Create Caddyfile
caddyfile_path = os.path.join(TARGET_DIR, "Caddyfile")
caddyfile_content = f"""# ==============================================================================
# CADDY CONFIGURATION FOR IOT SMART FARM (VPS: {VPS_IP})
# ==============================================================================
:80 {{
    # 1. Chuyển hướng trang chủ / vào thẳng Web Dashboard /ui/
    redir / /ui/ 308

    # 2. Reverse proxy toàn bộ lưu lượng web và WebSocket sang Node-RED port 1880
    reverse_proxy localhost:1880 {{
        header_up Host {{host}}
        header_up X-Real-IP {{remote_host}}
        header_up X-Forwarded-For {{remote_host}}
        header_up X-Forwarded-Proto {{scheme}}
    }}
}}
"""
with open(caddyfile_path, "w", encoding="utf-8") as f:
    f.write(caddyfile_content)
print("Created Caddyfile.")

# 5. Download Caddy binary for Windows
caddy_exe_path = os.path.join(TARGET_DIR, "caddy.exe")
if not os.path.exists(caddy_exe_path):
    caddy_zip = os.path.join(TARGET_DIR, "caddy_download.zip")
    url = "https://github.com/caddyserver/caddy/releases/download/v2.8.4/caddy_2.8.4_windows_amd64.zip"
    try:
        print(f"Downloading Caddy from {url}...")
        headers = {'User-Agent': 'Mozilla/5.0'}
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response, open(caddy_zip, 'wb') as out_file:
            shutil.copyfileobj(response, out_file)
        
        with zipfile.ZipFile(caddy_zip, 'r') as zip_ref:
            zip_ref.extract('caddy.exe', TARGET_DIR)
        
        if os.path.exists(caddy_zip):
            os.remove(caddy_zip)
        print("Caddy binary (caddy.exe) downloaded and extracted successfully!")
    except Exception as e:
        print(f"Notice: Caddy download error: {e}. A batch file to download Caddy on VPS will be created.")

# 6. Create Batch Files

# Script 1: 1_CHAY_TAT_CA_START_ALL.bat
bat_start_all = os.path.join(TARGET_DIR, "1_CHAY_TAT_CA_START_ALL.bat")
with open(bat_start_all, "w", encoding="utf-8") as f:
    f.write(f"""@echo off
chcp 65001 >nul
title [NHOM 1 IOT] - KHOI DONG TOAN BO HE THONG TREN VPS {VPS_IP}
cls
echo ==============================================================================
echo       DO AN IOT: VUON RAU THUY CANH THONG MINH - DLI & EDGE DSP
echo                TRIEN KHAI TREN VPS WINDOWS 10 LTSC
echo ==============================================================================
echo.

:: 1. Kiem tra Node.js
where node >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [LOI] Chua tim thay Node.js tren may!
    echo Vui long cai dat Node.js LTS tu https://nodejs.org truoc khi chay.
    pause
    exit /b
)

:: 2. Dong bo file flows.json vao thu muc .node-red cua nguoi dung neu can
if not exist "%USERPROFILE%\\.node-red" mkdir "%USERPROFILE%\\.node-red"
if exist "flows.json" (
    echo [*] Dong bo flows.json sang %USERPROFILE%\\.node-red\\flows.json ...
    copy /Y "flows.json" "%USERPROFILE%\\.node-red\\flows.json" >nul
)

:: 3. Khoi dong Mosquitto MQTT Broker (neu co cai dat)
where mosquitto >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    echo [*] Khoi dong Mosquitto MQTT Broker (Port 1883)...
    start "Mosquitto MQTT Broker" /MIN mosquitto -v -p 1883
) else (
    echo [Chu y] Mosquitto Broker chua cai trong PATH, neu da chay Service thi bo qua.
)

:: 4. Khoi dong Node-RED
echo [*] Khoi dong Node-RED Engine (Port 1880)...
start "Node-RED Server" cmd.exe /k "node-red"

:: 5. Cho 3 giay de Node-RED on dinh
timeout /t 3 /nobreak >nul

:: 6. Khoi dong Caddy Reverse Proxy
if exist "caddy.exe" (
    echo [*] Khoi dong Caddy Reverse Proxy (Port 80 -> 1880)...
    start "Caddy Web Server" cmd.exe /k "caddy.exe run --config Caddyfile"
) else (
    echo [Canh bao] Chua tim thay caddy.exe trong thu muc! Chay file 0_TAI_CADDY_NEU_THIEU.bat de tai ve.
)

echo.
echo ==============================================================================
echo [THANH CONG] DA KHOI DONG TOAN BO DICH VU!
echo.
echo  - IP VPS:                 {VPS_IP}
echo  - Web Dashboard (Caddy):  http://{VPS_IP}/  hoac  http://localhost/
echo  - Flow Editor Node-RED:   http://{VPS_IP}:1880/  hoac  http://localhost:1880/
echo  - MQTT Broker:            {VPS_IP}:1883
echo ==============================================================================
echo.
echo Ban co the mo trinh duyet truy cap ngay: http://localhost/ui
pause
""")
print("Created 1_CHAY_TAT_CA_START_ALL.bat")

# Script 2: 2_CHAY_CADDY_PORT_80.bat
bat_caddy = os.path.join(TARGET_DIR, "2_CHAY_CADDY_PORT_80.bat")
with open(bat_caddy, "w", encoding="utf-8") as f:
    f.write(f"""@echo off
chcp 65001 >nul
title Caddy Reverse Proxy (Port 80 -> Node-RED 1880)
cls
echo [*] Dang khoi dong Caddy Reverse Proxy cho IP {VPS_IP} ...
if exist "caddy.exe" (
    caddy.exe run --config Caddyfile
) else (
    echo [LOI] Chua co caddy.exe. Vui long chay file 0_TAI_CADDY_NEU_THIEU.bat!
    pause
)
""")
print("Created 2_CHAY_CADDY_PORT_80.bat")

# Script 3: 3_CHAY_NODE_RED.bat
bat_nr = os.path.join(TARGET_DIR, "3_CHAY_NODE_RED.bat")
with open(bat_nr, "w", encoding="utf-8") as f:
    f.write(f"""@echo off
chcp 65001 >nul
title Node-RED Server (Port 1880)
cls
if not exist "%USERPROFILE%\\.node-red" mkdir "%USERPROFILE%\\.node-red"
if exist "flows.json" (
    echo [*] Dong bo flows.json moi nhat vao thu muc User...
    copy /Y "flows.json" "%USERPROFILE%\\.node-red\\flows.json" >nul
)
echo [*] Dang khoi dong Node-RED...
node-red
pause
""")
print("Created 3_CHAY_NODE_RED.bat")

# Script 4: 4_MO_FIREWALL_PORT_ADMIN.bat
bat_fw = os.path.join(TARGET_DIR, "4_MO_FIREWALL_PORT_ADMIN.bat")
with open(bat_fw, "w", encoding="utf-8") as f:
    f.write(f"""@echo off
chcp 65001 >nul
title Mo Port Tuong Lua Windows Firewall (Yeu cau Run as Administrator)
cls
echo ==============================================================================
echo      DANG CAU HINH MO PORT INBOUND TREN WINDOWS DEFENDER FIREWALL
echo ==============================================================================
echo.

echo [*] Mo Port 80 (HTTP Caddy Web Server)...
netsh advfirewall firewall add rule name="IoT_Farm_Port_80_HTTP" dir=in action=allow protocol=TCP localport=80

echo [*] Mo Port 1880 (Node-RED Dashboard & Flow Editor)...
netsh advfirewall firewall add rule name="IoT_Farm_Port_1880_NodeRED" dir=in action=allow protocol=TCP localport=1880

echo [*] Mo Port 1883 (Mosquitto MQTT Broker)...
netsh advfirewall firewall add rule name="IoT_Farm_Port_1883_MQTT" dir=in action=allow protocol=TCP localport=1883

echo.
echo [HOAN TAT] Da mo thanh cong Port 80, 1880, 1883!
echo Bay gio ESP32 va dien thoai ngoai Internet da co the ket noi vao VPS {VPS_IP}.
pause
""")
print("Created 4_MO_FIREWALL_PORT_ADMIN.bat")

# Script 5: 5_DUNG_TAT_CA_STOP_ALL.bat
bat_stop = os.path.join(TARGET_DIR, "5_DUNG_TAT_CA_STOP_ALL.bat")
with open(bat_stop, "w", encoding="utf-8") as f:
    f.write(f"""@echo off
chcp 65001 >nul
title [NHOM 1 IOT] - DUNG TAT CA DICH VU
cls
echo [*] Dang dong Caddy Web Server...
taskkill /F /IM caddy.exe >nul 2>nul

echo [*] Dang dong Node-RED...
taskkill /F /IM node.exe >nul 2>nul

echo [*] Dang dong Mosquitto Broker...
taskkill /F /IM mosquitto.exe >nul 2>nul

echo.
echo [DA DUNG] Tat ca dich vu IoT tren VPS da duoc dong an toan!
pause
""")
print("Created 5_DUNG_TAT_CA_STOP_ALL.bat")

# Script 0: 0_TAI_CADDY_NEU_THIEU.bat
bat_dl_caddy = os.path.join(TARGET_DIR, "0_TAI_CADDY_NEU_THIEU.bat")
with open(bat_dl_caddy, "w", encoding="utf-8") as f:
    f.write(f"""@echo off
chcp 65001 >nul
title Tu dong tai Caddy Web Server cho Windows
cls
echo [*] Dang tai caddy.exe tu Github ve thu muc...
powershell -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; $u = 'https://github.com/caddyserver/caddy/releases/download/v2.8.4/caddy_2.8.4_windows_amd64.zip'; Invoke-WebRequest -Uri $u -OutFile 'caddy.zip'; Expand-Archive -Path 'caddy.zip' -DestinationPath . -Force; Remove-Item 'caddy.zip' -Force"
if exist "caddy.exe" (
    echo [THANH CONG] Da co caddy.exe trong thu muc!
) else (
    echo [THAT BAI] Khong the tai tu dong. Vui long tai thu cong tu https://caddyserver.com/download
)
pause
""")
print("Created 0_TAI_CADDY_NEU_THIEU.bat")

# Create detailed Guide: HUONG_DAN_VPS.md
guide_md_path = os.path.join(TARGET_DIR, "HUONG_DAN_TRIEN_KHAI_VPS.md")
with open(guide_md_path, "w", encoding="utf-8") as f:
    f.write(f"""# HƯỚNG DẪN TRIỂN KHAI ĐỒ ÁN IOT LÊN VPS WINDOWS 10 LTSC
**Địa chỉ IP VPS:** `{VPS_IP}`  
**Nhóm thực hiện:** Nhóm 1 - Vườn Rau Thủy Canh Thông Minh  

---

## 📁 1. Cấu Trúc Thư Mục Triển Khai
```text
New folder/
├── 1_CHAY_TAT_CA_START_ALL.bat   <-- [QUAN TRỌNG] Click đúp để khởi động toàn bộ hệ thống
├── 2_CHAY_CADDY_PORT_80.bat      <-- Chạy riêng Caddy Web Server
├── 3_CHAY_NODE_RED.bat           <-- Chạy riêng Node-RED
├── 4_MO_FIREWALL_PORT_ADMIN.bat  <-- Chuột phải chọn "Run as administrator" để mở Port
├── 5_DUNG_TAT_CA_STOP_ALL.bat    <-- Tắt toàn bộ hệ thống
├── 0_TAI_CADDY_NEU_THIEU.bat     <-- Tải caddy.exe nếu chưa có
├── caddy.exe                     <-- File thực thi Caddy Web Server
├── Caddyfile                     <-- Cấu hình reverse-proxy Port 80 -> 1880
├── flows.json                    <-- Toàn bộ 56 node của đồ án (DLI, Hysteresis, Bot)
├── node_red_flows.json           <-- Bản sao dự phòng flows
├── payload_that_5_topic.txt      <-- Bản mẫu payload 5 topic MQTT thực tế
├── Nhom1_Baocaotiendo.pptx.pptx  <-- Slide báo cáo đồ án
├── sensor_database.csv           <-- Cơ sở dữ liệu cảm biến
└── src/
    └── main.cpp                  <-- Mã nguồn ESP32 (Đã trỏ MQTT về {VPS_IP})
```

---

## 🚀 2. Các Bước Vận Hành Trên VPS Windows 10 LTSC

### Bước 1: Chuẩn bị trên VPS
1. **Cài đặt Node.js:** Tải và cài đặt Node.js LTS từ [nodejs.org](https://nodejs.org).
2. **Cài đặt Node-RED & Dashboard:** Mở CMD trên VPS và chạy:
   ```cmd
   npm install -g --unsafe-perm node-red
   npm install -g node-red-dashboard
   ```
3. **Cài đặt Mosquitto Broker:** Tải và cài đặt Mosquitto Windows từ [mosquitto.org](https://mosquitto.org/download/). Trong file `mosquitto.conf`, thêm:
   ```conf
   listener 1883
   allow_anonymous true
   ```

### Bước 2: Mở Port Tường Lửa (Firewall)
* Chuột phải vào file `4_MO_FIREWALL_PORT_ADMIN.bat`, chọn **Run as administrator**.
* Script sẽ tự động mở các Port Inbound:
  - **Port 80 (TCP):** Caddy Web Server (truy cập Dashboard trực tiếp).
  - **Port 1880 (TCP):** Node-RED Engine.
  - **Port 1883 (TCP):** Mosquitto MQTT Broker.
*(Lưu ý: Nếu nhà cung cấp VPS có tường lửa ngoài Web Portal, nhớ mở port 80, 1880, 1883 trên trang quản trị VPS).*

### Bước 3: Khởi động hệ thống
* Click đúp vào file `1_CHAY_TAT_CA_START_ALL.bat`.
* Hệ thống sẽ tự động đồng bộ `flows.json` và bật đồng thời:
  1. MQTT Broker (Port 1883)
  2. Node-RED (Port 1880)
  3. Caddy Reverse Proxy (Port 80)

---

## 🌐 3. Cách Truy Cập Từ Bất Kỳ Thiết Bị Nào (Điện Thoại / Laptop)
* **Truy cập Dashboard trực tiếp:**  
  `http://{VPS_IP}/` hoặc `http://{VPS_IP}/ui`  
  *(Nhờ Caddy, không cần gõ cổng :1880 rườm rà)*
* **Truy cập Flow Editor Node-RED:**  
  `http://{VPS_IP}:1880/`
* **Telegram Bot:**  
  Bot `@vuonrau_nhom1_iot_bot` tự động kết nối qua mạng VPS và sẵn sàng nhận lệnh 24/24.

---

## ⚡ 4. Nạp Code Cho ESP32 / Wokwi
Trong thư mục `src/main.cpp`, dòng cấu hình MQTT đã được trỏ sẵn:
```cpp
const char* mqtt_server = "{VPS_IP}"; // IP VPS Windows 10 LTSC
const int mqtt_port = 1883;
```
ESP32 thật chỉ cần nối WiFi là tự động gửi dữ liệu về VPS. Nếu chạy mô phỏng Wokwi, Wokwi sẽ gửi dữ liệu qua Internet thẳng về VPS.
""")
print("Created HUONG_DAN_TRIEN_KHAI_VPS.md")

print("\nAll setup completed successfully!")
