# Lab 09: Continuous Deployment (CD) Pipeline with GitHub Actions & GCP
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจกระบวนการทำ Continuous Deployment (CD) แบบอัตโนมัติ
2. เชื่อมต่อ GitHub Actions กับ Google Cloud อย่างปลอดภัยผ่าน Workload Identity Federation (WIF)
3. เมื่อโค้ดถูก Merge เข้าสู่ Branch `main` ระบบจะทำการ Build และ Deploy ขึ้น Google Cloud Run ทันทีแบบ Zero-Downtime

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. การตั้งค่า Workload Identity Federation (WIF) บน GCP
การใช้ WIF ปลอดภัยกว่าการโหลด Service Account JSON Key มาเก็บไว้ใน GitHub Secrets เพราะใช้ Token ชั่วคราว (OpenID Connect: OIDC)

```bash
# 1. สร้าง Service Account สำหรับ GitHub Actions
gcloud iam service-accounts create github-cd-runner \
  --display-name="GitHub Actions CD Runner"

# 2. ให้สิทธิ์ที่จำเป็นในการ Deploy Cloud Run และเขียน Artifact Registry
gcloud projects add-iam-policy-binding <YOUR_GCP_PROJECT_ID> \
  --member="serviceAccount:github-cd-runner@<YOUR_GCP_PROJECT_ID>.iam.gserviceaccount.com" \
  --role="roles/run.admin"

gcloud projects add-iam-policy-binding <YOUR_GCP_PROJECT_ID> \
  --member="serviceAccount:github-cd-runner@<YOUR_GCP_PROJECT_ID>.iam.gserviceaccount.com" \
  --role="roles/artifactregistry.writer"

gcloud projects add-iam-policy-binding <YOUR_GCP_PROJECT_ID> \
  --member="serviceAccount:github-cd-runner@<YOUR_GCP_PROJECT_ID>.iam.gserviceaccount.com" \
  --role="roles/iam.serviceAccountUser"
```

*(หมายเหตุ: ในคาบเรียน อาจารย์จะมีสคริปต์ช่วยเซ็ต WIF Pool ให้นิสิตใช้งานได้ทันที)*

### 2. นำค่าไปใส่ใน GitHub Repository Secrets
ไปที่ **GitHub -> Settings -> Secrets and variables -> Actions** และสร้าง Secrets:
* `GCP_PROJECT_ID`: รหัส Project บน Google Cloud
* `WIF_PROVIDER`: ค่า Provider ID ของ Workload Identity
* `WIF_SERVICE_ACCOUNT`: อีเมลของ Service Account ที่สร้างไว้

### 3. ตรวจสอบไฟล์ `.github/workflows/cd.yml`
ตรวจสอบและปรับปรุงไฟล์ CD Workflow ตามตัวอย่างในโฟลเดอร์ `sample-app/.github/workflows/cd.yml`

### 4. ทดสอบ End-to-End Pipeline
1. แก้ไขข้อความใน `src/main.py` เช่น ปรับเวอร์ชันเป็น `"2.0.0"`
2. Commit และ Push ขึ้น branch `main`
3. สังเกตการณ์ GitHub Actions แท็บ Actions ดู Job `deploy` ทำงาน
4. เมื่อเสร็จสิ้น รีเฟรชหน้าเว็บ Cloud Run URL จะพบว่าข้อความและเวอร์ชันอัปเดตเป็นเวอร์ชันใหม่ทันทีโดยระบบไม่ล่ม (Zero-Downtime Rolling Update)

---

## 📝 งานที่ต้องส่ง (Submission)
1. ส่งลิงก์ GitHub Actions CD Run ที่สำเร็จ
2. ส่ง Live Cloud Run URL พร้อมระบุเวอร์ชันใหม่ที่เพิ่งถูก deploy ผ่านอัตโนมัติ
