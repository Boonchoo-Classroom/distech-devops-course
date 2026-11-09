# Lab 10: Infrastructure as Code (IaC) with Terraform
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจหลักการ Declarative Configuration และวงจรชีวิตของ Terraform (`init`, `plan`, `apply`, `destroy`)
2. เขียนโค้ด Terraform เพื่อ Provision ทรัพยากรบน Google Cloud (Artifact Registry และ Cloud Run)
3. เข้าใจความสำคัญของ Terraform State File และการจัดการ Environment Variables

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. โครงสร้างไฟล์ Terraform
สร้างโฟลเดอร์ `terraform/` และสร้างไฟล์ดังนี้:

**ไฟล์ `terraform/main.tf`:**
```hcl
terraform {
  required_version = ">= 1.5.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

# 1. สร้าง Artifact Registry Repository
resource "google_artifact_registry_repository" "devops_repo" {
  location      = var.region
  repository_id = var.repo_name
  description   = "Docker repository managed by Terraform"
  format        = "DOCKER"
}

# 2. สร้าง Cloud Run Service
resource "google_cloud_run_v2_service" "app_service" {
  name     = var.service_name
  location = var.region
  ingress  = "INGRESS_TRAFFIC_ALL"

  template {
    containers {
      image = "us-docker.pkg.dev/cloudrun/container/hello" # ใช้ starter image ก่อน
      resources {
        limits = {
          cpu    = "1"
          memory = "512Mi"
        }
      }
      env {
        name  = "APP_ENV"
        value = "production-terraform"
      }
    }
  }
}

# 3. กำหนดสิทธิ์ให้บุคคลทั่วไปเข้าถึง Service ได้ (Public Access)
resource "google_cloud_run_v2_service_iam_member" "public_access" {
  project  = google_cloud_run_v2_service.app_service.project
  location = google_cloud_run_v2_service.app_service.location
  name     = google_cloud_run_v2_service.app_service.name
  role     = "roles/run.invoker"
  member   = "allUsers"
}

output "service_url" {
  description = "The deployed Cloud Run URL"
  value       = google_cloud_run_v2_service.app_service.uri
}
```

**ไฟล์ `terraform/variables.tf`:**
```hcl
variable "project_id" {
  type        = string
  description = "GCP Project ID"
}

variable "region" {
  type        = string
  default     = "asia-southeast1"
}

variable "repo_name" {
  type        = string
  default     = "terraform-managed-repo"
}

variable "service_name" {
  type        = string
  default     = "terraform-cloudrun-service"
}
```

### 2. รันคำสั่ง Terraform Lifecycle
```bash
# 1. Initialize เพื่อดาวน์โหลด Google Provider Plugin
terraform init

# 2. วางแผนและพรีวิวการสร้างทรัพยากร
terraform plan -var="project_id=<YOUR_GCP_PROJECT_ID>"

# 3. สั่ง Apply เพื่อสร้างทรัพยากรจริงบน GCP
terraform apply -var="project_id=<YOUR_GCP_PROJECT_ID>" -auto-approve

# 4. ทดสอบเปิด URL ที่แสดงใน output service_url
```

### 3. การ Clean up ทรัพยากร
```bash
# เมื่อเสร็จสิ้นการทดสอบ สามารถสั่งลบทุกอย่างที่ Terraform สร้างขึ้นได้ในคำสั่งเดียว
terraform destroy -var="project_id=<YOUR_GCP_PROJECT_ID>" -auto-approve
```

---

## 📝 งานที่ต้องส่ง (Submission)
1. ส่งไฟล์ `main.tf` ที่เขียนขึ้น
2. ถ่ายภาพหน้าจอ Terminal แสดงผลลัพธ์ของ `terraform apply` ที่ระบุ `Apply complete! Resources: 3 added, 0 changed, 0 destroyed.`
