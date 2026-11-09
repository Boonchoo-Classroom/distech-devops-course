# Week 10: Infrastructure as Code (IaC) with Terraform

## 🎯 วัตถุประสงค์การเรียนรู้
* เข้าใจแนวคิด ทฤษฎี และสถาปัตยกรรมสำคัญของหัวข้อประจำสัปดาห์
* สามารถนำองค์ความรู้ไปประยุกต์ใช้ในการทดลองปฏิบัติการ (Hands-on Lab) ได้ทันที

## 📚 หัวข้อการบรรยาย
1. **ปัญหาของ ClickOps (การคลิกสร้าง Infra ผ่านหน้าเว็บคอนโซล)**
2. **Declarative vs Imperative: ทำไม Terraform ถึงเป็น Declarative**
3. **Terraform Core Lifecycle: init ➡️ plan ➡️ apply ➡️ destroy**
4. **Terraform State File: หน้าที่ความสำคัญ และการจัดการ Remote State (GCS Bucket)**
5. **การสร้าง Reusable Infrastructure ด้วย Variables, Outputs, และ Providers**

## 💬 คำถามชวนคิดในห้องเรียน (Discussion Question)
> *"ทำไมเราจึงห้ามแก้ไขหรือลบ Cloud Resource ด้วยมือผ่าน Web Console หาก Resource นั้นถูกจัดการด้วย Terraform?"*

## 🔗 แหล่งศึกษาเพิ่มเติม
- สไลด์ประกอบการสอนประจำสัปดาห์ (ดูได้ใน MS Teams)
- คู่มือปฏิบัติการที่เกี่ยวข้อง: [เข้าสู่หน้า Labs](../../labs/)
