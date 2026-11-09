# Lab 04: Containerization Essentials with Docker
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจความแตกต่างระหว่าง Container และ Virtual Machine
2. เขียน `Dockerfile` เพื่อบรรจุ Web API ลงใน Container Image ได้อย่างถูกต้อง
3. สั่ง Build, Run, จัดการ Port Forwarding, และตรวจสอบสถานะของ Container ได้

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. โครงสร้างไฟล์สำหรับ Lab นี้
สร้างโฟลเดอร์และไฟล์ดังนี้:
```text
docker-lab/
├── app.py
├── requirements.txt
├── Dockerfile
└── .dockerignore
```

ไฟล์ `requirements.txt`:
```text
fastapi>=0.110.0
uvicorn[standard]>=0.28.0
```

ไฟล์ `app.py`:
```python
from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def home():
    return {
        "status": "online",
        "container_id": os.getenv("HOSTNAME", "unknown"),
        "message": "Hello from inside the Docker Container!"
    }
```

### 2. เขียน `Dockerfile`
```dockerfile
# ใช้ Base Image ขนาดเล็ก
FROM python:3.11-slim

# กำหนด Working Directory
WORKDIR /app

# คัดลอกและติดตั้ง Dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# คัดลอกโค้ด
COPY app.py .

# กำหนด Port
EXPOSE 8080

# คำสั่งเริ่มต้น
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]
```

### 3. Build & Run Docker Container
```bash
# 1. Build Image
docker build -t my-first-api:v1 .

# 2. ตรวจสอบว่า Image ถูกสร้างเรียบร้อย
docker images

# 3. สตาร์ต Container แบบ Background (-d) พร้อม Map Port 8080 จากโฮสต์ไปคอนเทนเนอร์
docker run -d -p 8080:8080 --name my-running-api my-first-api:v1

# 4. ทดสอบเรียกใช้งานผ่าน curl หรือเปิดเบราว์เซอร์ http://localhost:8080
curl http://localhost:8080/

# 5. ดู Log ภายใน Container
docker logs -f my-running-api

# 6. หยุดและลบ Container
docker stop my-running-api
docker rm my-running-api
```

---

## 📝 งานที่ต้องส่ง (Submission)
1. ส่งไฟล์ `Dockerfile` ที่เขียนขึ้น
2. ถ่ายภาพหน้าจอ Terminal แสดงผลลัพธ์ของ `docker ps` และการเรียก `curl http://localhost:8080/`
