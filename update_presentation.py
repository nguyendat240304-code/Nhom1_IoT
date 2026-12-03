import sys
import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def update_presentation():
    input_pptx = "Nhom1_Baocaotiendo.pptx.pptx"
    output_pptx = "Nhom1_Baocaotiendo.pptx.pptx"
    
    prs = pptx.Presentation(input_pptx)
    print(f"Loaded presentation: {len(prs.slides)} slides.")

    # Helper: update a single paragraph while keeping font attributes if available
    def set_paragraph_text(p, text, font_name=None, font_size_pt=None, color_rgb=None, bold=None):
        if not p.runs:
            r = p.add_run()
            r.text = text
            if font_name: r.font.name = font_name
            if font_size_pt: r.font.size = Pt(font_size_pt)
            if color_rgb: r.font.color.rgb = color_rgb
            if bold is not None: r.font.bold = bold
            return r
        else:
            # Save original properties from run 0
            orig_r = p.runs[0]
            f_name = font_name or (orig_r.font.name if orig_r.font else "Inter")
            f_size = font_size_pt or (orig_r.font.size.pt if (orig_r.font and orig_r.font.size) else 22.0)
            f_color = color_rgb or (orig_r.font.color.rgb if (orig_r.font and orig_r.font.color and orig_r.font.color.type == pptx.enum.dml.MSO_COLOR_TYPE.RGB) else RGBColor(15, 23, 42))
            f_bold = bold if bold is not None else (orig_r.font.bold if orig_r.font else False)
            
            orig_r.text = text
            orig_r.font.name = f_name
            orig_r.font.size = Pt(f_size)
            orig_r.font.color.rgb = f_color
            orig_r.font.bold = f_bold
            
            # Remove any trailing runs
            for extra_r in p.runs[1:]:
                extra_r.text = ""
            return orig_r

    def find_shape(slide, name):
        for s in slide.shapes:
            if s.name == name:
                return s
        return None

    def find_child_shape(shape, name):
        if shape.shape_type == pptx.enum.shapes.MSO_SHAPE_TYPE.GROUP:
            for cs in shape.shapes:
                if cs.name == name:
                    return cs
        return None

    # ==========================================
    # SLIDE 1: Title Slide
    # ==========================================
    s1 = prs.slides[0]
    tb8 = find_shape(s1, "TextBox 8")
    if tb8:
        set_paragraph_text(tb8.text_frame.paragraphs[0], "BÁO CÁO ĐỒ ÁN MÔN HỌC - INTERNET OF THINGS", "Arimo Bold", 20.25, RGBColor(16, 185, 129), True)
    
    tb9 = find_shape(s1, "TextBox 9")
    if tb9:
        set_paragraph_text(tb9.text_frame.paragraphs[0], "Vườn Rau Thủy Canh Tự Động", "Arimo Bold", 70.0, RGBColor(255, 255, 255), True)
        
    tb10 = find_shape(s1, "TextBox 10")
    if tb10:
        set_paragraph_text(tb10.text_frame.paragraphs[0], "Nhóm 1 - Hệ Thống IoT 4 Tầng Tích Hợp Edge DSP & DLI Quang Sinh Học", "Inter", 23.0, RGBColor(167, 243, 208), True)

    tb11 = find_shape(s1, "TextBox 11")
    if tb11:
        set_paragraph_text(tb11.text_frame.paragraphs[0], "Nguyễn Minh Thành (2033230277) - Kỹ sư Tầng 1 & Tầng 2", "Inter", 23.0, RGBColor(167, 243, 208), False)

    tb12 = find_shape(s1, "TextBox 12")
    if tb12:
        set_paragraph_text(tb12.text_frame.paragraphs[0], "Nguyễn Tấn Đạt (2001230151) - Kỹ sư Tầng 3 & Tầng 4", "Inter", 23.0, RGBColor(167, 243, 208), False)

    tb13 = find_shape(s1, "TextBox 13")
    if tb13:
        set_paragraph_text(tb13.text_frame.paragraphs[0], "GVHD: ThS. Võ Hoàng Hải  |  Trường ĐH Công Thương TP.HCM (HUIT)", "Inter", 20.25, RGBColor(209, 250, 229), False)

    # ==========================================
    # SLIDE 2: Context - Problem & Solution
    # ==========================================
    s2 = prs.slides[1]
    tb26 = find_shape(s2, "TextBox 26")
    if tb26: set_paragraph_text(tb26.text_frame.paragraphs[0], "BỐI CẢNH DỰ ÁN", "Arimo Bold", 18.0, RGBColor(15, 23, 42), True)
    
    tb27 = find_shape(s2, "TextBox 27")
    if tb27: set_paragraph_text(tb27.text_frame.paragraphs[0], "Thách Thức Nông Nghiệp Đô Thị & Giải Pháp IoT 4 Tầng", "Arimo Bold", 42.0, RGBColor(15, 23, 42), True)

    tb28 = find_shape(s2, "TextBox 28")
    if tb28: set_paragraph_text(tb28.text_frame.paragraphs[0], "Thách Thức Thực Tiễn", "Arimo Bold", 34.0, RGBColor(15, 23, 42), True)

    tb29 = find_shape(s2, "TextBox 29")
    if tb29: set_paragraph_text(tb29.text_frame.paragraphs[0], "Giải Pháp Nông Nghiệp Chính Xác", "Arimo Bold", 34.0, RGBColor(15, 23, 42), True)

    # Left box points
    tb30 = find_shape(s2, "TextBox 30")
    if tb30: set_paragraph_text(tb30.text_frame.paragraphs[0], "Bơm dinh dưỡng thủ công gây thiếu oxy, nghẹt và úng rễ.", "Inter", 21.0, RGBColor(71, 85, 105), False)

    tb31 = find_shape(s2, "TextBox 31")
    if tb31: set_paragraph_text(tb31.text_frame.paragraphs[0], "Chiếu sáng cố định gây lãng phí điện hoặc thiếu photon quang hợp.", "Inter", 21.0, RGBColor(71, 85, 105), False)

    tb32 = find_shape(s2, "TextBox 32")
    if tb32: set_paragraph_text(tb32.text_frame.paragraphs[0], "Nhiễu chạng vạng & phản hồi quang làm chập chờn relay, hỏng thiết bị.", "Inter", 21.0, RGBColor(71, 85, 105), False)

    # Right box points
    tb33 = find_shape(s2, "TextBox 33")
    if tb33: set_paragraph_text(tb33.text_frame.paragraphs[0], "Bơm tuần hoàn thích ứng ngày/đêm & sục oxy làm mát rễ khi quá nhiệt.", "Inter", 21.0, RGBColor(71, 85, 105), False)

    tb34 = find_shape(s2, "TextBox 34")
    if tb34: set_paragraph_text(tb34.text_frame.paragraphs[0], "Động cơ DLI 15.0 mol tự động tính toán & bù sáng chuẩn lúc 17h00.", "Inter", 21.0, RGBColor(71, 85, 105), False)

    tb35 = find_shape(s2, "TextBox 35")
    if tb35: set_paragraph_text(tb35.text_frame.paragraphs[0], "Bộ lọc số biên 15 mẫu & Hysteresis vi sai 25%-35% triệt tiêu nhiễu.", "Inter", 21.0, RGBColor(71, 85, 105), False)

    # ==========================================
    # SLIDE 3: Objectives
    # ==========================================
    s3 = prs.slides[2]
    tb20 = find_shape(s3, "TextBox 20")
    if tb20: set_paragraph_text(tb20.text_frame.paragraphs[0], "Mục Tiêu Đề Tài & Trọng Tâm Kỹ Thuật", "Arimo Bold", 45.0, RGBColor(15, 23, 42), True)

    tb21 = find_shape(s3, "TextBox 21")
    if tb21: set_paragraph_text(tb21.text_frame.paragraphs[0], "Nông Nghiệp Chính Xác", "Arimo Bold", 28.0, RGBColor(15, 23, 42), True)

    tb22 = find_shape(s3, "TextBox 22")
    if tb22: set_paragraph_text(tb22.text_frame.paragraphs[0], "Tự động hóa chu kỳ bơm dinh dưỡng & bù sáng theo chỉ số DLI quang sinh học.", "Inter", 19.5, RGBColor(71, 85, 105), False)

    tb23 = find_shape(s3, "TextBox 23")
    if tb23: set_paragraph_text(tb23.text_frame.paragraphs[0], "Xử Lý Biên & Chống Nhiễu", "Arimo Bold", 28.0, RGBColor(15, 23, 42), True)

    tb24 = find_shape(s3, "TextBox 24")
    if tb24: set_paragraph_text(tb24.text_frame.paragraphs[0], "Lọc số Moving Average 15 mẫu trên ESP32 & Hysteresis loại trừ rung relay.", "Inter", 19.5, RGBColor(71, 85, 105), False)

    tb25 = find_shape(s3, "TextBox 25")
    if tb25: set_paragraph_text(tb25.text_frame.paragraphs[0], "Giám Sát Thời Gian Thực", "Arimo Bold", 28.0, RGBColor(15, 23, 42), True)

    tb26 = find_shape(s3, "TextBox 26")
    if tb26: set_paragraph_text(tb26.text_frame.paragraphs[0], "Dashboard RTC đa múi giờ kết hợp điều khiển & nhận cảnh báo 2 chiều qua Telegram Bot.", "Inter", 19.5, RGBColor(71, 85, 105), False)

    # ==========================================
    # SLIDE 4: Task Assignment
    # ==========================================
    s4 = prs.slides[3]
    tb22_4 = find_shape(s4, "TextBox 22")
    if tb22_4: set_paragraph_text(tb22_4.text_frame.paragraphs[0], "Phân Công Chuyên Môn & Nhiệm Vụ Kỹ Thuật", "Arimo Bold", 45.0, RGBColor(15, 23, 42), True)

    tb24_4 = find_shape(s4, "TextBox 24")
    if tb24_4: set_paragraph_text(tb24_4.text_frame.paragraphs[0], "Kỹ sư Tầng 1 (Perception/Edge) & Tầng 2 (Network)", "Inter Bold", 19.0, RGBColor(15, 23, 42), True)

    tb26_4 = find_shape(s4, "TextBox 26")
    if tb26_4: set_paragraph_text(tb26_4.text_frame.paragraphs[0], "Kỹ sư Tầng 3 (Middleware) & Tầng 4 (Application)", "Inter Bold", 19.0, RGBColor(15, 23, 42), True)

    # Task bullets in groups
    g29 = find_shape(s4, "Group 29")
    if g29:
        cs = find_child_shape(g29, "TextBox 31")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Thiết kế mạch Wokwi & sơ đồ phần cứng chống phản hồi quang.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    g34 = find_shape(s4, "Group 34")
    if g34:
        cs = find_child_shape(g34, "TextBox 36")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Lập trình C++ ESP32: Bộ lọc trung bình trượt 15 mẫu ADC LDR.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    g39 = find_shape(s4, "Group 39")
    if g39:
        cs = find_child_shape(g39, "TextBox 41")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Cấu hình giao thức MQTT: Thiết kế Topic QoS, LWT & Keep-Alive.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    g44 = find_shape(s4, "Group 44")
    if g44:
        cs = find_child_shape(g44, "TextBox 46")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Xây dựng luồng Node-RED (56 nodes) & thuật toán Hysteresis 25%-35%.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    g49 = find_shape(s4, "Group 49")
    if g49:
        cs = find_child_shape(g49, "TextBox 51")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Lập trình động cơ DLI 15.0 mol & bộ định thời máy bơm thích ứng.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    g54 = find_shape(s4, "Group 54")
    if g54:
        cs = find_child_shape(g54, "TextBox 56")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Phát triển Web UI v2 RTC đa múi giờ & Telegram Bot 2 chiều.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    # ==========================================
    # SLIDE 5: 4-Layer Architecture
    # ==========================================
    s5 = prs.slides[4]
    tb20_5 = find_shape(s5, "TextBox 20")
    if tb20_5: set_paragraph_text(tb20_5.text_frame.paragraphs[0], "Kiến Trúc Hệ Thống IoT 4 Tầng Chuẩn Hóa", "Arimo Bold", 45.0, RGBColor(15, 23, 42), True)

    tb22_5 = find_shape(s5, "TextBox 22")
    if tb22_5: set_paragraph_text(tb22_5.text_frame.paragraphs[0], "Edge & Sensing", "Arimo Bold", 26.0, RGBColor(15, 23, 42), True)

    tb23_5 = find_shape(s5, "TextBox 23")
    if tb23_5: set_paragraph_text(tb23_5.text_frame.paragraphs[0], "Thu thập DHT22, lọc số 15 mẫu LDR, kích Relay bơm và đèn.", "Inter", 19.0, RGBColor(71, 85, 105), False)

    tb25_5 = find_shape(s5, "TextBox 25")
    if tb25_5: set_paragraph_text(tb25_5.text_frame.paragraphs[0], "Network", "Arimo Bold", 26.0, RGBColor(15, 23, 42), True)

    tb26_5 = find_shape(s5, "TextBox 26")
    if tb26_5: set_paragraph_text(tb26_5.text_frame.paragraphs[0], "MQTT Broker bảo mật, QoS 0/1, cơ chế LWT báo trạng thái.", "Inter", 19.0, RGBColor(71, 85, 105), False)

    tb28_5 = find_shape(s5, "TextBox 28")
    if tb28_5: set_paragraph_text(tb28_5.text_frame.paragraphs[0], "Middleware", "Arimo Bold", 26.0, RGBColor(15, 23, 42), True)

    tb29_5 = find_shape(s5, "TextBox 29")
    if tb29_5: set_paragraph_text(tb29_5.text_frame.paragraphs[0], "Node-RED trung tâm: Hysteresis, DLI Engine, Pump Scheduler.", "Inter", 19.0, RGBColor(71, 85, 105), False)

    tb31_5 = find_shape(s5, "TextBox 31")
    if tb31_5: set_paragraph_text(tb31_5.text_frame.paragraphs[0], "Application", "Arimo Bold", 26.0, RGBColor(15, 23, 42), True)

    tb32_5 = find_shape(s5, "TextBox 32")
    if tb32_5: set_paragraph_text(tb32_5.text_frame.paragraphs[0], "Web Dashboard RTC đa múi giờ & Telegram Bot điều khiển 2 chiều.", "Inter", 19.0, RGBColor(71, 85, 105), False)

    # ==========================================
    # SLIDE 6: Uplink & Downlink Pipeline
    # ==========================================
    s6 = prs.slides[5]
    tb4_6 = find_shape(s6, "TextBox 4")
    if tb4_6: set_paragraph_text(tb4_6.text_frame.paragraphs[0], "Sơ Đồ Luồng Truyền Dữ Liệu Uplink & Downlink", "Arimo Bold", 42.0, RGBColor(15, 23, 42), True)

    tb5_6 = find_shape(s6, "TextBox 5")
    if tb5_6:
        # Increase width slightly so text fits cleanly
        tb5_6.width = Inches(7.3)
        tf = tb5_6.text_frame
        tf.word_wrap = True
        
        # Paragraph 0: Uplink
        p0 = tf.paragraphs[0]
        p0.text = ""
        r0 = p0.add_run()
        r0.text = "Uplink (Dữ liệu biên lên hệ thống):\n"
        r0.font.name = "Inter Bold"
        r0.font.size = Pt(21.0)
        r0.font.bold = True
        r0.font.color.rgb = RGBColor(5, 150, 105)
        
        r1 = p0.add_run()
        r1.text = "DHT22, LDR (DSP Lọc 15 mẫu) → ESP32 → MQTT Broker (esp32/dht22/temperature, esp32/ldr/light, esp32/status) → Node-RED Logic Engine → Web Dashboard & Cảnh báo Telegram."
        r1.font.name = "Inter"
        r1.font.size = Pt(19.5)
        r1.font.color.rgb = RGBColor(15, 23, 42)

        # Paragraph 1: Downlink
        p1 = tf.paragraphs[1] if len(tf.paragraphs) > 1 else tf.add_paragraph()
        p1.text = ""
        r2 = p1.add_run()
        r2.text = "\nDownlink (Điều khiển & Cấu hình):\n"
        r2.font.name = "Inter Bold"
        r2.font.size = Pt(21.0)
        r2.font.bold = True
        r2.font.color.rgb = RGBColor(5, 150, 105)
        
        r3 = p1.add_run()
        r3.text = "Web Dashboard / Telegram Bot → Node-RED (DLI, Hysteresis, Timezone) → MQTT Broker (esp32/relay/pump, esp32/relay/grow_light) → ESP32 → Kích hoạt Máy Bơm dung dịch & Đèn Grow."
        r3.font.name = "Inter"
        r3.font.size = Pt(19.5)
        r3.font.color.rgb = RGBColor(15, 23, 42)

        # Clear any extraneous paragraphs
        for p_extra in tf.paragraphs[2:]:
            p_extra.text = ""
        r3.text = "Web Dashboard / Telegram Bot → Node-RED (DLI, Hysteresis, Timezone) → MQTT Broker (esp32/relay/pump, esp32/relay/grow_light) → ESP32 → Kích hoạt Máy Bơm dung dịch & Đèn Grow."
        r3.font.name = "Inter"
        r3.font.size = Pt(19.5)
        r3.font.color.rgb = RGBColor(15, 23, 42)

    # ==========================================
    # SLIDE 7: Hardware & Software Table
    # ==========================================
    s7 = prs.slides[6]
    tb3_7 = find_shape(s7, "TextBox 3")
    if tb3_7: set_paragraph_text(tb3_7.text_frame.paragraphs[0], "DANH MỤC TRANG THIẾT BỊ", "Arimo Bold", 18.0, RGBColor(15, 23, 42), True)

    tb4_7 = find_shape(s7, "TextBox 4")
    if tb4_7: set_paragraph_text(tb4_7.text_frame.paragraphs[0], "Phần Cứng Thực Nghiệm & Nền Tảng Phần Mềm", "Arimo Bold", 45.0, RGBColor(15, 23, 42), True)

    table_shape = find_shape(s7, "Table 2")
    if table_shape and table_shape.has_table:
        tbl = table_shape.table
        table_data = [
            ["STT", "Linh Kiện & Công Nghệ", "Vai Trò & Thông Số Kỹ Thuật", "Phân Tầng IoT"],
            ["01", "ESP32-WROOM-32", "Vi điều khiển trung tâm, Wi-Fi 2.4GHz, bộ lọc số DSP 15 mẫu", "Tầng 1 (Perception/Edge)"],
            ["02", "Cảm biến DHT22", "Đo nhiệt độ (-40 đến 80°C) và độ ẩm không khí (0-100% RH)", "Tầng 1 (Input Sensor)"],
            ["03", "Cảm biến quang trở LDR", "Đo cường độ sáng %, kèm ống chắn quang chống phản hồi đèn", "Tầng 1 (Input Sensor)"],
            ["04", "Máy bơm chìm mini 5V", "Tuần hoàn dung dịch dinh dưỡng & sục khí oxy cho rễ rau", "Tầng 1 (Actuator)"],
            ["05", "Relay & LED Grow quang hợp", "Chiếu sáng bổ sung phổ Full-Spectrum hỗ trợ quang hợp", "Tầng 1 (Actuator)"],
            ["06", "MQTT Broker (HiveMQ)", "Trung chuyển bản tin Pub/Sub thời gian thực, QoS, cơ chế LWT", "Tầng 2 (Transport)"],
            ["07", "Node-RED & Telegram Bot", "Động cơ DLI 15.0 mol, Hysteresis 25-35%, RTC đa múi giờ, Bot 2 chiều", "Tầng 3 & 4 (Middleware/App)"]
        ]
        for r_idx, row in enumerate(tbl.rows):
            for c_idx, cell in enumerate(row.cells):
                txt = table_data[r_idx][c_idx]
                p = cell.text_frame.paragraphs[0]
                if r_idx == 0:
                    set_paragraph_text(p, txt, "Inter Bold", 21.0, RGBColor(15, 23, 42), True)
                else:
                    if c_idx == 1:
                        set_paragraph_text(p, txt, "Inter Bold", 19.0, RGBColor(15, 23, 42), True)
                    elif c_idx == 3:
                        set_paragraph_text(p, txt, "Inter Bold", 19.0, RGBColor(59, 130, 246), True)
                    else:
                        set_paragraph_text(p, txt, "Inter", 19.0, RGBColor(71, 85, 105), False)

    # ==========================================
    # SLIDE 8: Hardware Design & Physical Anti-Noise
    # ==========================================
    s8 = prs.slides[7]
    tb12_8 = find_shape(s8, "TextBox 12")
    if tb12_8: set_paragraph_text(tb12_8.text_frame.paragraphs[0], "HARDWARE DESIGN", "Arimo Bold", 18.0, RGBColor(15, 23, 42), True)

    tb13_8 = find_shape(s8, "TextBox 13")
    if tb13_8: set_paragraph_text(tb13_8.text_frame.paragraphs[0], "Sơ Đồ Đấu Nối Mạch & Kỹ Thuật Chống Nhiễu Vật Lý", "Arimo Bold", 42.0, RGBColor(15, 23, 42), True)

    tb14_8 = find_shape(s8, "TextBox 14")
    if tb14_8: set_paragraph_text(tb14_8.text_frame.paragraphs[0], "DHT22 (GPIO 4): Đọc dữ liệu số chuẩn xác chu kỳ 2s, kéo trở Pull-up ổn định.", "Inter Bold", 24.0, RGBColor(15, 23, 42), True)

    tb15_8 = find_shape(s8, "TextBox 15")
    if tb15_8: set_paragraph_text(tb15_8.text_frame.paragraphs[0], "LDR (GPIO 34 ADC1): Tránh nhiễu Wi-Fi RF, nắp che quang triệt tiêu Feedback Loop.", "Inter Bold", 24.0, RGBColor(15, 23, 42), True)

    tb16_8 = find_shape(s8, "TextBox 16")
    if tb16_8: set_paragraph_text(tb16_8.text_frame.paragraphs[0], "Relay 2 kênh (GPIO 18, 19): Cách ly quang Optocoupler chống xung ngược từ máy bơm.", "Inter Bold", 24.0, RGBColor(15, 23, 42), True)

    tb17_8 = find_shape(s8, "TextBox 17")
    if tb17_8: set_paragraph_text(tb17_8.text_frame.paragraphs[0], "Nguồn cấp phân tách 5V/3.3V: Tụ lọc nguồn chống sụt áp tức thời khi đóng ngắt relay.", "Inter Bold", 24.0, RGBColor(15, 23, 42), True)

    # ==========================================
    # SLIDE 9: System Logic (4 Pillars)
    # ==========================================
    s9 = prs.slides[8]
    tb36_9 = find_shape(s9, "TextBox 36")
    if tb36_9: set_paragraph_text(tb36_9.text_frame.paragraphs[0], "SYSTEM LOGIC", "Arimo Bold", 18.0, RGBColor(15, 23, 42), True)

    tb37_9 = find_shape(s9, "TextBox 37")
    if tb37_9:
        tb37_9.width = Inches(10.0)
        set_paragraph_text(tb37_9.text_frame.paragraphs[0], "4 Trụ Cột Thuật Toán Vận Hành Toàn Diện", "Arimo Bold", 42.0, RGBColor(15, 23, 42), True)

    def set_logic_item(tb, title, desc):
        tb.width = Inches(9.5)
        p = tb.text_frame.paragraphs[0]
        p.text = ""
        r0 = p.add_run()
        r0.text = title + " "
        r0.font.name = "Inter Bold"
        r0.font.size = Pt(21.5)
        r0.font.bold = True
        r0.font.color.rgb = RGBColor(15, 23, 42)
        
        r1 = p.add_run()
        r1.text = desc
        r1.font.name = "Inter"
        r1.font.size = Pt(20.0)
        r1.font.color.rgb = RGBColor(71, 85, 105)

    tb10_9 = find_shape(s9, "TextBox 10")
    if tb10_9: set_logic_item(tb10_9, "1. Lọc số tầng biên (Edge DSP):", "ESP32 lấy mẫu ADC LDR 15 lần (Moving Average Filter), làm mịn xung nhiễu trước khi gửi MQTT.")

    tb11_9 = find_shape(s9, "TextBox 11")
    if tb11_9: set_logic_item(tb11_9, "2. Lọc trễ vi sai (Hysteresis Band):", "Ngưỡng kép 25% (Đêm/Thiếu sáng) - 35% (Ngày/Đủ sáng), loại trừ 100% rung lắc relay lúc chạng vạng.")

    tb12_9 = find_shape(s9, "TextBox 12")
    if tb12_9: set_logic_item(tb12_9, "3. Động cơ DLI Quang Sinh Học:", "Tích lũy photon mục tiêu 15.0 mol/m², 17h00 tự động kiểm toán bù sáng đèn Grow, 00h00 reset ngày mới.")

    tb13_9 = find_shape(s9, "TextBox 13")
    if tb13_9: set_logic_item(tb13_9, "4. Điều khiển Bơm Lai Thích Ứng:", "Ban ngày bơm 15p/nghỉ 15p, ban đêm giãn x1.5; tự động sục khí giải nhiệt khẩn cấp khi nhiệt độ > 32°C.")

    # ==========================================
    # SLIDE 10: Layer 1 (Sensing & Physical)
    # ==========================================
    s10 = prs.slides[9]
    tb12_10 = find_shape(s10, "TextBox 12")
    if tb12_10: set_paragraph_text(tb12_10.text_frame.paragraphs[0], "SENSING & PHYSICAL", "Arimo Bold", 18.0, RGBColor(15, 23, 42), True)

    tb13_10 = find_shape(s10, "TextBox 13")
    if tb13_10: set_paragraph_text(tb13_10.text_frame.paragraphs[0], "Tầng 1: Thu Thập & Xử Lý Tín Hiệu Tầng Biên", "Arimo Bold", 42.0, RGBColor(15, 23, 42), True)

    # 4 bullet boxes inside groups
    g16_10 = find_shape(s10, "Group 16")
    if g16_10:
        cs = find_child_shape(g16_10, "TextBox 18")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Lập trình C++ ESP32 với PlatformIO: Cấu hình GPIO & giao tiếp cảm biến.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    g21_10 = find_shape(s10, "Group 21")
    if g21_10:
        cs = find_child_shape(g21_10, "TextBox 23")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Bộ lọc trung bình trượt 15 mẫu (Moving Average Filter) làm mịn tín hiệu ADC.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    g26_10 = find_shape(s10, "Group 26")
    if g26_10:
        cs = find_child_shape(g26_10, "TextBox 28")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Cơ chế giám sát LWT (Last Will and Testament) báo trạng thái Online/Offline tức thì.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    g31_10 = find_shape(s10, "Group 31")
    if g31_10:
        cs = find_child_shape(g31_10, "TextBox 33")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Kích hoạt Relay máy bơm dung dịch dinh dưỡng và đèn LED Grow quang phổ đầy đủ.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    # ==========================================
    # SLIDE 11: Layer 2 & 3 (Network & Middleware)
    # ==========================================
    s11 = prs.slides[10]
    tb32_11 = find_shape(s11, "TextBox 32")
    if tb32_11: set_paragraph_text(tb32_11.text_frame.paragraphs[0], "NETWORK & MIDDLEWARE", "Arimo Bold", 18.0, RGBColor(15, 23, 42), True)

    tb33_11 = find_shape(s11, "TextBox 33")
    if tb33_11: set_paragraph_text(tb33_11.text_frame.paragraphs[0], "Tầng 2 & 3: Mạng Truyền Thông & Lõi Xử Lý Node-RED", "Arimo Bold", 42.0, RGBColor(15, 23, 42), True)

    g12_11 = find_shape(s11, "Group 12")
    if g12_11:
        cs = find_child_shape(g12_11, "TextBox 14")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Duy trì luồng truyền thông MQTT hai chiều với QoS đảm bảo độ tin cậy dữ liệu cao.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    g17_11 = find_shape(s11, "Group 17")
    if g17_11:
        cs = find_child_shape(g17_11, "TextBox 19")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Lõi Node-RED phân tán gồm 56 nodes xử lý luồng sự kiện phi đồng bộ.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    g22_11 = find_shape(s11, "Group 22")
    if g22_11:
        cs = find_child_shape(g22_11, "TextBox 24")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Thuật toán vi sai Hysteresis 25%-35% chống chập chờn relay khi trời có mây.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    g27_11 = find_shape(s11, "Group 27")
    if g27_11:
        cs = find_child_shape(g27_11, "TextBox 29")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Bộ lập lịch bơm thích ứng Ngày/Đêm và động cơ DLI quang sinh học 15.0 mol.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    # ==========================================
    # SLIDE 12: Layer 4 (Application & UI)
    # ==========================================
    s12 = prs.slides[11]
    tb39_12 = find_shape(s12, "TextBox 39")
    if tb39_12: set_paragraph_text(tb39_12.text_frame.paragraphs[0], "APPLICATION & LOGIC", "Arimo Bold", 18.0, RGBColor(15, 23, 42), True)

    tb40_12 = find_shape(s12, "TextBox 40")
    if tb40_12: set_paragraph_text(tb40_12.text_frame.paragraphs[0], "Tầng 4: Giao Diện Giám Sát Web & Trợ Lý Telegram", "Arimo Bold", 42.0, RGBColor(15, 23, 42), True)

    g12_12 = find_shape(s12, "Group 12")
    if g12_12:
        cs = find_child_shape(g12_12, "TextBox 14")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Trực quan hóa Real-time: Gauge đo lường chuẩn xác & Area Chart toàn dải giám sát.", "Inter", 19.5, RGBColor(71, 85, 105), False)

    g17_12 = find_shape(s12, "Group 17")
    if g17_12:
        cs = find_child_shape(g17_12, "TextBox 19")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Đồng hồ RTC thời gian thực đa múi giờ: Hỗ trợ Việt Nam (GMT+7), Tokyo, UTC.", "Inter", 19.5, RGBColor(71, 85, 105), False)

    g22_12 = find_shape(s12, "Group 22")
    if g22_12:
        cs = find_child_shape(g22_12, "TextBox 24")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Trình chỉnh giờ linh hoạt: Cho phép tua/đặt mốc thời gian để kiểm thử kịch bản.", "Inter", 19.5, RGBColor(71, 85, 105), False)

    g27_12 = find_shape(s12, "Group 27")
    if g27_12:
        cs = find_child_shape(g27_12, "TextBox 29")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Công tắc điều khiển Bơm & Đèn: Ghi đè thủ công (Manual) và đồng bộ trạng thái.", "Inter", 19.5, RGBColor(71, 85, 105), False)

    g34_12 = find_shape(s12, "Group 34")
    if g34_12:
        cs = find_child_shape(g34_12, "TextBox 36")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Trợ lý Telegram Bot (@vuonrau_nhom1_iot_bot): Điều khiển 2 chiều & cảnh báo 24/7.", "Inter", 19.5, RGBColor(71, 85, 105), False)

    # ==========================================
    # SLIDE 13: Anomaly Scenarios & Fail-Safe
    # ==========================================
    s13 = prs.slides[12]
    tb26_13 = find_shape(s13, "TextBox 26")
    if tb26_13: set_paragraph_text(tb26_13.text_frame.paragraphs[0], "Xử Lý Sự Cố Bất Thường & Cơ Chế Fail-Safe", "Arimo Bold", 45.0, RGBColor(15, 23, 42), True)

    g18_13 = find_shape(s13, "Group 18")
    if g18_13:
        cs = find_child_shape(g18_13, "TextBox 20")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Quá Nhiệt Môi Trường (> 32°C)", "Arimo Bold", 26.0, RGBColor(15, 23, 42), True)

    g23_13 = find_shape(s13, "Group 23")
    if g23_13:
        cs = find_child_shape(g23_13, "TextBox 25")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Mất Kết Nối Thiết Bị (Offline)", "Arimo Bold", 26.0, RGBColor(15, 23, 42), True)

    tb27_13 = find_shape(s13, "TextBox 27")
    if tb27_13:
        tb27_13.width = Inches(8.5)
        set_paragraph_text(tb27_13.text_frame.paragraphs[0], "Khi nhiệt độ > 32°C: Hệ thống lập tức kích hoạt chu kỳ bơm khẩn cấp sục khí làm mát rễ, đồng thời gửi tin nhắn cảnh báo đỏ tức thì qua Telegram Bot.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    tb28_13 = find_shape(s13, "TextBox 28")
    if tb28_13:
        tb28_13.width = Inches(8.5)
        set_paragraph_text(tb28_13.text_frame.paragraphs[0], "Cơ chế MQTT LWT phát hiện mất kết nối ngay lập tức: Dashboard chuyển trạng thái báo động, ngắt lệnh rủi ro để bảo vệ an toàn toàn bộ hệ thống.", "Inter", 20.0, RGBColor(71, 85, 105), False)

    # ==========================================
    # SLIDE 14: Progress & Results
    # ==========================================
    s14 = prs.slides[13]
    tb24_14 = find_shape(s14, "TextBox 24")
    if tb24_14: set_paragraph_text(tb24_14.text_frame.paragraphs[0], "BÁO CÁO TÌNH TRẠNG", "Arimo Bold", 18.0, RGBColor(15, 23, 42), True)

    tb25_14 = find_shape(s14, "TextBox 25")
    if tb25_14: set_paragraph_text(tb25_14.text_frame.paragraphs[0], "Tiến Độ Toàn Diện & Kết Quả Thực Nghiệm", "Arimo Bold", 45.0, RGBColor(15, 23, 42), True)

    g28_14 = find_shape(s14, "Group 28")
    if g28_14:
        cs = find_child_shape(g28_14, "TextBox 30")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Giai đoạn 1: Đã hoàn thành (100%)", "Arimo Bold", 26.0, RGBColor(4, 120, 87), True)

    tb31_14 = find_shape(s14, "TextBox 31")
    if tb31_14: set_paragraph_text(tb31_14.text_frame.paragraphs[0], "Thiết kế mạch Wokwi chuẩn xác, cấu hình chân GPIO và mạch bảo vệ cách ly quang.", "Inter", 21.0, RGBColor(4, 120, 87), False)

    tb32_14 = find_shape(s14, "TextBox 32")
    if tb32_14: set_paragraph_text(tb32_14.text_frame.paragraphs[0], "Lập trình Firmware C++ ESP32 tích hợp bộ lọc DSP Moving Average 15 mẫu ADC.", "Inter", 21.0, RGBColor(4, 120, 87), False)

    tb33_14 = find_shape(s14, "TextBox 33")
    if tb33_14: set_paragraph_text(tb33_14.text_frame.paragraphs[0], "Hạ tầng mạng MQTT hai chiều tốc độ cao, hỗ trợ LWT và tự động khôi phục kết nối.", "Inter", 21.0, RGBColor(4, 120, 87), False)

    g36_14 = find_shape(s14, "Group 36")
    if g36_14:
        cs = find_child_shape(g36_14, "TextBox 38")
        if cs: set_paragraph_text(cs.text_frame.paragraphs[0], "Giai đoạn 2: Đã hoàn thiện & Nghiệm thu (100%)", "Arimo Bold", 26.0, RGBColor(180, 83, 9), True)

    tb39_14 = find_shape(s14, "TextBox 39")
    if tb39_14: set_paragraph_text(tb39_14.text_frame.paragraphs[0], "Hoàn thiện Node-RED 56 nodes tích hợp Hysteresis 25%-35% & động cơ DLI 15.0 mol.", "Inter", 21.0, RGBColor(180, 83, 9), False)

    tb40_14 = find_shape(s14, "TextBox 40")
    if tb40_14: set_paragraph_text(tb40_14.text_frame.paragraphs[0], "Dashboard Web v2 tích hợp đồng hồ RTC đa múi giờ & trình chỉnh giờ kiểm thử.", "Inter", 21.0, RGBColor(180, 83, 9), False)

    tb41_14 = find_shape(s14, "TextBox 41")
    if tb41_14: set_paragraph_text(tb41_14.text_frame.paragraphs[0], "Tích hợp trợ lý Telegram Bot (@vuonrau_nhom1_iot_bot) điều khiển 2 chiều mượt mà.", "Inter", 21.0, RGBColor(180, 83, 9), False)

    tb42_14 = find_shape(s14, "TextBox 42")
    if tb42_14:
        tb42_14.width = Inches(18.0)
        set_paragraph_text(tb42_14.text_frame.paragraphs[0], "Đo lường hiệu quả: Giảm 95% rung nhiễu ADC, tiết kiệm ~35% điện năng chiếu sáng nhờ DLI.", "Inter", 21.0, RGBColor(180, 83, 9), False)

    # ==========================================
    # SLIDE 15: Demo Scenario & Verification
    # ==========================================
    s15 = prs.slides[14]
    tb9_15 = find_shape(s15, "TextBox 9")
    if tb9_15: set_paragraph_text(tb9_15.text_frame.paragraphs[0], "Kịch Bản Trình Diễn Hệ Thống & Video Nghiệm Thu", "Arimo Bold", 45.0, RGBColor(15, 23, 42), True)

    tb10_15 = find_shape(s15, "TextBox 10")
    if tb10_15:
        set_paragraph_text(tb10_15.text_frame.paragraphs[0], "1. Giám sát Dashboard & Lọc số LDR 15 mẫu  |  2. Chỉnh giờ đến 17h00 kiểm toán DLI bù sáng quang sinh học\n3. Giả lập quá nhiệt (> 32°C) kích hoạt bơm khẩn cấp & báo Telegram  |  4. Ra lệnh điều khiển 2 chiều qua Telegram Bot", "Inter", 22.0, RGBColor(71, 85, 105), False)

    tb11_15 = find_shape(s15, "TextBox 11")
    if tb11_15: set_paragraph_text(tb11_15.text_frame.paragraphs[0], "Quét mã QR để trải nghiệm Telegram Bot hoặc xem Video Demo", "Inter Bold", 17.0, RGBColor(15, 23, 42), True)

    # ==========================================
    # SLIDE 16: Closing & Q&A
    # ==========================================
    s16 = prs.slides[15]
    tb4_16 = find_shape(s16, "TextBox 4")
    if tb4_16: set_paragraph_text(tb4_16.text_frame.paragraphs[0], "Chân Thành Cảm Ơn", "Arimo Bold", 72.0, RGBColor(255, 255, 255), True)

    tb5_16 = find_shape(s16, "TextBox 5")
    if tb5_16: set_paragraph_text(tb5_16.text_frame.paragraphs[0], "Cảm ơn Thầy ThS. Võ Hoàng Hải và các bạn đã chú ý theo dõi phần trình bày của Nhóm 1!", "Inter", 25.0, RGBColor(167, 243, 208), False)

    tb6_16 = find_shape(s16, "TextBox 6")
    if tb6_16:
        tb6_16.width = Inches(8.0)
        tb6_16.left = Inches(6.0)
        set_paragraph_text(tb6_16.text_frame.paragraphs[0], "Hỏi & Đáp (Q&A) - Sẵn Sàng Trả Lời Câu Hỏi", "Arimo Bold", 32.0, RGBColor(255, 255, 255), True)

    # Save presentation
    prs.save(output_pptx)
    print(f"Presentation updated successfully and saved to {output_pptx}!")

if __name__ == "__main__":
    update_presentation()
