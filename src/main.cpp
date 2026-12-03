#include <Arduino.h>
#include <WiFi.h>
#include <PubSubClient.h>
#include <DHT.h>
#include <ArduinoJson.h>

// ---------------------------------------------------------
// Thông tin mạng WiFi (Wokwi mặc định)
// ---------------------------------------------------------
const char* ssid = "Wokwi-GUEST";
const char* password = "";

// ---------------------------------------------------------
// Thông tin MQTT Broker (Sử dụng Local Mosquitto Broker)
// ---------------------------------------------------------
const char* mqtt_server = "172.20.10.7"; // Cập nhật theo IP Wi-Fi hiện tại
const int mqtt_port = 1883;

// Các Topic MQTT
const char* topic_temp = "farm/sensor/temp";
const char* topic_hum = "farm/sensor/humidity";
const char* topic_light = "farm/sensor/light";
const char* topic_ctrl_led = "farm/control/led";
const char* topic_ctrl_pump = "farm/control/pump";
const char* topic_keep_alive = "farm/keep_alive"; // Topic giám sát trạng thái thiết bị theo chuẩn kiến trúc

// ---------------------------------------------------------
// Cấu hình các chân GPIO
// ---------------------------------------------------------
#define DHTPIN 15           // Chân Data của DHT22 nối với GPIO 15
#define DHTTYPE DHT22       // Loại cảm biến là DHT22
#define LDRPIN 34           // Chân Analog (AO) của cảm biến ánh sáng nối với GPIO 34
#define RELAY_LED_PIN 4     // Relay điều khiển Grow Light nối với GPIO 4
#define MOTOR_PUMP_PIN 5    // Động cơ máy bơm nối với GPIO 5

DHT dht(DHTPIN, DHTTYPE);
WiFiClient espClient;
PubSubClient client(espClient);

// Biến cho timer không block
unsigned long lastMsgTime = 0;
const long interval = 2000; // Đọc và gửi dữ liệu mỗi 2 giây
unsigned long lastKeepAlive = 0;
const long keepAliveInterval = 5000; // Gửi keep_alive định kỳ mỗi 5 giây (Heartbeat)

// ---------------------------------------------------------
// Bộ lọc Trung bình trượt (Moving Average Filter) cho Cảm biến Quang trở LDR
// Nhằm triệt tiêu nhiễu gai (Noise Spikes), bóng chim mây thoảng qua,
// và chống rung relay (Relay Chattering)
// ---------------------------------------------------------
const int LDR_SAMPLE_SIZE = 15;        // Lấy trung bình cộng 15 mẫu liên tiếp
int ldrSamples[LDR_SAMPLE_SIZE];       // Mảng buffer vòng (Circular Buffer)
int ldrSampleIndex = 0;                // Con trỏ vị trí mẫu tiếp theo
long ldrSampleSum = 0;                 // Tổng tích lũy của các mẫu trong cửa sổ trượt
unsigned long lastLdrSample = 0;
const long ldrSampleInterval = 100;    // Tần suất lấy mẫu ADC: 100ms / lần

/**
 * @brief Hàm khởi tạo kết nối WiFi
 */
void setup_wifi() {
  delay(10);
  Serial.println();
  Serial.print("Đang kết nối tới mạng WiFi: ");
  Serial.println(ssid);

  WiFi.begin(ssid, password);

  // Vòng lặp chờ kết nối, ở hàm setup() dùng block một chút cũng không sao
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("");
  Serial.println("WiFi đã kết nối thành công!");
  Serial.print("Địa chỉ IP của ESP32: ");
  Serial.println(WiFi.localIP());
}

/**
 * @brief Hàm callback được gọi tự động khi nhận được message từ MQTT
 * @param topic Topic MQTT nhận được
 * @param payload Dữ liệu nhận được
 * @param length Độ dài dữ liệu
 */
