# Lab 08: Google Cloud Platform (GCP) & Cloud Run Deployment
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. ติดตั้งและตั้งค่าการใช้งาน Google Cloud SDK (`gcloud` CLI)
2. สร้าง Google Artifact Registry เพื่อจัดเก็บ Container Images
3. ทำการ Deploy Container ไปยัง Google Cloud Run ด้วยคำสั่ง Command-Line

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. เข้าใช้งานและตั้งค่า GCP ผ่าน CLI
```bash
# 1. ล็อกอินเข้า Google Cloud
gcloud auth login

# 2. ตั้งค่า Project ID ที่ต้องการใช้งาน
gcloud config set project <YOUR_GCP_PROJECT_ID>

# 3. กำหนด Region เริ่มต้น (เช่น asia-southeast1 สำหรับสิงคโปร์ ใกล้ไทยที่สุด)
gcloud config set run/region asia-southeast1
```

### 2. เปิดใช้งาน Google Cloud APIs ที่จำเป็น
```bash
gcloud services enable \
  run.googleapis.com \
  artifactregistry.googleapis.com \
  cloudbuild.googleapis.com
```

### 3. สร้าง Artifact Registry Repository
```bash
gcloud artifacts repositories create devops-repo \
  --repository-format=docker \
  --location=asia-southeast1 \
  --description="Docker repository for DevOps course"
```

### 4. Build และ Push Image ขึ้น Artifact Registry
```bash
# กำหนด Tag ของ Image ให้ตรงกับ Artifact Registry URL
export IMAGE_URL=asia-southeast1-docker.pkg.dev/<YOUR_GCP_PROJECT_ID>/devops-repo/sample-api:v1

# สั่ง Submit Build ผ่าน Cloud Build โดยตรง
gcloud builds submit --tag $IMAGE_URL .
```

### 5. Deploy Image ขึ้น Google Cloud Run
```bash
gcloud run deploy sample-api \
  --image $IMAGE_URL \
  --platform managed \
  --region asia-southeast1 \
  --allow-unauthenticated \
  --port 8080
```
เมื่อคำสั่งทำงานเสร็จ จะได้รับ **Service URL** (เช่น `https://sample-api-xxxx.a.run.app`) ซึ่งมี HTTPS เปิดใช้งานให้อัตโนมัติทันที!

---

## 📝 งานที่ต้องส่ง (Submission)
1. ส่งลิงก์ Service URL บน Cloud Run ที่สามารถเปิดเข้าใช้งานได้จริงผ่านอินเทอร์เน็ต
2. ถ่ายภาพหน้าจอหน้า Google Cloud Run Console แสดงสถานะ Service สีเขียว (Ready)
