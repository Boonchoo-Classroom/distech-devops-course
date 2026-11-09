# Lab 13: Centralized Logging & Error Tracking
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจหลักการเขียน Structured Logging (JSON Logs) สำหรับ Containerized Apps
2. สืบค้นและกรองข้อมูล Log ด้วย Google Cloud Logging (Logs Explorer) หรือ Grafana Loki
3. ตั้งค่า Alert Notification แจ้งเตือนเมื่อเกิด HTTP 500 หรือ System Crash

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. การเขียน Structured Logging ใน Application
เมื่อรันบน Container และ Cloud Run ไม่ควรเขียน log ลงไฟล์ แต่ควรพิมพ์ออก `stdout` / `stderr` ในรูปแบบ JSON:
```python
import logging
import json
import sys

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "severity": record.levelname,
            "message": record.getMessage(),
            "logger": record.name,
            "timestamp": self.formatTime(record, self.datefmt)
        }
        return json.dumps(log_record)

handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter())
logger = logging.getLogger("devops-app")
logger.setLevel(logging.INFO)

# ใช้งาน
logger.info("Application started successfully")
logger.error("Failed to process transaction: database timeout")
```

### 2. สืบค้น Log บน Google Cloud Logs Explorer
1. ไปที่ **Google Cloud Console -> Logging -> Logs Explorer**
2. เลือก Resource: `Cloud Run Revision` และเลือก Service ของตนเอง
3. ทดลองเขียน Query เพื่อกรองหาเฉพาะ Error:
   ```text
   resource.type="cloud_run_revision"
   severity >= ERROR
   ```
4. ทดลองยิง Request แปลกปลอมที่ทำให้แอป Error แล้วดู Log ที่เด้งขึ้นมาแบบ Real-time (Stream logs)

### 3. การสร้าง Alerting Policy
1. คลิก **Create Alert** จากหน้า Logs Explorer
2. กำหนดเงื่อนไข: เมื่อพบคำว่า `"Internal Server Error"` มากกว่า 5 ครั้งใน 5 นาที
3. ตั้งช่องทางการแจ้งเตือน: Email หรือส่ง Webhook ไปยัง Discord / Slack

---

## 📝 งานที่ต้องส่ง (Submission)
ถ่ายภาพหน้าจอ Logs Explorer ที่แสดงผลการ Query คัดกรองเฉพาะ Error Log ที่จำลองขึ้นมา พร้อมแสดงรายละเอียดใน JSON payload