void callback(char* topic, byte* payload, unsigned int length) {
  Serial.print("Message nhận được từ topic [");
  Serial.print(topic);
  Serial.print("]: ");
  
  String messageTemp;
  for (int i = 0; i < length; i++) {
    messageTemp += (char)payload[i];
  }
  Serial.println(messageTemp);

  // Xử lý điều khiển LED (Grow Light qua Relay)
  if (String(topic) == topic_ctrl_led) {
    if (messageTemp == "ON") {
      digitalWrite(RELAY_LED_PIN, HIGH);
      Serial.println("-> Đã BẬT LED (Grow Light)");
    } else if (messageTemp == "OFF") {
      digitalWrite(RELAY_LED_PIN, LOW);
      Serial.println("-> Đã TẮT LED (Grow Light)");
    }
  }

  // Xử lý điều khiển Bơm (Motor)
  if (String(topic) == topic_ctrl_pump) {
    if (messageTemp == "ON") {
      digitalWrite(MOTOR_PUMP_PIN, HIGH);
      Serial.println("-> Đã BẬT Máy Bơm");
    } else if (messageTemp == "OFF") {
      digitalWrite(MOTOR_PUMP_PIN, LOW);
      Serial.println("-> Đã TẮT Máy Bơm");
    }
  }
}

/**
 * @brief Hàm kết nối lại MQTT Broker nếu bị ngắt kết nối
 */
void reconnect() {
  // Lặp cho đến khi kết nối thành công (Lưu ý: trong thực tế nếu ngắt lâu, cần cấu trúc lại để không block hoàn toàn)
  while (!client.connected()) {
    Serial.print("Đang thử kết nối lại MQTT Broker...");
    // Tạo client ID ngẫu nhiên để tránh trùng lặp
    String clientId = "ESP32Client-Farm-";
    clientId += String(random(0xffff), HEX);
    
    // Thử kết nối kèm Last Will and Testament (LWT) để tự động báo offline nếu mất mạng đột ngột
    const char* willMessage = "{\"status\":\"offline\",\"device\":\"ESP32_Farm\"}";
    if (client.connect(clientId.c_str(), topic_keep_alive, 0, false, willMessage)) {
      Serial.println(" Đã kết nối!");
      // Báo trạng thái online tức thì lên topic keep_alive
      client.publish(topic_keep_alive, "{\"status\":\"online\",\"device\":\"ESP32_Farm\",\"uptime\":0}");
      // Subscribe lại các topic điều khiển sau khi kết nối lại thành công
      client.subscribe(topic_ctrl_led);
      client.subscribe(topic_ctrl_pump);
    } else {
      Serial.print(" Thất bại, mã lỗi (rc)=");
      Serial.print(client.state());
      Serial.println(" Thử lại sau 5 giây...");
      delay(5000); 
    }
  }
}

void setup() {
  Serial.begin(115200);
  
  // 1. Thiết lập cấu hình chân I/O
  pinMode(RELAY_LED_PIN, OUTPUT);
  pinMode(MOTOR_PUMP_PIN, OUTPUT);
  
  // Bật đèn và bơm trong 2 giây đầu để test xem mạch có hoạt động không
  Serial.println("Đang test mạch: BẬT đèn và bơm...");
  digitalWrite(RELAY_LED_PIN, HIGH);
  digitalWrite(MOTOR_PUMP_PIN, HIGH);
  delay(2000);
  
  // Trạng thái ban đầu là TẮT để chờ lệnh từ MQTT
  Serial.println("Hoàn tất test mạch: TẮT đèn và bơm.");
  digitalWrite(RELAY_LED_PIN, LOW);
  digitalWrite(MOTOR_PUMP_PIN, LOW);

  // 2. Khởi động cảm biến DHT
  dht.begin();

  // Khởi tạo bộ đệm Moving Average với giá trị đọc ban đầu
  int initialLdr = analogRead(LDRPIN);
  for (int i = 0; i < LDR_SAMPLE_SIZE; i++) {
    ldrSamples[i] = initialLdr;
  }
  ldrSampleSum = (long)initialLdr * LDR_SAMPLE_SIZE;
  
  // 3. Khởi động kết nối WiFi và cấu hình MQTT
  setup_wifi();
  client.setServer(mqtt_server, mqtt_port);
  client.setCallback(callback);
}

