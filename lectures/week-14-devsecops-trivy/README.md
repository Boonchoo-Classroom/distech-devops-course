# Week 14: DevSecOps (Security in CI/CD Pipeline)

## 🎯 วัตถุประสงค์การเรียนรู้
* เข้าใจแนวคิด ทฤษฎี และสถาปัตยกรรมสำคัญของหัวข้อประจำสัปดาห์
* สามารถนำองค์ความรู้ไปประยุกต์ใช้ในการทดลองปฏิบัติการ (Hands-on Lab) ได้ทันที

## 📚 หัวข้อการบรรยาย
1. **แนวคิด Shift-Left Security: ดึงความปลอดภัยเข้ามาตั้งแต่ขั้นตอนการเขียนโค้ด**
2. **ภัยคุกคามยอดนิยมใน DevOps: Secret Inadvertently Committed, Compromised Base Image, Vulnerable Dependencies**
3. **เครื่องมือ DevSecOps: SAST (Static Analysis), DAST (Dynamic Analysis), SCA (Software Composition Analysis)**
4. **การตรวจจับ Secret ใน Git ด้วย Gitleaks**
5. **การสแกนหาช่องโหว่ CVEs ใน Docker Image ด้วย Trivy และการบล็อก Build ใน GitHub Actions**

## 💬 คำถามชวนคิดในห้องเรียน (Discussion Question)
> *"ถ้าเราเผลอ commit รหัสผ่านหรือ API Key ลงใน Git ไปแล้ว แม้จะลบออกใน commit ถัดไป ทำไมถึงยังถือว่าไม่ปลอดภัย?"*

## 🔗 แหล่งศึกษาเพิ่มเติม
- สไลด์ประกอบการสอนประจำสัปดาห์ (ดูได้ใน MS Teams)
- คู่มือปฏิบัติการที่เกี่ยวข้อง: [เข้าสู่หน้า Labs](../../labs/)
