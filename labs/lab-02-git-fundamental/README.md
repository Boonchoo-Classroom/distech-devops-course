# Lab 02: Git Fundamentals & Local Repository
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจโครงสร้างการทำงาน 3 สถานะของ Git (Working Directory, Staging Area, Repository)
2. ใช้คำสั่งพื้นฐานในการควบคุมเวอร์ชันของซอฟต์แวร์ได้คล่องแคล่ว
3. สามารถเชื่อมโยง Local Repository กับ Remote Repository บน GitHub ได้

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. สร้าง Local Git Repository
```bash
# สร้างโฟลเดอร์สำหรับทำแล็บ
mkdir devops-lab02
cd devops-lab02

# สั่งเริ่มต้น Git repository
git init
```

### 2. วงจรการเปลี่ยนแปลงไฟล์ (Working Directory -> Staging -> Commit)
```bash
# 1. สร้างไฟล์เริ่มต้น
echo "# My First DevOps Project" > README.md

# 2. ตรวจสอบสถานะ
git status

# 3. นำไฟล์เข้า Staging Area
git add README.md

# 4. บันทึกประวัติเวอร์ชัน (Commit)
git commit -m "feat: initial commit with README"

# 5. ตรวจดูประวัติ
git log --oneline
```

### 3. การใช้งาน `.gitignore`
สร้างไฟล์ `.gitignore` เพื่อป้องกันไฟล์ขยะหรือไฟล์ Sensitive ไม่ให้ถูกบันทึกลงในระบบ Git:
```bash
echo "node_modules/" >> .gitignore
echo ".env" >> .gitignore
echo "*.log" >> .gitignore

git add .gitignore
git commit -m "chore: add .gitignore rules"
```

### 4. เชื่อมต่อและ Push ขึ้น Remote GitHub Repository
1. ไปที่ GitHub สร้าง New Repository ชื่อ `devops-lab02` (ไม่ต้องติ๊กเลือก README)
2. เชื่อมต่อ Local กับ Remote:
   ```bash
   git remote add origin git@github.com:<YOUR_USERNAME>/devops-lab02.git
   git branch -M main
   git push -u origin main
   ```

---

## 📝 งานที่ต้องส่ง (Submission)
ส่งลิงก์ GitHub Repository `devops-lab02` ของนิสิต ซึ่งต้องมีประวัติการ Commit อย่างน้อย 3 ครั้งที่มี Commit Message ชัดเจนตามรูปแบบ Conventional Commits (เช่น `feat:`, `chore:`, `fix:`)
