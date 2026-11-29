# Lab 08: Google Cloud Platform (GCP) & Cloud Run Deployment (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. ติดตั้งและตั้งค่าการใช้งาน Google Cloud SDK (`gcloud` CLI) บนระบบปฏิบัติการ Windows
2. สร้าง Google Artifact Registry เพื่อจัดเก็บ Container Images บน Cloud
3. สั่ง Build และ Deploy Container ขึ้นสู่ Google Cloud Run ผ่าน PowerShell
4. เข้าใจความแตกต่างของไวยากรณ์ Command-Line บน Windows PowerShell เช่น ตัวแปร `$env:VAR` และการขึ้นบรรทัดใหม่ด้วย Backtick (``` ` ```)

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. ติดตั้งและล็อกอิน Google Cloud SDK บน Windows
1. **ติดตั้ง Google Cloud CLI บน Windows:**
   เปิด PowerShell แล้วสั่งผ่าน winget:
   ```powershell
   winget install Google.CloudSDK
   ```
   *(หรือดาวน์โหลดตัวติดตั้ง Google Cloud SDK Installer สำหรับ Windows จาก [https://cloud.google.com/sdk/docs/install-windows](https://cloud.google.com/sdk/docs/install-windows))*
2. ปิดและเปิด Windows Terminal (PowerShell) ใหม่เพื่อให้ระบบโหลด PATH
3. **ล็อกอินและตั้งค่าโปรเจกต์:**
   ```powershell
   # ล็อกอินผ่านหน้าต่างเบราว์เซอร์
   gcloud auth login

   # กำหนด Project ID ที่ได้รับแจกในชั้นเรียน
   $env:GCP_PROJECT_ID = "<YOUR_GCP_PROJECT_ID>"
   gcloud config set project $env:GCP_PROJECT_ID

   # ตั้งค่า Default Region เป็นสิงคโปร์ (asia-southeast1 ใกล้ไทย ค่า Latency ต่ำสุด)
   gcloud config set run/region asia-southeast1
   ```

---

### 2. เปิดใช้งาน Google Cloud APIs ที่จำเป็น
> [!IMPORTANT]
> **เคล็ดลับไวยากรณ์ PowerShell บน Windows:**
> * ใน Linux/macOS จะใช้เครื่องหมาย Backslash (`\`) สำหรับตัดบรรทัดคำสั่งที่ยาว
> * แต่ใน **Windows PowerShell** จะต้องใช้เครื่องหมาย **Backtick (``` ` ```)** ซึ่งอยู่ที่ปุ่มแป้นพิมพ์มุมซ้ายบนใต้ปุ่ม `Esc`

รันคำสั่งเปิด Service APIs:
```powershell
gcloud services enable `
  run.googleapis.com `
  artifactregistry.googleapis.com `
  cloudbuild.googleapis.com
```

---

### 3. สร้าง Artifact Registry Repository บน GCP
สร้าง Docker Repository สำหรับจัดเก็บ Container Image บน Google Cloud:
```powershell
gcloud artifacts repositories create devops-repo `
  --repository-format=docker `
  --location=asia-southeast1 `
  --description="Docker repository for DevOps course"
```

---

### 4. Build และ Push Image ขึ้น Artifact Registry
เราจะใช้ **Google Cloud Build** ซึ่งทำหน้าที่เป็น Serverless Builder บน Cloud ช่วยให้เครื่อง Windows ของเราไม่ต้องเปลือง CPU ในการคอมไพล์:

```powershell
# 1. กำหนดชื่อเต็มของ Container Image ในตัวแปรสภาพแวดล้อมของ PowerShell
$env:IMAGE_URL = "asia-southeast1-docker.pkg.dev/$env:GCP_PROJECT_ID/devops-repo/sample-api:v1"

# 2. สั่งส่ง Source Code จากเครื่อง Windows ขึ้นไป Build บน Cloud
gcloud builds submit --tag $env:IMAGE_URL .
```
* รอจนกระทั่ง Cloud Build แสดงสถานะ `SUCCESS`

---

### 5. Deploy Image ขึ้นสู่ Google Cloud Run
สั่ง Deploy อิมเมจที่อยู่บน Artifact Registry ให้กลายเป็น Web Service บน Cloud Run:

```powershell
gcloud run deploy sample-api `
  --image $env:IMAGE_URL `
  --platform managed `
  --region asia-southeast1 `
  --allow-unauthenticated `
  --port 8080
```

เมื่อคำสั่งทำงานเสร็จ จะได้รับ **Service URL** (เช่น `https://sample-api-xxxx.asia-southeast1.run.app`)

---

### 6. ทดสอบเรียกใช้งาน Service บน Cloud
ทดสอบผ่าน PowerShell หรือเปิดในเบราว์เซอร์ของ Windows:
```powershell
# ดึง Service URL มาเก็บในตัวแปรอัตโนมัติ
$SERVICE_URL = (gcloud run services describe sample-api --platform managed --region asia-southeast1 --format 'value(status.url)')

# ทดสอบยิง Request ด้วย PowerShell
Invoke-RestMethod $SERVICE_URL

# หรือสั่งให้เปิดเบราว์เซอร์อัตโนมัติ
Start-Process $SERVICE_URL
```

---

## 📝 งานที่ต้องส่ง (Submission)
1. ส่งลิงก์ Live Service URL บน Cloud Run ที่เปิดเข้าใช้งานได้จริงผ่านอินเทอร์เน็ต
2. ถ่ายภาพหน้าจอ Google Cloud Console หน้า Cloud Run แสดงสถานะสีเขียว (Ready) และหน้ารายละเอียดของ Service
