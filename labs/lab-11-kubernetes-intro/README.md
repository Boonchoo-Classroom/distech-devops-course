# Lab 11: Introduction to Kubernetes (K8s)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## 🎯 วัตถุประสงค์
1. เข้าใจโครงสร้างและคำศัพท์หลักของ Kubernetes (Node, Pod, Deployment, Service)
2. ติดตั้งและรัน Local Kubernetes Cluster ผ่าน Minikube หรือ K3d
3. เขียนไฟล์ Kubernetes Manifests (`deployment.yaml` และ `service.yaml`) และสั่ง Deploy ผ่าน `kubectl`

---

## 📋 ขั้นตอนการปฏิบัติการ

### 1. เริ่มต้น Local Cluster ด้วย Minikube หรือ K3d
```bash
# ตรวจสอบการติดตั้ง kubectl
kubectl version --client

# สตาร์ต Minikube (หากใช้ Docker Desktop สามารถเปิด Enable Kubernetes ใน Preferences ได้เช่นกัน)
minikube start --driver=docker

# ตรวจสอบสถานะ Node
kubectl get nodes
```

### 2. เขียน Kubernetes Manifests

**ไฟล์ `k8s/deployment.yaml`:**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: devops-app-deployment
  labels:
    app: devops-app
spec:
  replicas: 2
  selector:
    matchLabels:
      app: devops-app
  template:
    metadata:
      labels:
        app: devops-app
    spec:
      containers:
      - name: devops-app
        image: python:3.11-slim
        command: ["python", "-m", "http.server", "8080"]
        ports:
        - containerPort: 8080
```

**ไฟล์ `k8s/service.yaml`:**
```yaml
apiVersion: v1
kind: Service
metadata:
  name: devops-app-service
spec:
  type: NodePort
  selector:
    app: devops-app
  ports:
    - protocol: TCP
      port: 80
      targetPort: 8080
```

### 3. Apply Manifests และตรวจสอบสถานะ
```bash
# 1. สร้างทรัพยากร
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

# 2. ดูสถานะ Pods และ Services
kubectl get pods
kubectl get deployments
kubectl get svc

# 3. ทดสอบ Port Forwarding เข้าเครื่องเรา
kubectl port-forward svc/devops-app-service 8080:80

# 4. ทดสอบ Scale Replicas เพิ่มเป็น 4 Pods
kubectl scale deployment devops-app-deployment --replicas=4
kubectl get pods
```

---

## 📝 งานที่ต้องส่ง (Submission)
ถ่ายภาพหน้าจอ Terminal แสดง:
1. `kubectl get pods` ที่แสดง 4 Pods กำลังรันสถานะ `Running`
2. `kubectl get svc` แสดง service `devops-app-service`
