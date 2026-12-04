# ข้อกำหนดโครงงานปฏิบัติการบูรณาการ 4 รายวิชา (Integrated Capstone Project Guidelines)
**หลักสูตรวิทยาศาสตรบัณฑิต สาขาวิชาวิทยาการและเทคโนโลยีดิจิทัล**  
**ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

**รายวิชาที่ร่วมบูรณาการ:**
1. การวิเคราะห์และออกแบบระบบ (System Analysis and Design: SAD)
2. การปฏิสัมพันธ์ระหว่างมนุษย์กับคอมพิวเตอร์ (Human-Computer Interaction: HCI)
3. การทดสอบซอฟต์แวร์ (Software Testing)
4. 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD) *(น้ำหนักคะแนนโครงงาน 30% ของคะแนนรวม)*

---

## 1. วัตถุประสงค์ของโครงงานบูรณาการ
เพื่อให้นิสิตได้ประสบการณ์การพัฒนาซอฟต์แวร์เสมือนการทำงานจริงในภาคอุตสาหกรรมตลอดวงจรชีวิตการพัฒนาซอฟต์แวร์ (End-to-End SDLC) ผ่านการสร้างซอฟต์แวร์ระบบเดียวกันที่ใช้ร่วมกันทั้ง 4 รายวิชา โดยเชื่อมโยงตั้งแต่การวิเคราะห์ความต้องการและการออกแบบสถาปัตยกรรม (SAD) การออกแบบประสบการณ์ผู้ใช้และส่วนติดต่อประสานงานหน้าบ้าน (HCI) การวางแผนและการทดสอบประกันคุณภาพซอฟต์แวร์ (Software Testing) ไปจนถึงการผสานโค้ด การสร้างคอนเทนเนอร์ การส่งมอบอัตโนมัติสู่ระบบคลาวด์ ความปลอดภัย และการเฝ้าระวังระบบ (DevOps & CI/CD)

```mermaid
flowchart LR
    A["1. SAD<br/>วิเคราะห์และออกแบบระบบ<br/>(SRS, UML, ERD, Architecture)"] --> B["2. HCI<br/>ออกแบบประสบการณ์และหน้าบ้าน<br/>(Persona, Prototype, UI, Usability)"]
    B --> C["3. Software Testing<br/>ประกันคุณภาพและทดสอบระบบ<br/>(Test Plan, Test Cases, Automated Tests)"]
    C --> D["4. DevOps & CI/CD<br/>ผสาน ส่งมอบ และปฏิบัติการ<br/>(Git Flow, Docker, CI/CD, Cloud, Security)"]
    D -. "Feedback & Defect Tracking" .-> A
```

### จุดเชื่อมโยงระหว่างรายวิชา
* **SAD -> HCI:** นำ Use Case, User Roles และ Business Flow ที่วิเคราะห์ในวิชา SAD มาเป็นฐานในการออกแบบ Information Architecture, Wireframe และหน้าจอการทำงานในวิชา HCI
* **SAD + HCI -> Software Testing:** นำข้อกำหนดระบบ (SRS) จากวิชา SAD และขั้นตอนการใช้งานหน้าจอ (User Flow) จากวิชา HCI มาออกแบบ Test Plan, Test Cases และชุดทดสอบอัตโนมัติ (Unit / Integration / E2E Tests)
* **Software Testing -> DevOps:** นำชุดทดสอบอัตโนมัติที่พัฒนาในวิชา Software Testing มาผูกเข้ากับ **GitHub Actions CI Pipeline** ของวิชา DevOps เพื่อรันตรวจสอบความถูกต้องอัตโนมัติทุกครั้งที่มีการเปิด Pull Request
* **HCI + SAD -> DevOps:** นำซอร์สโค้ดฝั่งหน้าบ้าน (Frontend) และหลังบ้าน (Backend + Database) มาบรรจุลง Container และส่งมอบขึ้นสู่ระบบคลาวด์ (Google Cloud Run) แบบอัตโนมัติผ่าน CD Pipeline

---