void loop() {
  // Đảm bảo luôn duy trì kết nối tới MQTT Broker
  if (!client.connected()) {
    reconnect();
  }
  
  // Hàm loop() của MQTT, dùng để xử lý các gói tin đến và đi (non-blocking)
  client.loop(); 

  // Lấy thời gian hiện tại
  unsigned long now = millis();

  // 1. Lấy mẫu liên tục mỗi 100ms cho thuật toán lọc Moving Average
  if (now - lastLdrSample >= ldrSampleInterval) {
    lastLdrSample = now;
    int rawRead = analogRead(LDRPIN);
    ldrSampleSum -= ldrSamples[ldrSampleIndex]; // Trừ mẫu cũ nhất
    ldrSamples[ldrSampleIndex] = rawRead;       // Lưu mẫu mới vào buffer
    ldrSampleSum += rawRead;                    // Cộng mẫu mới vào tổng
    ldrSampleIndex = (ldrSampleIndex + 1) % LDR_SAMPLE_SIZE;
  }
  
  // Kiểm tra nếu đã trôi qua 'interval' (2000ms = 2s) kể từ lần gửi cuối cùng
  if (now - lastMsgTime > interval) {
    lastMsgTime = now;

    // 2. Đọc dữ liệu từ các cảm biến
    float h = dht.readHumidity();
    float t = dht.readTemperature();
    
    // Kiểm tra xem dữ liệu đọc từ DHT có hợp lệ không
    if (isnan(h) || isnan(t)) {
      Serial.println("Lỗi: Không thể đọc dữ liệu từ cảm biến DHT22!");
      return;
    }
    
    // 3. Tính toán giá trị sau lọc Moving Average (15 mẫu)
    float avgLdrAnalog = (float)ldrSampleSum / (float)LDR_SAMPLE_SIZE;
    int currentRawLdr = analogRead(LDRPIN);
    
    // Tính % ánh sáng theo giá trị trung bình trượt đã làm mịn
    float lightPercent = (4095.0 - avgLdrAnalog) / 4095.0 * 100.0;
    if (lightPercent < 0.0) lightPercent = 0.0;
    if (lightPercent > 100.0) lightPercent = 100.0;

    // Tính % thô tức thời để in đối chứng
    float rawLightPercent = (4095.0 - (float)currentRawLdr) / 4095.0 * 100.0;

    // 4. Khởi tạo bộ nhớ cho JSON và tạo các object JSON để truyền
    StaticJsonDocument<200> docTemp, docHum, docLight;
    char bufferTemp[256], bufferHum[256], bufferLight[256];

    // Payload Nhiệt độ
    docTemp["temperature"] = t;
    serializeJson(docTemp, bufferTemp);

    // Payload Độ ẩm
    docHum["humidity"] = h;
    serializeJson(docHum, bufferHum);

    // Payload Ánh sáng (Kèm giá trị đã lọc Moving Average và giá trị thô)
    docLight["light_percent"] = lightPercent;          // Giá trị mịn dùng cho hệ thống
    docLight["light_raw"] = currentRawLdr;             // Giá trị thô ADC
    docLight["light_avg"] = avgLdrAnalog;              // ADC sau lọc
    docLight["light_raw_percent"] = rawLightPercent;   // % thô
    serializeJson(docLight, bufferLight);

    // 5. Publish dữ liệu lên các Topic trên MQTT Broker
    client.publish(topic_temp, bufferTemp);
    client.publish(topic_hum, bufferHum);
    client.publish(topic_light, bufferLight);

    // 6. In ra Serial Monitor để tiện theo dõi mượt mà
    Serial.print("[DATA] Nhiệt độ: "); Serial.print(t); Serial.print(" °C | ");
    Serial.print("Độ ẩm: "); Serial.print(h); Serial.print(" % | ");
    Serial.print("Ánh sáng (Moving Avg 15 mẫu): "); Serial.print(lightPercent);
    Serial.print(" % (Thô: "); Serial.print(rawLightPercent); Serial.println(" %)");
  }

  // Gửi tín hiệu Heartbeat Keep-Alive định kỳ mỗi 5s theo đúng chuẩn thiết kế
  if (now - lastKeepAlive > keepAliveInterval) {
    lastKeepAlive = now;
    StaticJsonDocument<128> docKA;
    docKA["status"] = "online";
    docKA["device"] = "ESP32_Farm";
    docKA["uptime"] = now / 1000;
    char bufferKA[128];
    serializeJson(docKA, bufferKA);
    client.publish(topic_keep_alive, bufferKA);
    Serial.print("[KEEP_ALIVE] Sent heartbeat: online (uptime: ");
    Serial.print(now / 1000);
    Serial.println("s)");
  }
}

