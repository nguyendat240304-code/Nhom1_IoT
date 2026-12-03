# 🌿 HỆ THỐNG GIÁM SÁT & ĐIỀU KHIỂN VƯỜN RAU THỦY CANH THÔNG MINH (IOT)
> **Môn học:** Internet of Things (IoT)  
> **Nhóm thực hiện:** Nhóm 1 IoT  
> **Tài liệu:** Tài liệu Tổng quan Đồ án & Báo cáo Kỹ thuật  
> 💡 *Dành cho việc cài đặt môi trường và chạy thử nghiệm từ A-Z, vui lòng xem tài liệu riêng: [HƯỚNG DẪN CÀI ĐẶT & VẬN HÀNH (HDCD.md)](./HDCD.md)*

---

## MỤC LỤC
1. [Giới Thiệu Đề Tài & Bài Toán Thực Tế](#1-giới-thiệu-đề-tài--bài-toán-thực-tế)
2. [Kiến Trúc Hệ Thống 4 Tầng IoT](#2-kiến-trúc-hệ-thống-4-tầng-iot)
3. [Cấu Trúc Thư Mục Dự Án](#3-cấu-trúc-thư-mục-dự-án)
4. [Thiết Kế Mạch & Sơ Đồ Đấu Nối Phần Cứng](#4-thiết-kế-mạch--sơ-đồ-đấu-nối-phần-cứng)
5. [Giải Thích Kiến Trúc Mã Nguồn (Firmware & Backend)](#5-giải-thích-kiến-trúc-mã-nguồn-firmware--backend)
6. [Các Kịch Bản Tự Động Hóa (Automation Scenarios)](#6-các-kịch-bản-tự-động-hóa-automation-scenarios)
7. [Báo Cáo An Toàn Thông Tin: Nguy Cơ & Tiêu Chuẩn OWASP](#7-báo-cáo-an-toàn-thông-tin-nguy-cơ--tiêu-chuẩn-owasp)
8. [Định Hướng Phát Triển Tiếp Theo (Next Steps)](#8-định-hướng-phát-triển-tiếp-theo-next-steps)

---

## 1. GIỚI THIỆU ĐỀ TÀI & BÀI TOÁN THỰC TẾ

### 1.1. Bối cảnh
Trong canh tác nông nghiệp công nghệ cao, phương pháp **thủy canh hồi lưu (Hydroponics)** giúp tiết kiệm đến 90% lượng nước và tăng tốc độ sinh trưởng của rau sạch gấp 2 lần so với trồng đất. Tuy nhiên, phương pháp này đòi hỏi sự giám sát khắt khe:
* Rễ cây cần được cung cấp dung dịch dinh dưỡng tuần hoàn liên tục và giải nhiệt kịp thời khi nhiệt độ môi trường tăng cao (`> 32°C`).
* Cây cần được bổ sung ánh sáng quang hợp nhân tạo (Grow Light) vào ban ngày khi thời tiết âm u, thiếu nắng, đồng thời giữ pha tối tự nhiên ban đêm.
* Nhiệt độ và độ ẩm môi trường phải nằm trong ngưỡng cho phép để tránh sốc nhiệt và thối rễ.

### 1.2. Giải pháp của Nhóm
Hệ thống **Vườn rau thủy canh tự động** được nhóm xây dựng nhằm tự động hóa hoàn toàn các chu trình chăm sóc và cung cấp giao diện quản trị từ xa:
* **Thu thập Real-time:** Đọc liên tục nhiệt độ, độ ẩm không khí và cường độ ánh sáng môi trường.
* **Tự động hóa thông minh (Edge/Middleware Automation):** Tự động bật đèn bổ sung theo dải trễ Hysteresis & quang kỳ, bơm tuần hoàn dung dịch dinh dưỡng theo lịch trình tối ưu và tự giải nhiệt rễ khi quá nhiệt (`> 32°C`).
* **Cảnh báo tức thời:** Đẩy thông báo khẩn cấp lên Dashboard (Toast đỏ khi `> 35°C`) và gửi tin nhắn Telegram Bot khi nhiệt độ vượt ngưỡng an toàn.
* **Giao diện thân thiện:** Web Dashboard phong cách Smart Agriculture hiện đại, hỗ trợ điều khiển thủ công 2 chiều qua Web và Telegram Bot.

---

## 2. KIẾN TRÚC HỆ THỐNG 4 TẦNG IOT

Đồ án được thiết kế chuẩn chỉnh theo mô hình kiến trúc 4 tầng chuẩn của lĩnh vực Internet of Things:

```
+-----------------------------------------------------------------------------------+
|  TẦNG 4: APPLICATION / PLATFORM LAYER (ỨNG DỤNG & GIAO DIỆN)                      |
|  - Web UI: Node-RED Dashboard (Hiển thị đồng hồ Gauge, công tắc Switch, Toast)    |
|  - Phong cách: Modern Smart Agriculture (Màu xanh chủ đạo, bo góc, bóng đổ 3D)   |
|  - Tích hợp Bot: Telegram Bot (@vuonrau_nhom1_iot_bot) điều khiển & cảnh báo      |
+-----------------------------------------------------------------------------------+
                                        ▲
                                        │ WebSocket / HTTP (Localhost:1880/ui)
                                        ▼
+-----------------------------------------------------------------------------------+
|  TẦNG 3: MIDDLEWARE / PROCESSING LAYER (XỬ LÝ DỮ LIỆU TRUNG GIAN)                 |
|  - Node-RED Flow Engine: Động cơ xử lý logic, Hysteresis, lịch bơm thích ứng      |
|  - Mosquitto MQTT Broker (Port 1883): Trạm trung chuyển bản tin Pub/Sub (QoS 0)   |
+-----------------------------------------------------------------------------------+
                                        ▲
                                        │ Giao thức MQTT QoS 0 (Định dạng JSON)
                                        ▼
+-----------------------------------------------------------------------------------+
|  TẦNG 2: NETWORK LAYER (MẠNG TRUYỀN THÔNG)                                       |
|  - Chuẩn WiFi: 802.11 b/g/n (Mô phỏng qua mạng Wokwi-GUEST hoặc Wi-Fi thực tế)    |
|  - Giao thức tầng vận chuyển: TCP/IP                                              |
+-----------------------------------------------------------------------------------+
                                        ▲
                                        │ Tín hiệu Điện / Số (ADC, OneWire, GPIO)
                                        ▼
+-----------------------------------------------------------------------------------+
|  TẦNG 1: PERCEPTION & ACTUATION LAYER (THU THẬP & CHẤP HÀNH VẬT LÝ)               |
|  - Vi điều khiển trung tâm: ESP32 NodeMCU (30 chân)                               |
|  - Cảm biến môi trường:                                                           |
|     * DHT22 (Nhiệt độ & Độ ẩm không khí)                                          |
|     * Quang trở LDR (Cường độ quang thông môi trường)                             |
|  - Cơ cấu chấp hành (Actuators):                                                  |
|     * Relay Kênh 1 ➔ Đèn LED Grow Light (LED Đỏ)                                  |
|     * Relay Kênh 2 ➔ Động cơ Máy Bơm tuần hoàn dung dịch (LED Xanh)               |
+-----------------------------------------------------------------------------------+
```

---

## 3. CẤU TRÚC THƯ MỤC DỰ ÁN

```
Nhom1_IoT/
│
├── .vscode/                     # Cấu hình môi trường VS Code
├── src/
│   └── main.cpp                 # Mã nguồn C++ chính nạp vào ESP32 (PlatformIO)
├── diagram.json                 # Thiết kế mạch điện Wokwi (ESP32, DHT22, LDR, LEDs, Relay)
├── wokwi.toml                   # File liên kết trình giả lập Wokwi với firmware nhị phân
├── platformio.ini               # Cấu hình vi điều khiển ESP32, baudrate, thư viện C++
├── node_red_flows.json          # Luồng xử lý backend và toàn bộ mã nguồn giao diện Node-RED
├── payload_that_5_topic.txt     # Bảng mô tả cấu trúc Topic & Payload MQTT thực tế (QoS 0)
├── sensor_database.csv          # Nhật ký dữ liệu cảm biến lưu cục bộ từ Node-RED
├── HDCD.md                      # [HƯỚNG DẪN CÀI ĐẶT] Chi tiết cài đặt môi trường và chạy demo
└── README.md                    # Tài liệu tổng quan kiến trúc và kỹ thuật (File này)
```

---

## 4. THIẾT KẾ MẠCH & SƠ ĐỒ ĐẤU NỐI PHẦN CỨNG

Hệ thống được thiết kế và mô phỏng trên nền tảng Wokwi thông qua file khai báo `diagram.json`:

| Linh kiện | Loại | Chân trên Linh kiện | Chân trên ESP32 | Ý nghĩa kỹ thuật |
| :--- | :--- | :--- | :--- | :--- |
| **DHT22** | Cảm biến Nhiệt/Ẩm | VCC / GND<br>SDA (Data) | 3.3V / GND<br>**GPIO 15** | Giao tiếp 1-Wire số, đo nhiệt (-40 đến 80°C), ẩm (0-100%) |
| **LDR (Quang trở)** | Cảm biến Ánh sáng | VCC / GND<br>AO (Analog Out) | 3.3V / GND<br>**GPIO 34 (ADC1)** | Mạch phân áp (Voltage Divider), đọc tín hiệu ADC 12-bit (0-4095) |
| **Relay Đèn** | Cơ cấu chấp hành | Tín hiệu IN<br>Tiếp điểm NO nối LED Đỏ | **GPIO 4**<br>3.3V / GND | Kích hoạt Đèn quang hợp bổ sung (Grow Light) |
| **Relay Bơm** | Cơ cấu chấp hành | Tín hiệu IN<br>Đầu ra nối LED Xanh | **GPIO 5**<br>GND | Kích hoạt động cơ máy bơm tuần hoàn dung dịch & giải nhiệt rễ |

---

## 5. GIẢI THÍCH KIẾN TRÚC MÃ NGUỒN (FIRMWARE & BACKEND)

### 5.1. Chuẩn hóa Topic MQTT & Bản tin JSON (QoS 0)
Dữ liệu trao đổi giữa Mạch và Hệ thống trung tâm sử dụng giao thức **MQTT QoS 0** (*At most once* - tối ưu độ trễ cho cảm biến streaming 2s/lần và tiết kiệm RAM ESP32), chuẩn hóa qua các Topic:

* **Chiều Cảm biến & Trạng thái (ESP32 ➔ Mosquitto Broker ➔ Node-RED):**
  * `farm/sensor/temp` : `{"temperature": 27.8}`
  * `farm/sensor/humidity` : `{"humidity": 65.4}`
  * `farm/sensor/light` : `{"light_percent": 78.45, "light_raw": 882, "light_avg": 882.40, "light_raw_percent": 78.46}`
  * `farm/keep_alive` :
    * Khi hoạt động (Heartbeat mỗi 5 giây): `{"status": "online", "device": "ESP32_Farm", "uptime": 360}`
    * Khi mất kết nối đột ngột (Broker LWT): `{"status": "offline", "device": "ESP32_Farm"}`
* **Chiều Điều khiển (Node-RED ➔ Mosquitto Broker ➔ ESP32):**
  * `farm/control/led` : `"ON"` hoặc `"OFF"`
  * `farm/control/pump` : `"ON"` hoặc `"OFF"`

### 5.2. Mã nguồn Firmware C++ (`src/main.cpp`)
* **Lập trình phi chặn (Non-blocking):** Không sử dụng `delay()` trong vòng lặp chính mà dùng bộ đếm thời gian `millis()` (`interval = 2000ms` cho cảm biến, `keepAliveInterval = 5000ms` cho nhịp tim), giúp ESP32 phản hồi ngay lập tức với các lệnh từ Web mà không bị "treo".
* **Bộ lọc Trung bình trượt số (Digital Moving Average Filter 15 mẫu):** Lấy mẫu ADC của quang trở LDR liên tục mỗi 100ms vào mảng Circular Buffer 15 phần tử để tính trung bình trượt. Thuật toán này triệt tiêu hoàn toàn nhiễu gai (noise spikes), bóng chim mây thoảng qua, và loại bỏ triệt để hiện tượng rung relay (Relay Chattering) gây hỏng thiết bị.
* **Kiểm tra phần cứng tự động (Self-test on boot):** Khi bật nguồn, ESP32 tự động bật sáng cả 2 đèn trong 2 giây đầu tiên để người vận hành nhận biết phần cứng hoạt động tốt.
* **Hàm `callback()`:** Tiếp nhận gói tin từ Topic `farm/control/led` và `farm/control/pump`, xuất mức logic `HIGH` (3.3V) hoặc `LOW` (0V) ra chân `GPIO 4` và `GPIO 5`.

### 5.3. Luồng xử lý Backend & Giao diện Node-RED (`node_red_flows.json`)
* **Giám sát (Monitoring):** Đọc bản tin JSON từ MQTT ➔ Tách trường dữ liệu ➔ Đẩy ra 3 đồng hồ Gauge, biểu đồ Telemetry 3 thông số theo thời gian thực và ghi lịch sử vào `sensor_database.csv`.
* **Điều khiển (Control):** Tích hợp 2 công tắc gạt (Switch) thủ công cho Đèn Quang Hợp & Máy Bơm, bảng thiết lập lịch bơm thích ứng, thẻ chiếu sáng bổ sung Hysteresis và thẻ trạng thái Keep-Alive ESP32.
* **Tùy biến thẩm mỹ (UI Template):** Nhúng mã CSS tùy biến để bo cong các thẻ, tạo hiệu ứng đổ bóng nổi 3D theo tông màu xanh sinh thái.

---

## 6. CÁC KỊCH BẢN TỰ ĐỘNG HÓA & THUẬT TOÁN ĐIỀU KHIỂN LAI (HYBRID ADAPTIVE CONTROL)

Hệ thống tích hợp **Thuật toán Điều khiển Lai Thích ứng (Hybrid Adaptive Control Engine)** kết hợp giữa thời gian thực (Timer), điều kiện môi trường thực tế (Sensor Telemetry) và chu kỳ sinh lý của cây trồng:

### 6.1. Tầng 1: Cờ Ngắt Ưu Tiên Khẩn Cấp (Emergency Sensor Override) - Nhiệt độ > 32°C
* **Lý do nông nghiệp công nghệ cao:** Khi nhiệt độ không khí vượt ngưỡng `32°C` (trưa nắng gắt), nước trong máng thủy canh bị nóng lên làm rễ cây dễ suy yếu, nhiễm nấm bệnh thối rễ (*Pythium*) và héo rũ lá.
* **Cơ chế vận hành:**
  * Cảm biến DHT22 liên tục gửi nhiệt độ về. Bất kỳ khi nào nhiệt độ vượt quá **`32°C`**, hệ thống ngay lập tức bỏ qua toàn bộ lịch trình hẹn giờ thông thường và **ép kích hoạt máy bơm tuần hoàn dung dịch chạy liên tục 100% công suất** để giải nhiệt cho bộ rễ.
  * **Cảnh báo đa kênh:** Giao diện Dashboard chuyển sang trạng thái cảnh báo màu cam (`🌊 ĐANG BƠM (Ghi đè: Nhiệt độ ...°C > 32°C)`), Telegram Bot gửi tin nhắn báo động về điện thoại quản lý. Ngoài ra khi nhiệt độ vượt **`35°C`**, Dashboard sẽ bật thêm thông báo **Toast đỏ khẩn cấp**.
  * **Tự động khôi phục:** Khi nhiệt độ môi trường hạ về mức an toàn (**`<= 32°C`**), hệ thống tự động giải phóng cờ ngắt, tắt bơm và phục hồi chu kỳ tuần hoàn bình thường, đồng thời gửi tin Telegram xác nhận an toàn.

### 6.2. Tầng 2: Phân Định Ngày/Đêm Chuẩn Xác & Bù Ẩm Khô Hanh
* **Phân định Ngày & Đêm theo Đồng Hồ Hệ Thống:**
  * **Ban ngày (`06h00 – 18h00`):** Cây trong chu kỳ quang hợp và hấp thụ dinh dưỡng. Hệ thống duy trì chu kỳ bơm tuần hoàn tiêu chuẩn, nhận diện chuẩn xác ban ngày ngay cả khi trời âm u, mưa bão.
  * **Ban đêm (`18h00 – 06h00` sáng hôm sau):** Hệ thống tự động kích hoạt chế độ **Ban đêm (Eco)**, giãn cách chu kỳ nghỉ của bơm lên gấp **`1.5 lần`** để rễ cây có khoảng nghỉ hô hấp sâu, tránh úng rễ ban đêm và tiết kiệm điện năng.
* **Bù ẩm khô hanh khi độ ẩm không khí `< 50% RH` (DHT22):**
  * Khi độ ẩm không khí xuống dưới `50%`, tốc độ thoát hơi nước qua lá tăng mạnh làm giá thể dễ khô. Hệ thống tự động **rút ngắn thời gian nghỉ của bơm đi 25%** (`cycleSec * 0.75`) để tăng tần suất tưới giữ ẩm.

### 6.3. Tầng 3: Thuật Toán Lịch Bơm Tùy Biến Linh Hoạt
Người vận hành dễ dàng thiết lập chu kỳ tưới trực tiếp ngay trên Dashboard:
* **Khung cấu hình Chu kỳ lặp lại:** Nhập tùy ý số **Giờ**, số **Phút** và **Thời gian tưới (Giây)** rồi bấm nút **`✓ Xác Nhận`**.
* **Điều khiển nhanh qua Telegram Bot:** Hỗ trợ các lệnh thiết lập nhanh theo giai đoạn phát triển rễ như `/cay_non` (Mỗi 15 phút, tưới 10 giây), `/cay_lon` (Mỗi 1 giờ, tưới 15 giây), `/demo` (chu kỳ nhanh 30 giây phục vụ kiểm thử) hoặc `/set_gio [giờ] [phút] [giây]`.

### 6.4. Tầng 4: Chiếu Sáng Bổ Sung Thích Ứng (Hysteresis 25%–35% & Quang Kỳ)
* **Cơ sở kỹ thuật (Phương án A - Phù hợp cảm biến LDR):** Cảm biến quang trở LDR (sau bộ lọc Moving Average 15 mẫu trên ESP32) đo mức độ chiếu sáng tương đối (`0 - 100%`) kết hợp với khung giờ Quang kỳ sinh học (`Photoperiod`) tại Node-RED:
  * **Pha sáng (`06h00 – 18h00`) — Áp dụng dải trễ Hysteresis `25% - 35%`:**
    * **Khi ánh sáng `< 25%`** (trời âm u, mưa bão, che bóng): Hệ thống tự động **BẬT Đèn Grow Light** (`💡 Bù sáng (< 25%)`) để bổ sung ánh sáng quang hợp.
    * **Khi ánh sáng `> 35%`** (nắng tự nhiên đầy đủ): Hệ thống tự động **TẮT Đèn Grow Light** (`☀️ Đủ sáng (> 35%)`) để tiết kiệm 100% điện năng.
    * **Vùng dải trễ `25% – 35%`:** Duy trì trạng thái đèn hiện tại (`⚖️ Dải trễ (25-35%)`), triệt tiêu hoàn toàn hiện tượng đóng/ngắt chập chờn (*Relay Chattering*) lúc chạng vạng hay mây trôi qua.
  * **Pha tối (`18h00 – 06h00`) — Khóa bảo vệ giấc ngủ cho cây:**
    * Hệ thống **khóa cứng TẮT đèn** (`🌙 Pha tối (Nghỉ ngơi)`) để rau thực hiện pha tối hô hấp tế bào và phát triển sinh khối tự nhiên.
  * **Nút kiểm thử nhanh trên thẻ Dashboard:** Bấm **`⚡ Test 30s`** để cưỡng bức bật đèn kiểm tra trong 30 giây phục vụ demo nghiệm thu.

### 6.5. Tầng 5: Đồng Hồ Thời Gian Thực (RTC), Đa Múi Giờ & Chỉnh Giờ Demo
* **Đồng hồ số thời gian thực:** Hiển thị giờ, phút, giây, thứ, ngày/tháng/năm nhảy mượt mà từng giây trên Dashboard.
* **Tùy biến Múi giờ Quốc tế (Timezone Selector):** Chuyển đổi linh hoạt giữa `GMT+7 (VN)`, `GMT+0 (UTC)`, `GMT+8 (SG)`, `GMT+9 (JP)`.
* **Chế độ Chỉnh giờ thử nghiệm:** Bấm nút **`✏️ Chỉnh giờ`** trên khối Đồng Hồ Hệ Thống để nhập trực tiếp mốc **`Giờ : Phút : Giây`** bất kỳ rồi bấm **`✓ Áp Dụng`** (ví dụ chỉnh `10:00:00` để test pha sáng hoặc `20:00:00` để test chế độ Ban đêm Eco/Pha tối), và bấm **`↺ Giờ Thực`** để quay về giờ hệ thống.

### 6.6. Tầng 6: Điều Khiển Thủ Công & Telegram Bot Hai Chiều (`@vuonrau_nhom1_iot_bot`)
* **Công tắc Dashboard:** Đóng ngắt trực tiếp Đèn Quang Hợp và Máy Bơm bất kỳ lúc nào.
* **Lệnh Telegram Bot 2 chiều:**
  * `/status`: Báo cáo chi tiết môi trường thời gian thực, trạng thái thiết bị và chế độ thích ứng nông nghiệp.
  * `/cay_non` & `/cay_lon`: Cài đặt nhanh lịch trình tưới theo giai đoạn sinh trưởng rễ.
  * `/demo`: Kích hoạt chu kỳ bơm demo nhanh 30 giây/lần.
  * `/set_gio [giờ] [phút] [giây]`: Cài đặt thời gian tưới tùy biến từ xa.
  * `/bat_bom`, `/tat_bom`, `/bat_den`, `/tat_den`: Điều khiển tức thời từ xa qua điện thoại.

---

## 7. BÁO CÁO AN TOÀN THÔNG TIN: NGUY CƠ & TIÊU CHUẨN OWASP

Phần đánh giá an toàn thông tin được nhóm phân tích kỹ lưỡng nhằm chuẩn bị cho việc đưa sản phẩm ra môi trường thực tế:

### 7.1. Bề mặt tấn công (Attack Surface)
* **Tầng Thiết bị (ESP32):** Nguy cơ tấn công vật lý qua chân UART/JTAG để trích xuất firmware và mã hóa cứng thông tin mạng.
* **Tầng Truyền thông (MQTT):** Cổng 1883 truyền văn bản thô (Plaintext). Kẻ xấu cùng mạng LAN có thể bắt gói tin (Sniffing) hoặc mạo danh (Spoofing) gửi lệnh phá hoại vườn rau.
* **Tầng Ứng dụng (Node-RED):** Cổng 1880 và đường dẫn `/ui` mở tự do không yêu cầu xác thực.

### 7.2. Đối chiếu Chuẩn OWASP IoT Top 10
* **I1 - Weak, Guessable, or Hardcoded Passwords:** Thông tin WiFi và địa chỉ Broker đang được hardcode trực tiếp trong file mã nguồn.
* **I2 - Insecure Network Services:** Cổng mạng 1883 và 1880 mở công khai trong mạng LAN mà chưa có tường lửa hay cơ chế chống DoS.
* **I3 - Insecure Ecosystem Interfaces:** Giao diện Dashboard thiếu cơ chế xác thực tài khoản đăng nhập.
* **I7 - Insecure Data Transfer:** Dữ liệu truyền bằng MQTT và HTTP thuần không qua mã hóa TLS/SSL, dễ bị tấn công Man-in-the-Middle (MitM).
* **I9 - Insecure Default Settings:** Mosquitto Broker cấu hình cho phép kết nối ẩn danh (`allow_anonymous true`).

### 7.3. Đối chiếu Chuẩn OWASP Top 10 Web Application
* **A01:2021 - Broken Access Control:** Chưa phân định vai trò giữa Quản trị viên (Admin) và Người xem (Viewer).
* **A02:2021 - Cryptographic Failures:** Chưa triển khai giao thức mã hóa HTTPS/MQTTS.
* **A03:2021 - Injection (XSS):** Dữ liệu chuỗi nếu bị tiêm mã độc JavaScript có thể ảnh hưởng tới node template hiển thị.

### 7.4. Hậu quả vật lý đối với Vườn Rau (Physical Impact)
* **Hủy hoại cây trồng:** Kẻ tấn công gửi lệnh tắt máy bơm liên tục làm khô rễ, hoặc bật đèn 24/24 làm rối loạn chu kỳ sinh học.
* **Hư hỏng linh kiện & Nguy cơ cháy nổ:** Kẻ xấu spam lệnh ON/OFF với tần suất cao (Relay Chattering) dẫn đến cháy tiếp điểm Relay hoặc làm máy bơm chạy khô cạn nước gây chập cháy động cơ.

### 7.5. Đề xuất Giải pháp Khắc phục (Hardening Recommendations)
1. Nâng cấp đường truyền lên **MQTTS (Port 8883)** có chứng chỉ bảo mật TLS/SSL và kích hoạt **HTTPS** cho Node-RED.
2. Thiết lập cơ chế xác thực **Username/Password** và danh sách kiểm soát quyền (ACL) trên Mosquitto.
3. Kích hoạt tính năng **Secure Boot** và **Flash Encryption** trên phần cứng vi điều khiển ESP32.
4. Bật cơ chế đăng nhập `adminAuth` trong file cấu hình `settings.js` của Node-RED.

---

## 8. ĐỊNH HƯỚNG PHÁT TRIỂN TIẾP THEO (NEXT STEPS)
* [x] **Tích hợp Telegram Bot (@vuonrau_nhom1_iot_bot):** Nhận tin nhắn cảnh báo trên điện thoại và điều khiển mạch từ xa qua lệnh chat (`/status`, `/bat_bom`, `/bat_den`). *(Đã hoàn thành)*
* [ ] **Lưu trữ Lịch sử (Database đám mây):** Nâng cấp từ CSV nội bộ sang InfluxDB hoặc MySQL trên Cloud để vẽ biểu đồ theo dõi nhiều trạm.
* [ ] **Mở rộng Cảm biến:** Tích hợp thêm cảm biến đo pH và nồng độ dinh dưỡng TDS thực tế trong nước.

---
💡 *Để xem hướng dẫn chi tiết cách cài đặt phần mềm, nạp code và chạy mạch demo trên máy tính, vui lòng tham khảo file:*  
👉 **[HƯỚNG DẪN CÀI ĐẶT & VẬN HÀNH (HDCD.md)](./HDCD.md)**
