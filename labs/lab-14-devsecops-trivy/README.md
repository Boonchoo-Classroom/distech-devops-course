# Lab 14: DevSecOps & Security Scanning in CI/CD Pipeline
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจแนวคิด **Shift-Left Security** ในวงจร DevOps
2. ติดตั้งและใช้งานเครื่องมือตรวจจับรหัสผ่านหลุด (Secret Detection ด้วย Gitleaks)
3. ตรวจสอบช่องโหว่ความปลอดภัยของ Container Image ด้วย Trivy ก่อนปล่อยสู่ Production

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. ทดสอบสแกนหา Secret รั่วไหลด้วย Gitleaks
สร้างไฟล์ `.github/workflows/security.yml`:
```yaml
name: DevSecOps Security Scan

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]

jobs:
  gitleaks:
    name: 1. Secret Scanning (Gitleaks)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Run Gitleaks
        uses: gitleaks/gitleaks-action@v2
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}

  trivy-scan:
    name: 2. Container Vulnerability Scan (Trivy)
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Code
        uses: actions/checkout@v4

      - name: Build Local Image for Scanning
        run: |
          docker build -t app-to-scan:latest .

      - name: Run Trivy Vulnerability Scanner
        uses: aquasecurity/trivy-action@master
        with:
          image-ref: 'app-to-scan:latest'
          format: 'table'
          exit-code: '1' # ถ้าพบช่องโหว่ระดับ CRITICAL ให้ Pipeline ล้มเหลวทันที
          ignore-unfixed: true
          vuln-type: 'os,library'
          severity: 'CRITICAL,HIGH'
```

### 2. ทดลองแก้ปัญหาช่องโหว่
1. หาก Trivy ตรวจพบแพ็กเกจที่มีช่องโหว่ CRITICAL ให้ทำการอัปเกรด Base Image ใน Dockerfile (เช่น จาก `python:3.9` เป็น `python:3.11-slim`)
2. อัปเดตเวอร์ชัน Library ใน `requirements.txt` ที่มีช่องโหว่
3. Push การเปลี่ยนแปลงขึ้นใหม่จนกระทั่ง Pipeline Security Scan แสดงผลผ่าน (สีเขียว ✔)

---

## 📝 งานที่ต้องส่ง (Submission)
1. ส่งผลลัพธ์การรัน Trivy Scan จากหน้า GitHub Actions Console
2. สรุปรายงานสั้นๆ ว่าในโปรเจกต์พบกี่ช่องโหว่ (CVEs) และทำการแก้ไขอย่างไร
