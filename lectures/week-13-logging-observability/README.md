# Week 13: Centralized Logging & Error Tracking

## 🎯 วัตถุประสงค์การเรียนรู้
* เข้าใจแนวคิด ทฤษฎี และสถาปัตยกรรมสำคัญของหัวข้อประจำสัปดาห์
* สามารถนำองค์ความรู้ไปประยุกต์ใช้ในการทดลองปฏิบัติการ (Hands-on Lab) ได้ทันที

## 📚 หัวข้อการบรรยาย
1. **ทำไมการรีโมต SSH เข้าไปอ่าน log ไฟล์บนเครื่องเซิร์ฟเวอร์จึงใช้ไม่ได้ในยุค Cloud/Microservices**
2. **12-Factor App Guideline: Treat logs as event streams**
3. **Structured Logging (JSON) และความสำคัญของการใส่ Correlation ID / Trace ID**
4. **สถาปัตยกรรม Centralized Logging: Google Cloud Logging และ Grafana Loki**
5. **การออกแบบ Alerting Policy และการลดปัญหา Alert Fatigue**

## 💬 คำถามชวนคิดในห้องเรียน (Discussion Question)
> *"Alert Fatigue คืออะไร และเราจะมีแนวทางในการตั้งค่า Alert อย่างไรไม่ให้รบกวนเวลาพักผ่อนของ On-call Engineer โดยไม่จำเป็น?"*

## 🔗 แหล่งศึกษาเพิ่มเติม
- สไลด์ประกอบการสอนประจำสัปดาห์ (ดูได้ใน MS Teams)
- คู่มือปฏิบัติการที่เกี่ยวข้อง: [เข้าสู่หน้า Labs](../../labs/)
