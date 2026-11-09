# Lab 12: Application Monitoring with Prometheus & Grafana
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจหลักการของ Time-Series Metrics และ Pull-based Scraping ของ Prometheus
2. รัน Prometheus และ Grafana ผ่าน Docker Compose เพื่อเก็บ Metrics ของระบบ
3. สร้าง Dashboard บน Grafana เพื่อติดตาม Request Count, Latency, และ Memory Usage

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. โครงสร้างไฟล์
สร้างไฟล์ `monitoring/prometheus.yml`:
```yaml
global:
  scrape_interval: 5s

scrape_configs:
  - job_name: 'devops-api'
    metrics_path: '/metrics'
    static_configs:
      - targets: ['api:8080']
```

ไฟล์ `docker-compose.monitoring.yml`:
```yaml
version: '3.8'

services:
  prometheus:
    image: prom/prometheus:v2.49.1
    container_name: devops-prometheus
    volumes:
      - ./monitoring/prometheus.yml:/etc/prometheus/prometheus.yml
    ports:
      - "9090:9090"
    networks:
      - monitoring-network

  grafana:
    image: grafana/grafana:10.3.3
    container_name: devops-grafana
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin
    networks:
      - monitoring-network

networks:
  monitoring-network:
    driver: bridge
```

### 2. รันและตั้งค่า Dashboard
1. สั่งรัน:
   ```bash
   docker compose -f docker-compose.monitoring.yml up -d
   ```
2. เปิดเบราว์เซอร์เข้าสู่ Grafana ที่ `http://localhost:3000` (User: `admin` / Password: `admin`)
3. ไปที่ **Connections -> Data sources -> Add data source** เลือก **Prometheus**
   - URL: `http://prometheus:9090`
   - กด **Save & test**
4. ไปที่ **Dashboards -> New Dashboard -> Add visualization**
   - ใส่ PromQL Query: เช่น `rate(http_requests_total[1m])` หรือ `process_resident_memory_bytes`
   - ปรับแต่ง Visualization เป็น Time series Graph

---

## 📝 งานที่ต้องส่ง (Submission)
ถ่ายภาพหน้าจอ Grafana Dashboard ที่แสดงกราฟ Metrics ของระบบที่มีการเปลี่ยนแปลงข้อมูลอย่างชัดเจน
