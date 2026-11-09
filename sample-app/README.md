# DevOps Sample Application (Python FastAPI)

โปรเจกต์ตัวอย่างสำหรับใช้ประกอบการเรียนวิชา 03659331-66 ใช้ในการฝึกเขียน Dockerfile, Docker Compose, GitHub Actions (CI/CD), และ Deploy สู่ Google Cloud Run

---

## 🚀 วิธีการทดสอบรันในเครื่อง (Local Development)

### 1. รันโดยตรงด้วย Python
```bash
# 1. สร้าง Virtual Environment
python3 -m venv venv
source venv/bin/activate  # บน Windows ใช้: venv\Scripts\activate

# 2. ติดตั้ง Dependencies
pip install -r requirements.txt

# 3. รัน Unit Test
pytest tests/ -v

# 4. สตาร์ตเซิร์ฟเวอร์
uvicorn src.main:app --reload --port 8080
```
เปิดเบราว์เซอร์ไปที่: `http://localhost:8080` หรือ `http://localhost:8080/docs` (Swagger UI)

---

### 2. รันด้วย Docker
```bash
# 1. Build Image
docker build -t devops-sample-app:latest .

# 2. Run Container
docker run -d -p 8080:8080 --name my-app devops-sample-app:latest

# 3. ดู Logs
docker logs -f my-app
```

---

### 3. รันด้วย Docker Compose
```bash
docker compose up -d --build
```
ตรวจสอบสถานะ:
```bash
docker compose ps
docker compose down
```
