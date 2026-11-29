# Lab 07: Container CI Pipeline & GitHub Container Registry (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจบทบาทของ Container Registry ในวงจร CI/CD สำหรับจัดเก็บ Software Artifacts
2. สร้าง GitHub Actions Workflow เพื่อ Build Docker Image และ Push ขึ้น GitHub Container Registry (GHCR) แบบอัตโนมัติ
3. ตั้งค่า Version Tagging ตาม Git Branch และ Git Commit SHA
4. ทดสอบ Pull Image จาก GHCR มารันบนเครื่อง Windows ผ่าน Docker Desktop

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. เขียนไฟล์ Workflow `.github/workflows/docker-publish.yml`
เปิด VS Code แล้วสร้างไฟล์ `.github/workflows/docker-publish.yml`:
```yaml
name: Build and Push Docker Image to GHCR

on:
  push:
    branches: [ "main" ]
    tags: [ 'v*.*.*' ]

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: ${{ github.repository }}

jobs:
  build-and-push:
    name: Build & Publish Container Image
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write

    steps:
      - name: 1. Checkout repository
        uses: actions/checkout@v4

      - name: 2. Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: 3. Log in to GitHub Container Registry
        uses: docker/login-action@v3
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: 4. Extract Docker metadata (Tags, Labels)
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}
          tags: |
            type=ref,event=branch
            type=semver,pattern={{version}}
            type=sha,format=short

      - name: 5. Build and push Docker image
        uses: docker/build-push-action@v5
        with:
          context: .
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

---

### 2. Push ขึ้น GitHub และตรวจสอบผลลัพธ์บน GHCR
เปิด PowerShell แล้วรันคำสั่ง:
```powershell
git add .github/workflows/docker-publish.yml
git commit -m "ci: add automated docker build and push to ghcr"
git push origin main
```

1. ไปที่แท็บ **Actions** บน GitHub รอจนกระทั่ง Workflow ทำงานเสร็จสมบูรณ์
2. ไปที่หน้าหลักของ GitHub Profile หรือหน้า Repository ของนิสิต ดูที่แถบขวามือหัวข้อ **Packages** จะพบชื่อแพ็กเกจ Container Image ปรากฏอยู่

> [!IMPORTANT]
> **สำคัญมากสำหรับ Docker Image URL บน GHCR:**  
> ชื่อ Host และ Username/Repository บน Docker Registry **ต้องเป็นตัวพิมพ์เล็กทั้งหมด (lowercase)** เสมอ เช่น `ghcr.io/boonchoo/devops-lab:main` (แม้ชื่อ GitHub ของนิสิตจะมีตัวพิมพ์ใหญ่ก็ตาม)

---

### 3. ทดสอบ Pull Image จาก GHCR มารันบนเครื่อง Windows ผ่าน Docker Desktop

#### กรณีที่ 1: Package เป็นแบบ Public
หากปรับ Visibility ของ Package บน GitHub เป็น Public แล้ว นิสิตสามารถรันคำสั่งใน PowerShell ได้ทันที:
```powershell
# ดึงอิมเมจจาก GHCR ลงเครื่อง Windows
docker pull ghcr.io/<YOUR_LOWERCASE_USERNAME>/<REPO_NAME>:main

# รันคอนเทนเนอร์บน Docker Desktop
docker run -d -p 8080:8080 --name ghcr-tested-api ghcr.io/<YOUR_LOWERCASE_USERNAME>/<REPO_NAME>:main

# ทดสอบเรียกดูผลลัพธ์ผ่าน PowerShell
Invoke-RestMethod http://localhost:8080/
```

#### กรณีที่ 2: Package เป็นแบบ Private (ต้องล็อกอินใน PowerShell ก่อน)
1. ไปที่ [GitHub Settings -> Developer settings -> Personal access tokens (classic)](https://github.com/settings/tokens)
2. สร้าง Token ใหม่ โดยติ๊กเลือกสิทธิ์ `read:packages`
3. ใน Windows PowerShell ล็อกอินเข้า GHCR ด้วยคำสั่ง:
   ```powershell
   $env:CR_PAT = "ghp_your_personal_access_token_here"
   $env:CR_PAT | docker login ghcr.io -u <YOUR_GITHUB_USERNAME> --password-stdin
   ```
4. เมื่อขึ้นข้อความ `Login Succeeded` แล้ว จึงรันคำสั่ง `docker pull` ตามปกติ

---

## 📝 งานที่ต้องส่ง (Submission)
1. ส่งลิงก์ Package บน GitHub Container Registry ของตนเอง
2. ถ่ายภาพหน้าจอ Windows Terminal แสดง:
   * คำสั่ง `docker pull` ดึงอิมเมจจาก `ghcr.io/...`
   * คำสั่ง `docker ps`
   * การเรียก API ผ่าน `Invoke-RestMethod http://localhost:8080/` หรือเปิดบนเว็บเบราว์เซอร์