## 2. รูปแบบการทำงานและการแบ่งกลุ่ม
* **ขนาดกลุ่ม:** ทำงานเป็นกลุ่ม กลุ่มละ **4 - 5 คน** โดยใช้สมาชิกกลุ่มเดียวกันร่วมกันทั้ง 4 รายวิชา
* **กรณีนิสิตลงทะเบียนไม่ครบทั้ง 4 รายวิชา:** นิสิตยังคงร่วมทำงานในกลุ่มได้ โดยรับผิดชอบงานในส่วนที่สอดคล้องกับรายวิชาที่ตนเองลงทะเบียน และจะได้รับการประเมินผลเฉพาะในรายวิชาที่ลงทะเบียนเรียน ทั้งนี้กลุ่มต้องระบุขอบเขตความรับผิดชอบของสมาชิกแต่ละคนอย่างชัดเจนในเอกสาร `README.md`
* **การมีส่วนร่วมของสมาชิก:** สมาชิกทุกคนต้องมีหลักฐานการมีส่วนร่วมในทุกขั้นตอนที่เกี่ยวข้อง (ประวัติการ Commit โค้ด, การเปิดและตรวจสอบ Pull Request, การจัดทำเอกสาร, และการนำเสนอผลงาน) และจะมีการประเมินเพื่อนร่วมกลุ่ม (Peer Evaluation) เพื่อป้องกันปัญหาการไม่ร่วมรับผิดชอบงาน (Free-rider)

---

## 3. ขอบเขตทางเทคนิคและโครงสร้างคลังข้อมูลกลาง (Common Specifications)

### 3.1 ลักษณะของซอฟต์แวร์
* เป็น **Web Application แบบ Multi-Tier** (ประกอบด้วย Frontend, Backend API และ Database) ที่แก้ปัญหาจริงหรือตอบโจทย์กรณีศึกษาที่ได้รับอนุมัติจากผู้สอน
* รองรับผู้ใช้งานอย่างน้อย **2 บทบาทขึ้นไป** (เช่น ผู้ใช้งานทั่วไป และ ผู้ดูแลระบบ) พร้อมระบบยืนยันตัวตน (Authentication) และการจัดการสิทธิ์ (Authorization)
* มีโมดูลการทำงานหลัก (Core Business Features) อย่างน้อย **3 - 4 โมดูล** ที่ทำงานครบวงจร (CRUD และ Business Logic ที่เกี่ยวข้อง)

### 3.2 โครงสร้าง GitHub Repository กลาง (Single Source of Truth)
ทุกกลุ่มต้องใช้ GitHub Repository เดียวกันเป็นศูนย์กลางในการจัดเก็บเอกสารและซอร์สโค้ดของทั้ง 4 รายวิชา โดยกำหนดโครงสร้างโฟลเดอร์มาตรฐานดังนี้:

```text
project-repo/
├── README.md                  # ภาพรวมระบบ, สถาปัตยกรรม, คู่มือรัน Local, รายชื่อสมาชิกและบทบาท
├── docs/
│   ├── sad/                   # เอกสาร SRS, UML Diagrams, ER Diagram, Data Dictionary
│   ├── hci/                   # User Research, Persona, Figma Link, รายงาน Usability Testing
│   └── testing/               # Test Plan, Test Cases, Bug Report Summary, Test Summary Report
├── frontend/                  # ซอร์สโค้ดหน้าบ้าน (ออกแบบตามหลัก HCI) พร้อม Dockerfile
├── backend/                   # ซอร์สโค้ดหลังบ้านและฐานข้อมูล (ตามแบบ SAD) พร้อม Dockerfile
├── tests/                     # ชุดทดสอบอัตโนมัติ (Unit / API / Integration / E2E Tests)
├── docker-compose.yml         # ไฟล์รันระบบครบทุก Service บนเครื่องนักพัฒนา
└── .github/
    └── workflows/             # ไฟล์ CI, CD และ DevSecOps Pipelines
```

---

## 4. ข้อกำหนดและสิ่งที่ต้องส่งมอบแยกตามมุมมองของแต่ละรายวิชา (POV Requirements)

### 4.1 มุมมองวิชา System Analysis and Design (SAD)
มุ่งเน้นความถูกต้องของกระบวนการวิเคราะห์ปัญหา การออกแบบเชิงโครงสร้าง และความสอดคล้องกับระบบจริง
1. **เอกสารข้อกำหนดซอฟต์แวร์ (SRS):** ระบุที่มาของปัญหา ขอบเขตระบบ Functional Requirements และ Non-Functional Requirements ที่ตรวจสอบย้อนกลับได้
2. **แผนภาพวิเคราะห์และออกแบบ (System Models):**
   * Use Case Diagram และ Use Case Description ของฟังก์ชันหลัก
   * Activity Diagram หรือ Sequence Diagram แสดงลำดับการทำงานที่สำคัญ
   * Class Diagram และ ER Diagram (ผ่านการทำ Normalization ที่เหมาะสม) พร้อม Data Dictionary
   * System Architecture Diagram แสดงการเชื่อมต่อระหว่าง Frontend, Backend, Database และ Cloud
