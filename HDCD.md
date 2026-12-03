# 🛠️ HƯỚNG DẪN CÀI ĐẶT & VẬN HÀNH HỆ THỐNG (HDCD)
> **Dự án:** Hệ thống Giám sát & Điều khiển Vườn rau Thủy canh Thông minh  
> **Tài liệu:** Dành cho thành viên nhóm cài đặt môi trường từ con số 0 trên máy tính cá nhân.

---

## MỤC LỤC
1. [Yêu Cầu Phần Mềm Cần Chuẩn Bị](#1-yêu-cầu-phần-mềm-cần-chuẩn-bị)
2. [Chi Tiết Cài Đặt Từng Thành Phần](#2-chi-tiết-cài-đặt-từng-thành-phần)
3. [Thiết Lập Dự Án & Đồng Bộ IP Mạng](#3-thiết-lập-dự-án--đồng-bộ-ip-mạng)
4. [Quy Trình 4 Bước Khởi Chạy Toàn Bộ Hệ Thống](#4-quy-trình-4-bước-khởi-chạy-toàn-bộ-hệ-thống)
5. [Kịch Bản Thao Tác Demo Nghiệm Thu](#5-kịch-bản-thao-tác-demo-nghiệm-thu)
6. [Bảng Tra Cứu & Xử Lý Lỗi (Troubleshooting)](#6-bảng-tra-cứu--xử-lý-lỗi-troubleshooting)

---

## 1. YÊU CẦU PHẦN MỀM CẦN CHUẨN BỊ

Trước khi bắt đầu, hãy tải và cài đặt sẵn các phần mềm sau:

| STT | Phần mềm / Công cụ | Phiên bản khuyến nghị | Mục đích sử dụng | Link tải |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Visual Studio Code** | Mới nhất | Trình soạn thảo mã nguồn | [code.visualstudio.com](https://code.visualstudio.com/) |
| **2** | **Node.js** | LTS (v18 trở lên) | Môi trường chạy Node-RED | [nodejs.org](https://nodejs.org/) |
| **3** | **Mosquitto MQTT Broker** | Bản cho Windows 64-bit | Trạm trung chuyển bản tin MQTT | [mosquitto.org/download](https://mosquitto.org/download/) |

---

## 2. CHI TIẾT CÀI ĐẶT TỪNG THÀNH PHẦN

### Bước 2.1: Cài đặt Extensions trên VS Code
Mở phần mềm VS Code, nhấn tổ hợp phím `Ctrl + Shift + X` (mục Extensions) và tìm cài đặt 2 extension sau:
1. **PlatformIO IDE**: Dùng để quản lý thư viện và biên dịch mã C++ cho ESP32.
2. **Wokwi Simulator**: Dùng để mô phỏng mạch điện ảo.

---

### Bước 2.2: Cài đặt & Kích hoạt Mosquitto MQTT Broker
1. Chạy file cài đặt Mosquitto vừa tải (nhấn Next cho đến khi hoàn tất, cài vào thư mục mặc định `C:\Program Files\mosquitto`).
2. Mở hộp thoại `Run` (phím `Windows + R`), gõ `services.msc` rồi nhấn Enter.
3. Tìm đến dòng có tên **Mosquitto Broker**, kiểm tra cột **Status**:
   * Nếu đang là **Running**: Broker đã sẵn sàng.
   * Nếu chưa: Nhấp chuột phải chọn **Start**.

---

### Bước 2.3: Cài đặt Node-RED & Gói Dashboard
1. Nhấn phím Windows, gõ **`cmd`** để mở Command Prompt (bảng đen).
2. Dán lệnh sau vào CMD rồi nhấn Enter để cài Node-RED:
   ```bash
   npm install -g --unsafe-perm node-red
   ```
3. Sau khi cài xong, dán tiếp lệnh sau để cài gói giao diện Web Dashboard:
   ```bash
   npm install -g node-red-dashboard
   ```

---

## 3. THIẾT LẬP DỰ ÁN & ĐỒNG BỘ IP MẠNG

### Bước 3.1: Mở thư mục dự án trên VS Code
1. Khởi động VS Code ➔ Chọn `File` ➔ `Open Folder...` ➔ Chọn thư mục `Nhom1_IoT`.
2. Đợi khoảng 1-2 phút ở lần đầu tiên để PlatformIO tự động tải các thư viện C++ khai báo trong `platformio.ini` (`PubSubClient`, `DHT sensor library`, `ArduinoJson`).

### Bước 3.2: Đồng bộ địa chỉ IP máy tính với Mạch mô phỏng
Vì mạch Wokwi chạy độc lập, nó cần địa chỉ IP LAN thực tế của máy tính để trỏ về máy chủ MQTT Mosquitto:
1. Mở CMD trên máy tính, gõ:
   ```bash
   ipconfig
   ```
2. Tìm dòng **IPv4 Address** của mạng Wi-Fi bạn đang kết nối (Ví dụ: `172.20.10.7` hoặc `192.168.x.x`).
3. Mở file `src/main.cpp` trong VS Code, kiểm tra dòng 16:
   ```cpp
   const char* mqtt_server = "172.20.10.7"; // Thay bằng IP thực tế bạn vừa xem
   ```
4. Lưu file lại (`Ctrl + S`), sau đó nhấn nút **Build (dấu tích ✓)** ở thanh công cụ PlatformIO dưới đáy màn hình VS Code để biên dịch lại mã nguồn.

### Bước 3.3: Nạp luồng vào Node-RED (Chỉ cần làm lần đầu)
1. Mở CMD, gõ `node-red` rồi nhấn Enter.
2. Mở trình duyệt Web, vào địa chỉ: `http://localhost:1880`.
3. Bấm vào biểu tượng **Menu 3 dấu gạch ngang** ở góc trên cùng bên phải ➔ Chọn **Import**.
4. Mở file `node_red_flows.json` trong thư mục dự án, copy toàn bộ nội dung dán vào khung Import ➔ Chọn **Import** ➔ Bấm nút màu đỏ **Deploy**.
   * *(Lưu ý khi tải từ GitHub: trước khi Import hoặc ngay trong Node-RED sau khi Import, hãy thay `YOUR_TELEGRAM_BOT_TOKEN` và `YOUR_TELEGRAM_CHAT_ID` bằng Token & Chat ID Telegram Bot của bạn nếu muốn dùng tính năng cảnh báo/điều khiển qua Telegram).*

---

## 4. QUY TRÌNH 4 BƯỚC KHỞI CHẠY TOÀN BỘ HỆ THỐNG

Mỗi khi bật máy tính lên để làm việc hoặc chuẩn bị demo, hãy thực hiện đúng 4 bước sau (chỉ mất 1 phút):

```
[ Bước 1: Bật Mosquitto ] ──► [ Bước 2: Bật Node-RED ] ──► [ Bước 3: Mở Web Dashboard ] ──► [ Bước 4: Chạy Wokwi ]
```

1. **Bước 1: Đảm bảo Mosquitto đang chạy**
   * Mở CMD gõ: `net start mosquitto` (Nếu thông báo service đã chạy thì bỏ qua).
2. **Bước 2: Khởi động Server Node-RED**
   * Mở CMD gõ: `node-red` (Thu nhỏ bảng đen này xuống, không tắt dấu X).
3. **Bước 3: Mở Giao diện Web Dashboard**
   * Mở trình duyệt (Chrome/Edge), truy cập: **`http://localhost:1880/ui`** (hoặc link Ngrok cố định qua `CHAY_NGROK_1880.bat`).
   * *(Lúc này giao diện xanh lá sẽ hiện ra, kim đồng hồ đang đứng im chờ dữ liệu từ mạch)*.
4. **Bước 4: Bật mạch mô phỏng Wokwi**
   * Mở file `diagram.json` trong VS Code.
   * Nhấn nút **Play (▶)** hoặc bấm phím `F1` chọn `Wokwi: Start Simulator`.
   * Quan sát Terminal bên dưới báo: `WiFi đã kết nối thành công!` và `Đã kết nối!`.

---

## 5. KỊCH BẢN THAO TÁC DEMO NGHIỆM THU (THUẬT TOÁN ĐIỀU KHIỂN LAI)

Khi thuyết trình hoặc demo trước Giảng viên, bạn hãy mở song song 2 cửa sổ: một nửa màn hình là **Wokwi (VS Code)**, một nửa màn hình là **Web Dashboard (`http://localhost:1880/ui`)**:

| STT | Thao tác thực hiện | Hiện tượng quan sát được | Ý nghĩa chứng minh (Thuật toán Lai Thích Ứng) |
| :---: | :--- | :--- | :--- |
| **1** | **Kéo thanh trượt cảm biến DHT22** trên Wokwi. | Kim đồng hồ Nhiệt độ và Độ ẩm trên Web lập tức xoay theo với độ trễ < 0.5s; biểu đồ Telemetry vẽ liên tục. | Khả năng quan trắc môi trường Real-time qua MQTT (QoS 0) và WebSocket. |
| **2** | **Quan sát Đồng hồ Kỹ thuật số & Thử tính năng Chỉnh giờ Demo**. | • Đồng hồ LED trên Dashboard nhảy từng giây thực tế, hiển thị ngày tháng và hỗ trợ chọn múi giờ (`GMT+7 VN`, `GMT+0 UTC`, `GMT+8 SG`, `GMT+9 JP`).<br>• Bấm **`✏️ Chỉnh giờ`** ➔ nhập **`Giờ : Phút : Giây`** (ví dụ `10:00:00` ban ngày hoặc `20:00:00` ban đêm) ➔ bấm **`✓ Áp Dụng`**. Bấm **`↺ Giờ Thực`** để về giờ thực máy tính. | Tính năng đồng bộ thời gian thực đa múi giờ và giả lập mốc thời gian phục vụ nghiệm thu đồ án. |
| **3** | **Kiểm tra Thuật toán Lọc số Moving Average (15 mẫu) trên LDR**. | Kéo thanh trượt LDR trên Wokwi, giá trị trên Serial Monitor (`Ánh sáng (Moving Avg 15 mẫu)`) và Dashboard biến thiên mượt mà, không bị nhảy giật đột ngột. Biểu đồ Telemetry vẽ liên tục cả 3 đường: Nhiệt độ, Độ ẩm và Ánh sáng. | Chứng minh khả năng khử nhiễu phần cứng (DSP Edge Filter) trước khi gửi lên Server. |
| **4** | **Kiểm tra Chiếu sáng Bổ Sung Thích Ứng (Hysteresis 25%–35% & Quang kỳ)**. | • Ở giờ ban ngày (`06h00 – 18h00`): Kéo LDR xuống **dưới 25%** ➔ Thẻ hiện badge cam `💡 Bù sáng (< 25%)` và **Đèn LED Đỏ (Grow Light) tự động BẬT**. Kéo lên **trên 35%** ➔ Thẻ hiện `☀️ Đủ sáng (> 35%)` và **Đèn tự động TẮT**.<br>• Ở trong vùng **25% – 35%**: Hệ thống hiện `⚖️ Dải trễ (25-35%)`, giữ nguyên trạng thái đèn trước đó.<br>• Chỉnh giờ sang ban đêm (`18h00 – 06h00`): Thẻ hiện `🌙 Pha tối (Nghỉ ngơi)`, đèn bị khóa TẮT hoàn toàn.<br>• Bấm nút **`⚡ Test 30s`** trên thẻ để bật cưỡng bức đèn Grow Light kiểm thử nhanh trong 30 giây. | Thuật toán bù sáng theo dải trễ Hysteresis chống rung rơ-le kết hợp bảo vệ pha tối sinh học ban đêm. |
| **5** | **Kiểm tra Thích ứng Ban đêm (Eco) & Bù ẩm khô hanh (< 50% RH)**. | • Khi đồng hồ ở khung giờ ban đêm (`18h00 – 06h00`): Thẻ lịch bơm hiện nhãn `🌙 Ban đêm (Eco)` và tự động **giãn chu kỳ nghỉ 1.5x** để rễ hô hấp sâu & tiết kiệm điện.<br>• Kéo độ ẩm DHT22 xuống **dưới 50%**: Thẻ lịch bơm hiện nhãn `💧 Bù ẩm (<50% RH)`, tự động **rút ngắn 25% thời gian nghỉ** để tăng tần suất tưới giữ ẩm. | Khả năng tự thích ứng lịch bơm theo chu kỳ ngày/đêm và độ ẩm môi trường. |
| **6** | **🔥 Kéo nhiệt độ DHT22 lên trên 32°C (Cơ chế Ghi đè Khẩn cấp - Override)**. | • Hệ thống **bỏ qua hoàn toàn chu kỳ hẹn giờ**, lập tức **ép bật Máy Bơm (LED Xanh)** chạy liên tục 100% công suất để tuần hoàn dung dịch & giải nhiệt bộ rễ.<br>• Thẻ lịch bơm chuyển viền cam: `🌊 ĐANG BƠM (Ghi đè: Nhiệt độ ...°C > 32°C)`.<br>• Khi kéo tiếp **trên 35°C**: Màn hình Dashboard bật **Toast cảnh báo đỏ** và **Telegram Bot** gửi tin nhắn cảnh báo quá nhiệt về điện thoại.<br>• **Kéo nhiệt độ về `<= 32°C`:** Hệ thống tự động ngắt ép bơm, phục hồi chu kỳ bình thường và gửi tin Telegram an toàn. | **Cơ chế ngắt ưu tiên khẩn cấp (Emergency Sensor Override)**: Bảo vệ bộ rễ khi nắng nóng quá ngưỡng. |
| **7** | **Tùy biến Lịch bơm, Switch thủ công & Telegram Bot (`@vuonrau_nhom1_iot_bot`)**. | • Trên Web Dashboard: Nhập **Giờ**, **Phút**, **Thời gian tưới (giây)** tại mục *"Chu kỳ lặp lại"* rồi bấm **`✓ Xác Nhận`**; hoặc gạt trực tiếp 2 **Switch** (Đèn Quang Hợp / Máy Bơm).<br>• Trên Telegram Bot: Gõ `/status` (xem báo cáo môi trường), `/cay_non` hoặc `/cay_lon` (đặt nhanh chu kỳ), `/demo` (test bơm 30s/lần), `/set_gio 1 30 15`, `/bat_bom`, `/tat_bom`, `/bat_den`, `/tat_den`. | Kiểm soát lịch tưới linh hoạt, can thiệp thủ công tức thời (Manual Override) và giám sát/điều khiển 2 chiều từ xa qua di động. |

---

## 6. BẢNG TRA CỨU & XỬ LÝ LỖI (TROUBLESHOOTING)

| Lỗi gặp phải | Nguyên nhân | Cách xử lý |
| :--- | :--- | :--- |
| **Wokwi liên tục báo `Đang thử kết nối lại MQTT Broker... Thất bại, mã lỗi (rc)=-2`** | Địa chỉ IP trong `src/main.cpp` không đúng với IP máy tính (thường do chuyển Wi-Fi hoặc phát 4G). | Mở CMD gõ `ipconfig`, lấy IPv4 hiện tại dán vào dòng 16 file `src/main.cpp`. Bấm nút **Build (✓)** ở PlatformIO rồi chạy lại Wokwi. |
| **Truy cập `http://localhost:1880/ui` báo `Cannot GET /ui`** | Máy tính chưa cài thư viện giao diện `node-red-dashboard`. | Mở CMD gõ: `npm install -g node-red-dashboard` rồi tắt CMD chạy lại lệnh `node-red`. |
| **Bấm Play Wokwi báo lỗi thiếu file `.bin` hoặc firmware không tìm thấy** | Chưa biên dịch file C++ thành file nhị phân. | Nhấp vào biểu tượng PlatformIO hình con kiến ở thanh bên trái VS Code ➔ Chọn **Build**. Đợi báo `[SUCCESS]` rồi bấm Play lại. |
| **Gạt nút trên Dashboard nhưng đèn/bơm không sáng** | 1. Mạch chưa kết nối Broker thành công.<br>2. Mosquitto service bị tắt. | Kiểm tra Terminal Wokwi xem đã hiện chữ `Đã kết nối!` chưa. Mở CMD gõ `net start mosquitto` để khởi động lại máy chủ MQTT. |
