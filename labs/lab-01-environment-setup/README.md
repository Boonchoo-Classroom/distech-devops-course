# Lab 01: Developer Environment Setup & Tooling
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. ติดตั้งเครื่องมือพื้นฐานสำหรับวิชา DevOps ได้ครบถ้วน
2. สมัครและรับสิทธิ์ GitHub Student Developer Pack
3. เชื่อมต่อ Git บนเครื่องเข้ากับบัญชี GitHub ผ่าน SSH Key

---

## 📋 เครื่องมือที่ต้องติดตั้งใน Lab นี้

### 1. ติดตั้ง Visual Studio Code
ดาวน์โหลดและติดตั้งจาก: [https://code.visualstudio.com/](https://code.visualstudio.com/)
* **Extensions ที่แนะนำ:**
  - `Docker` (by Microsoft)
  - `GitLens`
  - `YAML` (by Red Hat)
  - `HashiCorp Terraform`

### 2. ติดตั้ง Git CLI
* **macOS:** ติดตั้งผ่าน Homebrew:
  ```bash
  brew install git
  ```
* **Windows:** ดาวน์โหลด Git for Windows: [https://git-scm.com/download/win](https://git-scm.com/download/win) (ติดตั้งพร้อม Git Bash)

* **ตั้งค่าข้อมูลผู้ใช้ Git:**
  ```bash
  git config --global user.name "Your Full Name"
  git config --global user.email "your.ku.email@ku.th"
  git config --global init.defaultBranch main
  ```

### 3. ตั้งค่าการเชื่อมต่อ GitHub ด้วย SSH Key
สร้าง SSH Key คู่ใหม่เพื่อไม่ต้องกรอกรหัสผ่านทุกครั้งที่ Push/Pull:
```bash
ssh-keygen -t ed25519 -C "your.ku.email@ku.th"
# กด Enter 3 ครั้ง (ใช้ default path และไม่ต้องใส่ passphrase)

# ดู Public Key เพื่อนำไปวางบน GitHub
cat ~/.ssh/id_ed25519.pub
```
1. ไปที่ [GitHub Settings -> SSH and GPG keys](https://github.com/settings/keys)
2. กดปุ่ม **New SSH key** วางคีย์ลงในช่อง Key และกด Add SSH Key
3. ทดสอบการเชื่อมต่อ:
   ```bash
   ssh -T git@github.com
   # ควรได้รับข้อความ: Hi username! You've successfully authenticated...
   ```

### 4. ติดตั้ง Docker Desktop
* ดาวน์โหลดจาก [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/)
* หรือสำหรับ macOS Apple Silicon แนะนำ **OrbStack** [https://orbstack.dev/](https://orbstack.dev/) ซึ่งเบาและเร็วกว่า
* ตรวจสอบความถูกต้อง:
  ```bash
  docker --version
  docker compose version
  docker run hello-world
  ```

---

## 📝 งานที่ต้องส่ง (Submission)
ถ่ายภาพหน้าจอ Terminal แสดงผลลัพธ์ของคำสั่ง:
1. `git --version` และ `git config --list`
2. `ssh -T git@github.com`
3. `docker run hello-world`
ส่งลงในแบบฟอร์มส่งงานประจำสัปดาห์บน MS Teams
