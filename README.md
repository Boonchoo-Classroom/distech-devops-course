# 03659331-66: Software Continuous Development, Integration and Deployment
### การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง
**หลักสูตร วท.บ. วิทยาการและเทคโนโลยีดิจิทัล | ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ | คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

ยินดีต้อนรับสู่วิชา **การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)** ประจำภาคปลาย ปีการศึกษา 2568 รายวิชานี้เน้นการเรียนรู้ผ่านการลงมือปฏิบัติจริง (Hands-on Practice) เพื่อเปลี่ยนนักพัฒนาซอฟต์แวร์ให้เข้าใจวงจรชีวิตการส่งมอบซอฟต์แวร์ยุคใหม่ ตั้งแต่การเขียนโค้ด การทดสอบอัตโนมัติ การสร้าง Container จนถึงการส่งมอบขึ้นระบบ Cloud แบบอัตโนมัติและปลอดภัย

---

## 🗂️ โครงสร้างโฟลเดอร์ในคลังข้อมูลนี้

```text
distech-devops-course/
├── README.md                      # หน้าหลักแนะนำรายวิชาและแนวทางการเรียน
├── syllabus/                      # ประมวลการสอน (Course Syllabus) และเกณฑ์การประเมิน
│   └── course-syllabus.md
├── lectures/                      # สรุปเนื้อหาการบรรยายประจำสัปดาห์ (Week 01 - 15)
│   ├── week-01-intro-devops/
│   ├── week-02-git-basics/
│   └── ...
├── labs/                          # คู่มือปฏิบัติการรายสัปดาห์ (Hands-on Lab Guides)
│   ├── lab-01-environment-setup/
│   ├── lab-02-git-fundamental/
│   └── ...
├── sample-app/                    # เว็บแอปพลิเคชันตัวอย่างสำหรับใช้ทำ Lab และ CI/CD Pipeline
│   ├── src/                       # Source Code (FastAPI REST API)
│   ├── tests/                     # Automated Unit Tests (pytest)
│   ├── Dockerfile                 # Container image specification
│   ├── docker-compose.yml         # Local multi-container setup (App + PostgreSQL)
│   └── .github/workflows/         # ตัวอย่าง GitHub Actions CI/CD Pipeline
└── project/                       # รายละเอียดโครงงานปฏิบัติการกลุ่ม (DevOps Capstone Project)
    ├── project-guidelines.md      # ข้อกำหนดและขอบเขตชิ้นงาน
    └── grading-rubric.md          # เกณฑ์การให้คะแนนและการตรวจงาน
```

---

## 📅 ตารางการเรียนการสอน (Weekly Roadmap)

| สัปดาห์ | หัวข้อเนื้อหา | สื่อการสอน (Lecture) | คู่มือปฏิบัติการ (Lab) | Stack / Tools |
| :---: | :--- | :---: | :---: | :---: |
| **01** | DevOps Culture & Environment Setup | [Lecture 01](lectures/week-01-intro-devops/) | [Lab 01](labs/lab-01-environment-setup/) | Git, VS Code, Docker Desktop |
| **02** | Git & GitHub Fundamentals | [Lecture 02](lectures/week-02-git-basics/) | [Lab 02](labs/lab-02-git-fundamental/) | Git CLI, GitHub |
| **03** | Git Collaboration & Branching Strategy | [Lecture 03](lectures/week-03-git-flow-collaboration/) | [Lab 03](labs/lab-03-git-flow-collaboration/) | GitHub PR, Code Review |
| **04** | Containerization Basics with Docker | [Lecture 04](lectures/week-04-docker-basics/) | [Lab 04](labs/lab-04-docker-basics/) | Docker, Dockerfile |
| **05** | Multi-Container with Docker Compose | [Lecture 05](lectures/week-05-docker-compose/) | [Lab 05](labs/lab-05-docker-compose/) | Docker Compose, PostgreSQL |
| **06** | Continuous Integration with GitHub Actions | [Lecture 06](lectures/week-06-github-actions-ci/) | [Lab 06](labs/lab-06-github-actions-ci/) | GitHub Actions, Pytest |
| **07** | Automated Container Pipeline & Registry | [Lecture 07](lectures/week-07-ci-docker-registry/) | [Lab 07](labs/lab-07-ci-docker-registry/) | GHCR, Docker Buildx |
| **-** | **สอบกลางภาค (Midterm Practical Lab Exam)** | - | **จับเวลาสอบในห้องปฏิบัติการ** | Git, Docker, CI |
| **08** | Public Cloud & Google Cloud Run | [Lecture 08](lectures/week-08-gcp-cloud-run/) | [Lab 08](labs/lab-08-gcp-cloud-run/) | Google Cloud Platform (GCP) |
| **09** | Continuous Deployment (CD Pipeline) | [Lecture 09](lectures/week-09-cd-pipeline/) | [Lab 09](labs/lab-09-cd-pipeline/) | GitHub Actions + GCP Cloud Run |
| **10** | Infrastructure as Code (IaC) with Terraform | [Lecture 10](lectures/week-10-terraform-iac/) | [Lab 10](labs/lab-10-terraform-iac/) | Terraform, GCP Provider |
| **11** | Container Orchestration with Kubernetes | [Lecture 11](lectures/week-11-kubernetes-intro/) | [Lab 11](labs/lab-11-kubernetes-intro/) | Minikube / K3d, kubectl |
| **12** | Observability: Metrics with Prometheus & Grafana | [Lecture 12](lectures/week-12-monitoring-prometheus-grafana/) | [Lab 12](labs/lab-12-monitoring-prometheus-grafana/) | Prometheus, Grafana |
| **13** | Centralized Logging & Error Tracking | [Lecture 13](lectures/week-13-logging-observability/) | [Lab 13](labs/lab-13-logging-observability/) | Google Cloud Logging / Loki |
| **14** | DevSecOps: Security in CI/CD Pipeline | [Lecture 14](lectures/week-14-devsecops-trivy/) | [Lab 14](labs/lab-14-devsecops-trivy/) | Trivy, Gitleaks, Dependabot |
| **15** | DevOps Capstone Project Presentation | [Lecture 15](lectures/week-15-project-showcase/) | [Showcase](labs/lab-15-project-showcase/) | Live Demonstration |

---

## 🛠️ เครื่องมือที่จำเป็นต้องติดตั้งสำหรับนิสิต (Prerequisites)
1. **Git:** [https://git-scm.com/downloads](https://git-scm.com/downloads)
2. **Visual Studio Code:** [https://code.visualstudio.com/](https://code.visualstudio.com/)
3. **Docker Desktop:** [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/) (หรือ OrbStack สำหรับ macOS)
4. **Google Cloud SDK (`gcloud` CLI):** [https://cloud.google.com/sdk/docs/install](https://cloud.google.com/sdk/docs/install)
5. **Terraform CLI:** [https://developer.hashicorp.com/terraform/install](https://developer.hashicorp.com/terraform/install)
6. **GitHub Account:** สมัครรับสิทธิ์ [GitHub Student Developer Pack](https://education.github.com/pack) ด้วยอีเมลสถาบัน `@ku.th`

---

## 👨‍🏫 อาจารย์ผู้สอน
* **อ.บุญชู จิตนุพงศ์** (Boonchoo Jitnupong)
* Email: [jitnupong.b@live.ku.th](mailto:jitnupong.b@live.ku.th)
* ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์
