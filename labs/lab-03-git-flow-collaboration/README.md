# Lab 03: Git Collaboration, Branching & Pull Requests
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจและประยุกต์ใช้การแตกกิ่ง (Branching Strategy: Feature Branch)
2. สร้าง Pull Request (PR) และทำการ Review โค้ดของเพื่อนร่วมทีม
3. จัดการและแก้ไขปัญหาการชนกันของโค้ด (Merge Conflict) ได้ถูกต้อง

---

## 📋 กิจกรรมการเรียนรู้ (จับคู่ 2 คน: นิสิต A และ นิสิต B)

### ขั้นตอนที่ 1: การแตก Feature Branch
นิสิต A เชิญ นิสิต B เป็น Collaborator บน GitHub Repository
ทั้งสองคน Clone โปรเจกต์ลงเครื่อง:
```bash
git clone git@github.com:<OWNER>/devops-collab-lab.git
cd devops-collab-lab
```

สร้าง Branch ใหม่เพื่อพัฒนาฟีเจอร์ของตนเอง:
```bash
# นิสิต A สร้าง branch
git checkout -b feature/user-profile

# นิสิต B สร้าง branch
git checkout -b feature/auth-system
```

### ขั้นตอนที่ 2: สร้างการเปลี่ยนแปลงและ Push Branch
```bash
# แก้ไขโค้ดใน branch ตัวเอง
git add .
git commit -m "feat: implement initial user profile logic"
git push -u origin feature/user-profile
```

### ขั้นตอนที่ 3: เปิด Pull Request และทำการ Review
1. ไปที่ GitHub กดปุ่ม **Compare & pull request**
2. เขียนคำอธิบายสิ่งที่แก้ไข (PR Description)
3. กำหนด Reviewer ให้เพื่อนร่วมทีม
4. เพื่อนร่วมทีมเข้าไปดูแท็บ **Files changed** และคอมเมนต์แนะนำจุดปรับปรุง
5. เมื่อเห็นชอบให้กด **Approve** แล้วทำการ **Merge pull request**

### ขั้นตอนที่ 4: การจำลองและแก้ไข Merge Conflict
1. ให้นิสิตทั้งสองคนจงใจแก้ไขไฟล์เดียวกันที่บรรทัดเดียวกันใน Branch ของตนเอง
2. คนแรก Merge เข้าสู่ `main` สำเร็จ
3. คนที่สองเมื่อทำการ Merge จะเกิดข้อความเตือน **CONFLICT (content): Merge conflict in file...**
4. ใช้วิธีดึงโค้ดล่าสุดมาแก้ปัญหา:
   ```bash
   git checkout main
   git pull origin main
   git checkout feature/your-branch
   git merge main
   # เปิด VS Code เพื่อเลือก Current Change, Incoming Change หรือ Both
   git add .
   git commit -m "fix: resolve merge conflict between main and feature branch"
   git push origin feature/your-branch
   ```

---

## 📝 งานที่ต้องส่ง (Submission)
ส่งลิงก์ Pull Request บน GitHub ที่มี:
1. การ Review และ Approve จากเพื่อนร่วมคู่
2. ประวัติการแก้ไข Merge Conflict และ Merge สำเร็จเข้าสู่ Branch `main`
