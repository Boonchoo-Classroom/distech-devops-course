# Lab 06: Continuous Integration (CI) with GitHub Actions
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจโครงสร้างของ GitHub Actions (Workflows, Events, Jobs, Steps, Runners)
2. เขียน Automated Workflow เพื่อรัน Code Linter และ Unit Tests โดยอัตโนมัติ
3. ตั้งค่า Branch Protection Rule เพื่อป้องกันการ Merge โค้ดที่ Test ไม่ผ่านเข้า `main`

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. สร้างโฟลเดอร์สำหรับ GitHub Actions Workflow
ใน Repository โปรเจกต์ สร้างไฟล์ `.github/workflows/ci.yml`:
```yaml
name: Continuous Integration (CI)

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]

jobs:
  lint-and-test:
    runs-on: ubuntu-latest

    steps:
      - name: 1. Checkout Source Code
        uses: actions/checkout@v4

      - name: 2. Set up Python 3.11
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
          cache: "pip"

      - name: 3. Install Dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install flake8 pytest

      - name: 4. Code Quality & Syntax Check (Flake8)
        run: |
          # หยุดรันทันทีถ้าพบข้อผิดพลาดระดับ syntax error
          flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics

      - name: 5. Run Automated Unit Tests (Pytest)
        run: |
          pytest tests/ -v
```

### 2. ทดสอบ Pipeline บน GitHub
1. Commit และ Push ไฟล์ `.github/workflows/ci.yml` ขึ้น GitHub:
   ```bash
   git add .github/workflows/ci.yml
   git commit -m "ci: add automated lint and unit testing workflow"
   git push origin main
   ```
2. ไปที่หน้า GitHub Repository คลิกแท็บ **Actions** เพื่อสังเกตการณ์การทำงานของ Job แบบ Real-time
3. ทดลองสร้าง Branch ใหม่ แล้วจงใจเขียน Unit Test ให้พัง (Fail test assertion) แล้วเปิด PR เพื่อดูว่า GitHub Actions แจ้งเตือนสีแดง (Failed) อย่างไร

### 3. ตั้งค่า Branch Protection Rules
1. ไปที่ **Settings -> Branches -> Add branch protection rule**
2. ใส่ Branch name pattern: `main`
3. ติ๊กเลือก:
   - `Require a pull request before merging`
   - `Require status checks to pass before merging` -> ค้นหาและเลือก check: `lint-and-test`
4. กด Save Changes

---

## 📝 งานที่ต้องส่ง (Submission)
1. ส่งลิงก์ GitHub Actions Run ที่แสดงสถานะผ่าน (สีเขียว ✔)
2. ถ่ายภาพหน้าจอของ Pull Request ที่แสดง Status Check จาก GitHub Actions
