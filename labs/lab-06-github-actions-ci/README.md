# Lab 06: Continuous Integration (CI) with GitHub Actions (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจโครงสร้างของ GitHub Actions (Workflows, Events, Jobs, Steps, Runners)
2. ทดสอบรัน Code Linter (Flake8) และ Automated Unit Tests (Pytest) บนเครื่อง Windows ก่อนส่งโค้ด
3. เขียนไฟล์ Automated Workflow เพื่อให้ GitHub ตรวจสอบคุณภาพโค้ดบนคลาวด์ทุกครั้งที่มีการ Push หรือเปิด PR
4. ตั้งค่า Branch Protection Rule เพื่อป้องกันการ Merge โค้ดที่ Test ไม่ผ่านเข้ากิ่ง `main`

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. ทดสอบรัน Linter และ Unit Tests บนเครื่อง Windows ก่อน (Pre-commit Testing)
ก่อนจะเขียน CI Workflow ขึ้น GitHub นิสิตควรทดสอบเครื่องมือบนเครื่อง Windows ของตนเองก่อน เพื่อความมั่นใจว่าโค้ดและเทสต์ทำงานได้ถูกต้อง

เปิด Windows Terminal (PowerShell) ในโฟลเดอร์โปรเจกต์:
```powershell
# 1. สร้างและเปิดใช้งาน Python Virtual Environment บน Windows
python -m venv .venv
.venv\Scripts\Activate.ps1

# หากมีข้อผิดพลาดเรื่อง script execution ให้รัน:
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 2. ติดตั้งเครื่องมือทดสอบ
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install flake8 pytest

# 3. รัน Linter ตรวจสอบมาตรฐานการเขียนโค้ด
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics

# 4. รัน Unit Tests
pytest tests/ -v
```

---

### 2. สร้างไฟล์ GitHub Actions Workflow
สร้างโฟลเดอร์และไฟล์ `.github/workflows/ci.yml` ในโปรเจกต์:
```powershell
mkdir -p .github/workflows
code .github/workflows/ci.yml
```

ใส่เนื้อหาลงในไฟล์ `.github/workflows/ci.yml`:
```yaml
name: Continuous Integration (CI)

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]

jobs:
  lint-and-test:
    name: Code Quality & Automated Tests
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
          # ตรวจสอบไวยากรณ์และหยุดการทำงานทันทีหากพบ Syntax Error หรือตัวแปรไม่ได้นิยาม
          flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics

      - name: 5. Run Automated Unit Tests (Pytest)
        run: |
          pytest tests/ -v
```

---

### 3. Push ขึ้น GitHub และสังเกตการณ์ Workflow
เปิด PowerShell แล้วรันคำสั่ง:
```powershell
git add .github/workflows/ci.yml
git commit -m "ci: add automated lint and unit testing workflow"
git push origin main
```

1. ไปที่หน้า GitHub Repository คลิกแท็บ **Actions**
2. คลิกดู Workflow `Continuous Integration (CI)` ที่เพิ่งถูก Trigger
3. สังเกตการทำงานทีละ Step ตั้งแต่ Checkout, Setup Python, Install Dependencies จนถึงรัน Pytest จนขึ้นเครื่องหมายถูกสีเขียว (Success)

---

### 4. ทดลองจำลองกรณี CI พัง (Failing Test) และตั้งค่า Branch Protection
1. สร้าง Branch ใหม่ใน PowerShell:
   ```powershell
   git checkout -b test/simulate-failure
   ```
2. แก้ไขโค้ดใน `tests/test_main.py` เช่น จงใจเปลี่ยนคำตอบให้ผิด (Assertion Failure เช่น `assert response.status_code == 500`)
3. Commit และ Push ขึ้น GitHub:
   ```powershell
   git add tests/test_main.py
   git commit -m "test: simulate failing test assertion"
   git push -u origin test/simulate-failure
   ```
4. เปิด Pull Request บน GitHub จะสังเกตเห็นว่า Workflow ทำงานและขึ้นเครื่องหมายกากบาทสีแดง (Failed)
5. **ตั้งค่า Branch Protection Rule บน GitHub:**
   - ไปที่ **Settings -> Branches -> Add branch protection rule**
   - Branch name pattern: `main`
   - ติ๊กเลือก:
     - `Require a pull request before merging`
     - `Require status checks to pass before merging` ➡️ ค้นหาและเลือก check: `lint-and-test`
   - กด **Create** หรือ **Save Changes**
   - กลับไปดูหน้า PR จะพบว่าปุ่ม **Merge** ถูกล็อกไม่ให้กดจนกว่าจะแก้โค้ดให้ Test ผ่าน!

---

## 📝 งานที่ต้องส่ง (Submission)
1. ส่งลิงก์ GitHub Actions Run ที่แสดงสถานะผ่านสำเร็จ (สีเขียว ✔)
2. ถ่ายภาพหน้าจอ Pull Request ที่ถูกระบบ Branch Protection บล็อกไว้เมื่อ Test ไม่ผ่าน (สีแดง ❌)