3. **ความสอดคล้องระหว่างแบบและระบบจริง:** โครงสร้างฐานข้อมูลและ API ในระบบจริงต้องตรงตามเอกสารออกแบบ หากมีการปรับเปลี่ยนระหว่างพัฒนาต้องอัปเดตเอกสารให้เป็นปัจจุบัน

### 4.2 มุมมองวิชา Human-Computer Interaction (HCI)
มุ่งเน้นการออกแบบประสบการณ์ผู้ใช้ (UX) ส่วนติดต่อประสานงาน (UI) ที่สวยงาม ใช้งานง่าย และผ่านการทดสอบกับผู้ใช้จริง
1. **การวิจัยผู้ใช้และโครงสร้างสารสนเทศ:** มี Persona, User Journey / User Flow และ Information Architecture ที่ตอบโจทย์กลุ่มเป้าหมาย
2. **ต้นแบบและการออกแบบหน้าบ้าน (Prototype & Visual Design):**
   * Wireframe และ Interactive Prototype (เช่น Figma) ที่มี Design System (ชุดสี ตัวอักษร ระยะห่าง และ Component) สม่ำเสมอ
   * พัฒนาส่วนหน้าบ้าน (Frontend) จริงให้ตรงตามต้นแบบที่ออกแบบไว้และรองรับ Responsive Design
3. **หลักการใช้งานง่าย (Usability Principles):** ออกแบบตามหลัก Nielsen's 10 Usability Heuristics มีการให้ผลตอบกลับ (Feedback) ที่ชัดเจน มีการป้องกันข้อผิดพลาด (Error Prevention) และคำนึงถึงการเข้าถึง (Accessibility)
4. **การทดสอบการใช้งานและการปรับปรุง (Usability Testing):** ดำเนินการทดสอบการใช้งานกับกลุ่มตัวอย่างจริง สรุปผลการประเมิน (Usability Report / Heuristic Evaluation) และแสดงหลักฐานการปรับปรุงหน้าบ้านจากข้อเสนอแนะของผู้ทดสอบ

### 4.3 มุมมองวิชา Software Testing
มุ่งเน้นการประกันคุณภาพซอฟต์แวร์ การออกแบบกรณีทดสอบอย่างเป็นระบบ และการตรวจสอบข้อผิดพลาด
1. **แผนการทดสอบและกรณีทดสอบ (Test Plan & Test Cases):**
   * จัดทำ Test Plan ระบุขอบเขต กลยุทธ์ ระดับการทดสอบ และเครื่องมือที่ใช้
   * ออกแบบ Test Cases ด้วยเทคนิคการทดสอบที่เหมาะสม (เช่น Equivalence Partitioning, Boundary Value Analysis) ครอบคลุมทั้งกรณีปกติ (Positive), กรณีข้อมูลผิดพลาด (Negative), และกรณีขอบเขต (Boundary)
2. **ชุดทดสอบอัตโนมัติ (Automated Testing Suite):**
   * พัฒนา Automated Unit Tests และ Integration / API Tests (หรือ E2E Tests) ที่สามารถรันได้จริงบนเครื่องและบน CI Pipeline
   * ครอบคลุม Business Logic สำคัญของระบบอย่างน้อย 10 กรณีทดสอบขึ้นไป พร้อมรายงานผล Code Coverage
3. **การบริหารจัดการข้อผิดพลาด (Defect Tracking):** บันทึกและติดตามข้อบกพร่องผ่าน **GitHub Issues** อย่างเป็นระบบ (ระบุขั้นตอนการทำซ้ำ ระดับความรุนแรง และเชื่อมโยงกับ Pull Request ที่แก้ไข)
4. **รายงานสรุปผลการทดสอบ (Test Summary Report):** สรุปอัตราการผ่าน/ไม่ผ่าน (Pass/Fail Rate) หลักฐานการรันชุดทดสอบ และสถานะข้อบกพร่องคงค้าง

