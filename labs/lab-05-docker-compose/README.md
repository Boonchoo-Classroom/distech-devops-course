# Lab 05: Multi-Container Orchestration with Docker Compose
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. สามารถเขียนไฟล์ `docker-compose.yml` เพื่อจัดการ Service หลายตัวร่วมกันได้
2. เข้าใจการทำงานของ Container Networking และการส่งผ่าน Environment Variables
3. จัดการ Data Persistence ผ่าน Docker Volumes เพื่อไม่ให้ข้อมูลสูญหายเมื่อหยุด Container

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. โครงสร้างไฟล์
สร้างไฟล์ `docker-compose.yml` ในโฟลเดอร์โปรเจกต์:
```yaml
version: '3.8'

services:
  database:
    image: postgres:15-alpine
    container_name: devops-postgres
    environment:
      POSTGRES_USER: devops_user
      POSTGRES_PASSWORD: secretpassword
      POSTGRES_DB: devops_db
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    networks:
      - app-network

  api:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: devops-api
    depends_on:
      - database
    environment:
      DATABASE_HOST: database
      DATABASE_PORT: 5432
      DATABASE_USER: devops_user
      DATABASE_PASSWORD: secretpassword
      DATABASE_NAME: devops_db
    ports:
      - "8080:8080"
    networks:
      - app-network

volumes:
  postgres_data:
    driver: local

networks:
  app-network:
    driver: bridge
```

### 2. คำสั่งควบคุม Docker Compose
```bash
# 1. สั่งรันทุก Service ในโหมด background และสั่ง build image ใหม่
docker compose up -d --build

# 2. ตรวจสอบสถานะ Service ทั้งหมด
docker compose ps

# 3. ดู Logs รวม หรือดูเฉพาะ service
docker compose logs -f api

# 4. ทดสอบเข้าไปใน Container database เพื่อเช็คฐานข้อมูล
docker compose exec database psql -U devops_user -d devops_db -c "\dt"

# 5. สั่งหยุดและทำลายคอนเทนเนอร์ (ข้อมูลใน volume ยังอยู่)
docker compose down
```

---

## 📝 งานที่ต้องส่ง (Submission)
ถ่ายภาพหน้าจอแสดงผลลัพธ์:
1. `docker compose ps` แสดง Service ทั้ง `api` และ `database` รันสถานะ `Up` (healthy)
2. ผลลัพธ์ของการเข้าใช้งาน API ที่ติดต่อกับฐานข้อมูลได้สำเร็จ
