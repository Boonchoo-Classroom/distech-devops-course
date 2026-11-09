# Lab 07: Container CI Pipeline & GitHub Container Registry (GHCR)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจบทบาทของ Container Registry ในวงจร CI/CD
2. สร้าง GitHub Actions เพื่อ Build Docker Image และ Push ขึ้น GitHub Container Registry (GHCR) อัตโนมัติ
3. กำหนด Version Tagging ตาม Git Tag หรือ Git Commit SHA

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. เขียน Workflow `.github/workflows/docker-publish.yml`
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

### 2. ทดสอบ Pull Image ที่สร้างขึ้นจาก GHCR มารันบนเครื่อง Local
เมื่อ Workflow บน GitHub รันเสร็จสิ้น:
1. ไปที่หน้า GitHub Profile หรือ Repository ดูหัวข้อ **Packages** จะเห็น Container Image ที่สร้างเสร็จ
2. ทดสอบดึงมารันบนเครื่องตัวเอง:
   ```bash
   # หากเป็น public package สามารถ docker pull ได้ทันที
   docker pull ghcr.io/<USERNAME>/<REPO_NAME>:main
   docker run -d -p 8080:8080 ghcr.io/<USERNAME>/<REPO_NAME>:main
   ```

---

## 📝 งานที่ต้องส่ง (Submission)
1. ส่งลิงก์ Package บน GitHub Container Registry ของตนเอง
2. ถ่ายภาพหน้าจอ Terminal แสดงการ `docker run` อิมเมจที่ดึงมาจาก GHCR และเปิดเว็บดูได้สำเร็จ