### 4.4 มุมมองวิชา DevOps & CI/CD (03659331-66)
มุ่งเน้นวัฒนธรรมการทำงานร่วมกัน การสร้างท่อส่งอัตโนมัติ การส่งมอบขึ้นคลาวด์อย่างปลอดภัย และความเสถียรของระบบ
1. **Source Code Management (Git Flow):** บริหารจัดการโค้ดด้วย Feature Branches, Pull Requests, Code Reviews และตั้งค่า Branch Protection Rule บนกิ่ง `main`
2. **Containerization:** มี `Dockerfile` ตาม Best Practices (ขนาดเล็ก, Non-root user, Healthcheck) และมี `docker-compose.yml` ที่สามารถสั่งรันครบทั้งระบบบนเครื่อง Local ได้ในคำสั่งเดียว
3. **Continuous Integration (CI):** สร้าง GitHub Actions Workflow เพื่อรัน Code Linter และ Automated Tests (จากวิชา Software Testing) พร้อม Build และ Push Container Images ขึ้น Container Registry (GHCR หรือ Google Artifact Registry)
4. **Continuous Deployment (CD) & Cloud Infrastructure:** Deploy แอปพลิเคชันอัตโนมัติสู่ **Google Cloud Run** เมื่อ Merge เข้ากิ่ง `main` พร้อมจัดการ Secrets อย่างปลอดภัย (ห้าม Hardcode Credentials ลง Git เด็ดขาด) *(โบนัสเสริม: ใช้ Terraform ในการ Provision ทรัพยากร)*
5. **Observability & DevSecOps:**
   * มี Health Check Endpoint (`/healthz`) และสามารถตรวจสอบ Logs / Metrics ผ่าน Cloud Logging หรือ Monitoring Dashboard ได้
   * ผนวกเครื่องมือ Security Scanning (เช่น **Trivy** และ/หรือ **Gitleaks**) เข้าไว้ใน CI/CD Pipeline

---

## 5. แผนกำหนดส่งงานร่วมตลอดภาคการศึกษา (Integrated Milestones)

| ช่วงสัปดาห์ | Milestone | รายละเอียดสิ่งที่ส่งมอบ | รายวิชาที่ตรวจรับหลัก |
| :---: | :--- | :--- | :--- |
| **สัปดาห์ที่ 4 - 5** | **Milestone 1: Proposal & Design** | หัวข้อโครงงาน, เอกสาร SRS, แผนภาพ UML/ERD และโครงสร้าง GitHub Repository พร้อมกติกา Git Flow | SAD + DevOps |
| **สัปดาห์ที่ 7 - 8** | **Milestone 2: Prototype & Foundation** | Wireframe / Figma Prototype, แผนการทดสอบ (Test Plan) และ `docker-compose.yml` ที่รันระบบเริ่มต้นได้ | HCI + S/W Testing + DevOps |
| **สัปดาห์ที่ 11 - 12** | **Milestone 3: Mid-Project Integration** | ระบบหน้าบ้าน-หลังบ้านเชื่อมต่อกันได้, Automated Tests รันผ่านบน GitHub Actions CI และผล Usability Testing รอบแรก | ทุกวิชา (4 รายวิชา) |
| **สัปดาห์ที่ 15** | **Milestone 4: Joint Final Showcase** | นำเสนอผลงานร่วมกันครั้งเดียวต่อคณะกรรมการผู้สอนทั้ง 4 รายวิชา พร้อม Live Demo ระบบจริงบน Google Cloud Run และส่งมอบเอกสารฉบับสมบูรณ์ทั้งหมดใน Repository | SAD + HCI + S/W Testing + DevOps |

---

## 6. แนวทางการนำเสนอผลงานร่วม (Joint Final Showcase - สัปดาห์ที่ 15)
* **เวลาในการนำเสนอ:** กลุ่มละ **15 - 20 นาที** (นำเสนอและสาธิตสด 12 - 15 นาที และตอบคำถามจากคณาจารย์ทั้ง 4 รายวิชา 5 นาที)
* **ลำดับการนำเสนอที่แนะนำ:**
  1. ที่มาของปัญหา ขอบเขตระบบ และสถาปัตยกรรม (มุมมอง SAD)
  2. การออกแบบ UX/UI ผลการทดสอบกับผู้ใช้ และการสาธิตการใช้งานหน้าบ้านจริง (มุมมอง HCI)
  3. กลยุทธ์การทดสอบ กรณีทดสอบสำคัญ และรายงานผลคุณภาพซอฟต์แวร์ (มุมมอง Software Testing)
  4. การสาธิตสด DevOps Pipeline: แก้ไขโค้ด -> เปิด PR -> รัน CI Test & Security Scan -> Merge -> Auto-Deploy ขึ้น Cloud Run พร้อมดู Logs/Monitoring (มุมมอง DevOps)
