---
title: "CKA Module 2: Services & Networking (200 Questions)"
tags:
  - kubernetes
  - cka
  - question-bank
  - devops
  - hands-on
created: 2026-11-01
updated: 2026-11-01
---

# CKA Module 2: Services & Networking (200 Questions)

> 📚 **Part of CKA 1000 Question Bank** | Master Index: [[00_CKA_1000_Master_Index]]  
> **Domain:** Services & Networking | **Total Labs in this Module:** 200

---

### Q0251: ClusterIP Service Configuration & Endpoint Binding #1
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-1` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-1` exposing port 8001 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-1 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-1 --name=api-svc-1 --port=8001 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-1 -n networking
kubectl get endpoints api-svc-1 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0252: ClusterIP Service Configuration & Endpoint Binding #2
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-2` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-2` exposing port 8002 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-2 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-2 --name=api-svc-2 --port=8002 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-2 -n networking
kubectl get endpoints api-svc-2 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0253: ClusterIP Service Configuration & Endpoint Binding #3
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-3` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-3` exposing port 8003 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-3 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-3 --name=api-svc-3 --port=8003 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-3 -n networking
kubectl get endpoints api-svc-3 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0254: ClusterIP Service Configuration & Endpoint Binding #4
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-4` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-4` exposing port 8004 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-4 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-4 --name=api-svc-4 --port=8004 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-4 -n networking
kubectl get endpoints api-svc-4 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0255: ClusterIP Service Configuration & Endpoint Binding #5
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-5` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-5` exposing port 8005 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-5 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-5 --name=api-svc-5 --port=8005 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-5 -n networking
kubectl get endpoints api-svc-5 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0256: ClusterIP Service Configuration & Endpoint Binding #6
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-6` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-6` exposing port 8006 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-6 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-6 --name=api-svc-6 --port=8006 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-6 -n networking
kubectl get endpoints api-svc-6 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0257: ClusterIP Service Configuration & Endpoint Binding #7
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-7` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-7` exposing port 8007 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-7 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-7 --name=api-svc-7 --port=8007 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-7 -n networking
kubectl get endpoints api-svc-7 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0258: ClusterIP Service Configuration & Endpoint Binding #8
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-8` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-8` exposing port 8008 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-8 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-8 --name=api-svc-8 --port=8008 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-8 -n networking
kubectl get endpoints api-svc-8 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0259: ClusterIP Service Configuration & Endpoint Binding #9
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-9` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-9` exposing port 8009 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-9 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-9 --name=api-svc-9 --port=8009 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-9 -n networking
kubectl get endpoints api-svc-9 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0260: ClusterIP Service Configuration & Endpoint Binding #10
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-10` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-10` exposing port 8010 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-10 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-10 --name=api-svc-10 --port=8010 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-10 -n networking
kubectl get endpoints api-svc-10 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0261: ClusterIP Service Configuration & Endpoint Binding #11
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-11` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-11` exposing port 8011 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-11 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-11 --name=api-svc-11 --port=8011 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-11 -n networking
kubectl get endpoints api-svc-11 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0262: ClusterIP Service Configuration & Endpoint Binding #12
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-12` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-12` exposing port 8012 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-12 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-12 --name=api-svc-12 --port=8012 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-12 -n networking
kubectl get endpoints api-svc-12 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0263: ClusterIP Service Configuration & Endpoint Binding #13
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-13` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-13` exposing port 8013 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-13 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-13 --name=api-svc-13 --port=8013 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-13 -n networking
kubectl get endpoints api-svc-13 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0264: ClusterIP Service Configuration & Endpoint Binding #14
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-14` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-14` exposing port 8014 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-14 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-14 --name=api-svc-14 --port=8014 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-14 -n networking
kubectl get endpoints api-svc-14 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0265: ClusterIP Service Configuration & Endpoint Binding #15
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-15` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-15` exposing port 8015 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-15 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-15 --name=api-svc-15 --port=8015 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-15 -n networking
kubectl get endpoints api-svc-15 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0266: ClusterIP Service Configuration & Endpoint Binding #16
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-16` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-16` exposing port 8016 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-16 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-16 --name=api-svc-16 --port=8016 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-16 -n networking
kubectl get endpoints api-svc-16 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0267: ClusterIP Service Configuration & Endpoint Binding #17
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-17` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-17` exposing port 8017 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-17 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-17 --name=api-svc-17 --port=8017 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-17 -n networking
kubectl get endpoints api-svc-17 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0268: ClusterIP Service Configuration & Endpoint Binding #18
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-18` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-18` exposing port 8018 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-18 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-18 --name=api-svc-18 --port=8018 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-18 -n networking
kubectl get endpoints api-svc-18 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0269: ClusterIP Service Configuration & Endpoint Binding #19
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-19` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-19` exposing port 8019 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-19 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-19 --name=api-svc-19 --port=8019 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-19 -n networking
kubectl get endpoints api-svc-19 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0270: ClusterIP Service Configuration & Endpoint Binding #20
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-20` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-20` exposing port 8020 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-20 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-20 --name=api-svc-20 --port=8020 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-20 -n networking
kubectl get endpoints api-svc-20 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0271: ClusterIP Service Configuration & Endpoint Binding #21
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-21` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-21` exposing port 8021 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-21 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-21 --name=api-svc-21 --port=8021 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-21 -n networking
kubectl get endpoints api-svc-21 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0272: ClusterIP Service Configuration & Endpoint Binding #22
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-22` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-22` exposing port 8022 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-22 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-22 --name=api-svc-22 --port=8022 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-22 -n networking
kubectl get endpoints api-svc-22 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0273: ClusterIP Service Configuration & Endpoint Binding #23
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-23` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-23` exposing port 8023 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-23 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-23 --name=api-svc-23 --port=8023 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-23 -n networking
kubectl get endpoints api-svc-23 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0274: ClusterIP Service Configuration & Endpoint Binding #24
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-24` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-24` exposing port 8024 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-24 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-24 --name=api-svc-24 --port=8024 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-24 -n networking
kubectl get endpoints api-svc-24 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0275: ClusterIP Service Configuration & Endpoint Binding #25
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-25` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-25` exposing port 8025 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-25 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-25 --name=api-svc-25 --port=8025 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-25 -n networking
kubectl get endpoints api-svc-25 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0276: ClusterIP Service Configuration & Endpoint Binding #26
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-26` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-26` exposing port 8026 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-26 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-26 --name=api-svc-26 --port=8026 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-26 -n networking
kubectl get endpoints api-svc-26 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0277: ClusterIP Service Configuration & Endpoint Binding #27
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-27` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-27` exposing port 8027 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-27 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-27 --name=api-svc-27 --port=8027 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-27 -n networking
kubectl get endpoints api-svc-27 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0278: ClusterIP Service Configuration & Endpoint Binding #28
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-28` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-28` exposing port 8028 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-28 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-28 --name=api-svc-28 --port=8028 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-28 -n networking
kubectl get endpoints api-svc-28 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0279: ClusterIP Service Configuration & Endpoint Binding #29
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-29` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-29` exposing port 8029 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-29 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-29 --name=api-svc-29 --port=8029 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-29 -n networking
kubectl get endpoints api-svc-29 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0280: ClusterIP Service Configuration & Endpoint Binding #30
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-30` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-30` exposing port 8030 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-30 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-30 --name=api-svc-30 --port=8030 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-30 -n networking
kubectl get endpoints api-svc-30 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0281: ClusterIP Service Configuration & Endpoint Binding #31
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-31` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-31` exposing port 8031 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-31 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-31 --name=api-svc-31 --port=8031 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-31 -n networking
kubectl get endpoints api-svc-31 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0282: ClusterIP Service Configuration & Endpoint Binding #32
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-32` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-32` exposing port 8032 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-32 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-32 --name=api-svc-32 --port=8032 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-32 -n networking
kubectl get endpoints api-svc-32 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0283: ClusterIP Service Configuration & Endpoint Binding #33
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-33` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-33` exposing port 8033 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-33 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-33 --name=api-svc-33 --port=8033 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-33 -n networking
kubectl get endpoints api-svc-33 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0284: ClusterIP Service Configuration & Endpoint Binding #34
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-34` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-34` exposing port 8034 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-34 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-34 --name=api-svc-34 --port=8034 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-34 -n networking
kubectl get endpoints api-svc-34 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0285: ClusterIP Service Configuration & Endpoint Binding #35
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-35` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-35` exposing port 8035 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-35 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-35 --name=api-svc-35 --port=8035 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-35 -n networking
kubectl get endpoints api-svc-35 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0286: ClusterIP Service Configuration & Endpoint Binding #36
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-36` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-36` exposing port 8036 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-36 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-36 --name=api-svc-36 --port=8036 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-36 -n networking
kubectl get endpoints api-svc-36 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0287: ClusterIP Service Configuration & Endpoint Binding #37
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-37` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-37` exposing port 8037 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-37 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-37 --name=api-svc-37 --port=8037 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-37 -n networking
kubectl get endpoints api-svc-37 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0288: ClusterIP Service Configuration & Endpoint Binding #38
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-38` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-38` exposing port 8038 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-38 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-38 --name=api-svc-38 --port=8038 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-38 -n networking
kubectl get endpoints api-svc-38 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0289: ClusterIP Service Configuration & Endpoint Binding #39
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-39` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-39` exposing port 8039 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-39 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-39 --name=api-svc-39 --port=8039 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-39 -n networking
kubectl get endpoints api-svc-39 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0290: ClusterIP Service Configuration & Endpoint Binding #40
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-40` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-40` exposing port 8040 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-40 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-40 --name=api-svc-40 --port=8040 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-40 -n networking
kubectl get endpoints api-svc-40 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0291: ClusterIP Service Configuration & Endpoint Binding #41
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-41` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-41` exposing port 8041 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-41 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-41 --name=api-svc-41 --port=8041 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-41 -n networking
kubectl get endpoints api-svc-41 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0292: ClusterIP Service Configuration & Endpoint Binding #42
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-42` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-42` exposing port 8042 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-42 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-42 --name=api-svc-42 --port=8042 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-42 -n networking
kubectl get endpoints api-svc-42 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0293: ClusterIP Service Configuration & Endpoint Binding #43
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-43` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-43` exposing port 8043 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-43 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-43 --name=api-svc-43 --port=8043 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-43 -n networking
kubectl get endpoints api-svc-43 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0294: ClusterIP Service Configuration & Endpoint Binding #44
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-44` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-44` exposing port 8044 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-44 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-44 --name=api-svc-44 --port=8044 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-44 -n networking
kubectl get endpoints api-svc-44 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0295: ClusterIP Service Configuration & Endpoint Binding #45
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-45` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-45` exposing port 8045 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-45 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-45 --name=api-svc-45 --port=8045 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-45 -n networking
kubectl get endpoints api-svc-45 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0296: ClusterIP Service Configuration & Endpoint Binding #46
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-46` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-46` exposing port 8046 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-46 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-46 --name=api-svc-46 --port=8046 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-46 -n networking
kubectl get endpoints api-svc-46 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0297: ClusterIP Service Configuration & Endpoint Binding #47
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-47` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-47` exposing port 8047 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-47 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-47 --name=api-svc-47 --port=8047 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-47 -n networking
kubectl get endpoints api-svc-47 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0298: ClusterIP Service Configuration & Endpoint Binding #48
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-48` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-48` exposing port 8048 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-48 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-48 --name=api-svc-48 --port=8048 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-48 -n networking
kubectl get endpoints api-svc-48 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0299: ClusterIP Service Configuration & Endpoint Binding #49
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-49` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-49` exposing port 8049 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-49 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-49 --name=api-svc-49 --port=8049 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-49 -n networking
kubectl get endpoints api-svc-49 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0300: ClusterIP Service Configuration & Endpoint Binding #50
**Domain:** Services & Networking | **Topic:** ClusterIP Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Deployment named `backend-api-50` with 2 replicas of `nginx:alpine` in namespace `networking`. Then create a ClusterIP Service named `api-svc-50` exposing port 8050 mapping to targetPort 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create deployment backend-api-50 --image=nginx:alpine --replicas=2 -n networking
kubectl expose deployment backend-api-50 --name=api-svc-50 --port=8050 --target-port=80 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc api-svc-50 -n networking
kubectl get endpoints api-svc-50 -n networking
# Endpoints must show 2 pod IPs
```

#### 🧠 Key Explanation & Exam Pro-Tip
`kubectl expose` automatically matches the service selector to the deployment's pod template labels, avoiding endpoint mismatch bugs.

---

### Q0301: NodePort Service on Explicit Port 30001 #1
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-1` targeting pods with label `app=portal-1`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30001`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-1
spec:
  type: NodePort
  selector:
    app: portal-1
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30001
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-1.yaml
kubectl get svc external-web-1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0302: NodePort Service on Explicit Port 30002 #2
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-2` targeting pods with label `app=portal-2`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30002`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-2
spec:
  type: NodePort
  selector:
    app: portal-2
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30002
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-2.yaml
kubectl get svc external-web-2
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0303: NodePort Service on Explicit Port 30003 #3
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-3` targeting pods with label `app=portal-3`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30003`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-3
spec:
  type: NodePort
  selector:
    app: portal-3
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30003
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-3.yaml
kubectl get svc external-web-3
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0304: NodePort Service on Explicit Port 30004 #4
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-4` targeting pods with label `app=portal-4`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30004`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-4
spec:
  type: NodePort
  selector:
    app: portal-4
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30004
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-4.yaml
kubectl get svc external-web-4
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0305: NodePort Service on Explicit Port 30005 #5
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-5` targeting pods with label `app=portal-5`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30005`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-5
spec:
  type: NodePort
  selector:
    app: portal-5
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30005
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-5.yaml
kubectl get svc external-web-5
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0306: NodePort Service on Explicit Port 30006 #6
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-6` targeting pods with label `app=portal-6`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30006`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-6
spec:
  type: NodePort
  selector:
    app: portal-6
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30006
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-6.yaml
kubectl get svc external-web-6
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0307: NodePort Service on Explicit Port 30007 #7
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-7` targeting pods with label `app=portal-7`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30007`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-7
spec:
  type: NodePort
  selector:
    app: portal-7
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30007
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-7.yaml
kubectl get svc external-web-7
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0308: NodePort Service on Explicit Port 30008 #8
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-8` targeting pods with label `app=portal-8`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30008`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-8
spec:
  type: NodePort
  selector:
    app: portal-8
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30008
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-8.yaml
kubectl get svc external-web-8
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0309: NodePort Service on Explicit Port 30009 #9
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-9` targeting pods with label `app=portal-9`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30009`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-9
spec:
  type: NodePort
  selector:
    app: portal-9
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30009
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-9.yaml
kubectl get svc external-web-9
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0310: NodePort Service on Explicit Port 30010 #10
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-10` targeting pods with label `app=portal-10`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30010`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-10
spec:
  type: NodePort
  selector:
    app: portal-10
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30010
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-10.yaml
kubectl get svc external-web-10
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0311: NodePort Service on Explicit Port 30011 #11
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-11` targeting pods with label `app=portal-11`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30011`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-11
spec:
  type: NodePort
  selector:
    app: portal-11
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30011
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-11.yaml
kubectl get svc external-web-11
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0312: NodePort Service on Explicit Port 30012 #12
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-12` targeting pods with label `app=portal-12`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30012`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-12
spec:
  type: NodePort
  selector:
    app: portal-12
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30012
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-12.yaml
kubectl get svc external-web-12
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0313: NodePort Service on Explicit Port 30013 #13
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-13` targeting pods with label `app=portal-13`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30013`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-13
spec:
  type: NodePort
  selector:
    app: portal-13
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30013
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-13.yaml
kubectl get svc external-web-13
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0314: NodePort Service on Explicit Port 30014 #14
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-14` targeting pods with label `app=portal-14`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30014`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-14
spec:
  type: NodePort
  selector:
    app: portal-14
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30014
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-14.yaml
kubectl get svc external-web-14
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0315: NodePort Service on Explicit Port 30015 #15
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-15` targeting pods with label `app=portal-15`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30015`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-15
spec:
  type: NodePort
  selector:
    app: portal-15
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30015
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-15.yaml
kubectl get svc external-web-15
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0316: NodePort Service on Explicit Port 30016 #16
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-16` targeting pods with label `app=portal-16`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30016`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-16
spec:
  type: NodePort
  selector:
    app: portal-16
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30016
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-16.yaml
kubectl get svc external-web-16
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0317: NodePort Service on Explicit Port 30017 #17
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-17` targeting pods with label `app=portal-17`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30017`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-17
spec:
  type: NodePort
  selector:
    app: portal-17
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30017
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-17.yaml
kubectl get svc external-web-17
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0318: NodePort Service on Explicit Port 30018 #18
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-18` targeting pods with label `app=portal-18`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30018`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-18
spec:
  type: NodePort
  selector:
    app: portal-18
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30018
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-18.yaml
kubectl get svc external-web-18
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0319: NodePort Service on Explicit Port 30019 #19
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-19` targeting pods with label `app=portal-19`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30019`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-19
spec:
  type: NodePort
  selector:
    app: portal-19
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30019
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-19.yaml
kubectl get svc external-web-19
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0320: NodePort Service on Explicit Port 30020 #20
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-20` targeting pods with label `app=portal-20`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30020`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-20
spec:
  type: NodePort
  selector:
    app: portal-20
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30020
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-20.yaml
kubectl get svc external-web-20
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0321: NodePort Service on Explicit Port 30021 #21
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-21` targeting pods with label `app=portal-21`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30021`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-21
spec:
  type: NodePort
  selector:
    app: portal-21
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30021
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-21.yaml
kubectl get svc external-web-21
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0322: NodePort Service on Explicit Port 30022 #22
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-22` targeting pods with label `app=portal-22`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30022`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-22
spec:
  type: NodePort
  selector:
    app: portal-22
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30022
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-22.yaml
kubectl get svc external-web-22
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0323: NodePort Service on Explicit Port 30023 #23
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-23` targeting pods with label `app=portal-23`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30023`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-23
spec:
  type: NodePort
  selector:
    app: portal-23
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30023
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-23.yaml
kubectl get svc external-web-23
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0324: NodePort Service on Explicit Port 30024 #24
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-24` targeting pods with label `app=portal-24`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30024`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-24
spec:
  type: NodePort
  selector:
    app: portal-24
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30024
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-24.yaml
kubectl get svc external-web-24
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0325: NodePort Service on Explicit Port 30025 #25
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-25` targeting pods with label `app=portal-25`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30025`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-25
spec:
  type: NodePort
  selector:
    app: portal-25
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30025
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-25.yaml
kubectl get svc external-web-25
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0326: NodePort Service on Explicit Port 30026 #26
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-26` targeting pods with label `app=portal-26`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30026`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-26
spec:
  type: NodePort
  selector:
    app: portal-26
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30026
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-26.yaml
kubectl get svc external-web-26
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0327: NodePort Service on Explicit Port 30027 #27
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-27` targeting pods with label `app=portal-27`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30027`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-27
spec:
  type: NodePort
  selector:
    app: portal-27
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30027
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-27.yaml
kubectl get svc external-web-27
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0328: NodePort Service on Explicit Port 30028 #28
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-28` targeting pods with label `app=portal-28`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30028`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-28
spec:
  type: NodePort
  selector:
    app: portal-28
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30028
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-28.yaml
kubectl get svc external-web-28
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0329: NodePort Service on Explicit Port 30029 #29
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-29` targeting pods with label `app=portal-29`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30029`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-29
spec:
  type: NodePort
  selector:
    app: portal-29
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30029
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-29.yaml
kubectl get svc external-web-29
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0330: NodePort Service on Explicit Port 30030 #30
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-30` targeting pods with label `app=portal-30`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30030`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-30
spec:
  type: NodePort
  selector:
    app: portal-30
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30030
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-30.yaml
kubectl get svc external-web-30
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0331: NodePort Service on Explicit Port 30031 #31
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-31` targeting pods with label `app=portal-31`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30031`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-31
spec:
  type: NodePort
  selector:
    app: portal-31
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30031
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-31.yaml
kubectl get svc external-web-31
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0332: NodePort Service on Explicit Port 30032 #32
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-32` targeting pods with label `app=portal-32`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30032`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-32
spec:
  type: NodePort
  selector:
    app: portal-32
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30032
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-32.yaml
kubectl get svc external-web-32
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0333: NodePort Service on Explicit Port 30033 #33
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-33` targeting pods with label `app=portal-33`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30033`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-33
spec:
  type: NodePort
  selector:
    app: portal-33
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30033
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-33.yaml
kubectl get svc external-web-33
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0334: NodePort Service on Explicit Port 30034 #34
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-34` targeting pods with label `app=portal-34`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30034`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-34
spec:
  type: NodePort
  selector:
    app: portal-34
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30034
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-34.yaml
kubectl get svc external-web-34
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0335: NodePort Service on Explicit Port 30035 #35
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-35` targeting pods with label `app=portal-35`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30035`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-35
spec:
  type: NodePort
  selector:
    app: portal-35
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30035
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-35.yaml
kubectl get svc external-web-35
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0336: NodePort Service on Explicit Port 30036 #36
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-36` targeting pods with label `app=portal-36`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30036`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-36
spec:
  type: NodePort
  selector:
    app: portal-36
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30036
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-36.yaml
kubectl get svc external-web-36
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0337: NodePort Service on Explicit Port 30037 #37
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-37` targeting pods with label `app=portal-37`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30037`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-37
spec:
  type: NodePort
  selector:
    app: portal-37
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30037
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-37.yaml
kubectl get svc external-web-37
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0338: NodePort Service on Explicit Port 30038 #38
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-38` targeting pods with label `app=portal-38`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30038`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-38
spec:
  type: NodePort
  selector:
    app: portal-38
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30038
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-38.yaml
kubectl get svc external-web-38
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0339: NodePort Service on Explicit Port 30039 #39
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-39` targeting pods with label `app=portal-39`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30039`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-39
spec:
  type: NodePort
  selector:
    app: portal-39
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30039
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-39.yaml
kubectl get svc external-web-39
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0340: NodePort Service on Explicit Port 30040 #40
**Domain:** Services & Networking | **Topic:** NodePort Services | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a NodePort Service named `external-web-40` targeting pods with label `app=portal-40`. The service must listen on internal port `80`, target container port `8080`, and bind to nodePort `30040`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: external-web-40
spec:
  type: NodePort
  selector:
    app: portal-40
  ports:
  - port: 80
    targetPort: 8080
    nodePort: 30040
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f nodeport-40.yaml
kubectl get svc external-web-40
```

#### 🧠 Key Explanation & Exam Pro-Tip
Valid NodePort range by default is 30000-32767. Ensure targetPort matches the port the container application actually listens on.

---

### Q0341: Headless Service Direct Resolution #1
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-1` in namespace `stateful` targeting pods labeled `tier=db-1` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-1
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-1
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-1 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0342: Headless Service Direct Resolution #2
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-2` in namespace `stateful` targeting pods labeled `tier=db-2` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-2
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-2
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-2 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0343: Headless Service Direct Resolution #3
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-3` in namespace `stateful` targeting pods labeled `tier=db-3` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-3
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-3
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-3 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0344: Headless Service Direct Resolution #4
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-4` in namespace `stateful` targeting pods labeled `tier=db-4` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-4
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-4
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-4 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0345: Headless Service Direct Resolution #5
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-5` in namespace `stateful` targeting pods labeled `tier=db-5` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-5
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-5
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-5 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0346: Headless Service Direct Resolution #6
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-6` in namespace `stateful` targeting pods labeled `tier=db-6` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-6
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-6
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-6 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0347: Headless Service Direct Resolution #7
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-7` in namespace `stateful` targeting pods labeled `tier=db-7` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-7
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-7
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-7 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0348: Headless Service Direct Resolution #8
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-8` in namespace `stateful` targeting pods labeled `tier=db-8` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-8
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-8
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-8 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0349: Headless Service Direct Resolution #9
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-9` in namespace `stateful` targeting pods labeled `tier=db-9` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-9
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-9
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-9 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0350: Headless Service Direct Resolution #10
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-10` in namespace `stateful` targeting pods labeled `tier=db-10` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-10
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-10
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-10 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0351: Headless Service Direct Resolution #11
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-11` in namespace `stateful` targeting pods labeled `tier=db-11` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-11
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-11
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-11 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0352: Headless Service Direct Resolution #12
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-12` in namespace `stateful` targeting pods labeled `tier=db-12` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-12
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-12
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-12 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0353: Headless Service Direct Resolution #13
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-13` in namespace `stateful` targeting pods labeled `tier=db-13` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-13
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-13
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-13 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0354: Headless Service Direct Resolution #14
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-14` in namespace `stateful` targeting pods labeled `tier=db-14` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-14
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-14
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-14 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0355: Headless Service Direct Resolution #15
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-15` in namespace `stateful` targeting pods labeled `tier=db-15` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-15
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-15
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-15 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0356: Headless Service Direct Resolution #16
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-16` in namespace `stateful` targeting pods labeled `tier=db-16` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-16
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-16
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-16 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0357: Headless Service Direct Resolution #17
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-17` in namespace `stateful` targeting pods labeled `tier=db-17` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-17
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-17
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-17 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0358: Headless Service Direct Resolution #18
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-18` in namespace `stateful` targeting pods labeled `tier=db-18` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-18
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-18
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-18 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0359: Headless Service Direct Resolution #19
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-19` in namespace `stateful` targeting pods labeled `tier=db-19` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-19
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-19
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-19 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0360: Headless Service Direct Resolution #20
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-20` in namespace `stateful` targeting pods labeled `tier=db-20` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-20
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-20
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-20 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0361: Headless Service Direct Resolution #21
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-21` in namespace `stateful` targeting pods labeled `tier=db-21` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-21
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-21
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-21 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0362: Headless Service Direct Resolution #22
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-22` in namespace `stateful` targeting pods labeled `tier=db-22` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-22
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-22
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-22 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0363: Headless Service Direct Resolution #23
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-23` in namespace `stateful` targeting pods labeled `tier=db-23` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-23
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-23
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-23 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0364: Headless Service Direct Resolution #24
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-24` in namespace `stateful` targeting pods labeled `tier=db-24` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-24
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-24
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-24 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0365: Headless Service Direct Resolution #25
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-25` in namespace `stateful` targeting pods labeled `tier=db-25` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-25
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-25
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-25 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0366: Headless Service Direct Resolution #26
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-26` in namespace `stateful` targeting pods labeled `tier=db-26` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-26
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-26
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-26 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0367: Headless Service Direct Resolution #27
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-27` in namespace `stateful` targeting pods labeled `tier=db-27` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-27
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-27
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-27 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0368: Headless Service Direct Resolution #28
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-28` in namespace `stateful` targeting pods labeled `tier=db-28` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-28
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-28
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-28 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0369: Headless Service Direct Resolution #29
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-29` in namespace `stateful` targeting pods labeled `tier=db-29` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-29
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-29
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-29 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0370: Headless Service Direct Resolution #30
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-30` in namespace `stateful` targeting pods labeled `tier=db-30` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-30
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-30
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-30 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0371: Headless Service Direct Resolution #31
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-31` in namespace `stateful` targeting pods labeled `tier=db-31` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-31
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-31
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-31 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0372: Headless Service Direct Resolution #32
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-32` in namespace `stateful` targeting pods labeled `tier=db-32` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-32
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-32
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-32 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0373: Headless Service Direct Resolution #33
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-33` in namespace `stateful` targeting pods labeled `tier=db-33` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-33
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-33
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-33 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0374: Headless Service Direct Resolution #34
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-34` in namespace `stateful` targeting pods labeled `tier=db-34` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-34
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-34
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-34 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0375: Headless Service Direct Resolution #35
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-35` in namespace `stateful` targeting pods labeled `tier=db-35` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-35
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-35
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-35 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0376: Headless Service Direct Resolution #36
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-36` in namespace `stateful` targeting pods labeled `tier=db-36` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-36
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-36
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-36 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0377: Headless Service Direct Resolution #37
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-37` in namespace `stateful` targeting pods labeled `tier=db-37` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-37
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-37
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-37 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0378: Headless Service Direct Resolution #38
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-38` in namespace `stateful` targeting pods labeled `tier=db-38` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-38
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-38
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-38 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0379: Headless Service Direct Resolution #39
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-39` in namespace `stateful` targeting pods labeled `tier=db-39` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-39
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-39
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-39 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0380: Headless Service Direct Resolution #40
**Domain:** Services & Networking | **Topic:** Headless Services & DNS | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Headless Service named `headless-db-40` in namespace `stateful` targeting pods labeled `tier=db-40` on port `5432`. Verify that no ClusterIP is allocated (`clusterIP: None`).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: headless-db-40
  namespace: stateful
spec:
  clusterIP: None
  selector:
    tier: db-40
  ports:
  - port: 5432
    targetPort: 5432
```

#### 🔍 Verification & Expected Output
```bash
kubectl get svc headless-db-40 -n stateful
# CLUSTER-IP column must display 'None'
```

#### 🧠 Key Explanation & Exam Pro-Tip
Headless services (`clusterIP: None`) don't allocate a virtual IP or load-balance via kube-proxy. Instead, CoreDNS returns A-records directly for individual Pod IPs.

---

### Q0381: Ingress Path Routing with Rewrite Target #1
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-1` for host `app-1.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8001` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-1
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-1.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8001
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-1.yaml
kubectl describe ingress routing-ingress-1
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0382: Ingress Path Routing with Rewrite Target #2
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-2` for host `app-2.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8002` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-2
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-2.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8002
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-2.yaml
kubectl describe ingress routing-ingress-2
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0383: Ingress Path Routing with Rewrite Target #3
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-3` for host `app-3.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8003` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-3
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-3.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8003
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-3.yaml
kubectl describe ingress routing-ingress-3
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0384: Ingress Path Routing with Rewrite Target #4
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-4` for host `app-4.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8004` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-4
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-4.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8004
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-4.yaml
kubectl describe ingress routing-ingress-4
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0385: Ingress Path Routing with Rewrite Target #5
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-5` for host `app-5.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8005` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-5
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-5.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8005
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-5.yaml
kubectl describe ingress routing-ingress-5
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0386: Ingress Path Routing with Rewrite Target #6
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-6` for host `app-6.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8006` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-6
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-6.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8006
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-6.yaml
kubectl describe ingress routing-ingress-6
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0387: Ingress Path Routing with Rewrite Target #7
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-7` for host `app-7.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8007` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-7
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-7.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8007
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-7.yaml
kubectl describe ingress routing-ingress-7
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0388: Ingress Path Routing with Rewrite Target #8
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-8` for host `app-8.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8008` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-8
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-8.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8008
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-8.yaml
kubectl describe ingress routing-ingress-8
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0389: Ingress Path Routing with Rewrite Target #9
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-9` for host `app-9.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8009` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-9
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-9.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8009
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-9.yaml
kubectl describe ingress routing-ingress-9
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0390: Ingress Path Routing with Rewrite Target #10
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-10` for host `app-10.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8010` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-10
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-10.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8010
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-10.yaml
kubectl describe ingress routing-ingress-10
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0391: Ingress Path Routing with Rewrite Target #11
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-11` for host `app-11.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8011` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-11
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-11.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8011
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-11.yaml
kubectl describe ingress routing-ingress-11
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0392: Ingress Path Routing with Rewrite Target #12
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-12` for host `app-12.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8012` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-12
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-12.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8012
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-12.yaml
kubectl describe ingress routing-ingress-12
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0393: Ingress Path Routing with Rewrite Target #13
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-13` for host `app-13.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8013` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-13
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-13.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8013
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-13.yaml
kubectl describe ingress routing-ingress-13
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0394: Ingress Path Routing with Rewrite Target #14
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-14` for host `app-14.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8014` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-14
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-14.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8014
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-14.yaml
kubectl describe ingress routing-ingress-14
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0395: Ingress Path Routing with Rewrite Target #15
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-15` for host `app-15.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8015` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-15
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-15.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8015
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-15.yaml
kubectl describe ingress routing-ingress-15
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0396: Ingress Path Routing with Rewrite Target #16
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-16` for host `app-16.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8016` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-16
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-16.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8016
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-16.yaml
kubectl describe ingress routing-ingress-16
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0397: Ingress Path Routing with Rewrite Target #17
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-17` for host `app-17.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8017` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-17
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-17.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8017
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-17.yaml
kubectl describe ingress routing-ingress-17
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0398: Ingress Path Routing with Rewrite Target #18
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-18` for host `app-18.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8018` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-18
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-18.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8018
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-18.yaml
kubectl describe ingress routing-ingress-18
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0399: Ingress Path Routing with Rewrite Target #19
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-19` for host `app-19.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8019` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-19
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-19.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8019
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-19.yaml
kubectl describe ingress routing-ingress-19
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0400: Ingress Path Routing with Rewrite Target #20
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-20` for host `app-20.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8020` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-20
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-20.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8020
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-20.yaml
kubectl describe ingress routing-ingress-20
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0401: Ingress Path Routing with Rewrite Target #21
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-21` for host `app-21.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8021` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-21
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-21.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8021
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-21.yaml
kubectl describe ingress routing-ingress-21
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0402: Ingress Path Routing with Rewrite Target #22
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-22` for host `app-22.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8022` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-22
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-22.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8022
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-22.yaml
kubectl describe ingress routing-ingress-22
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0403: Ingress Path Routing with Rewrite Target #23
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-23` for host `app-23.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8023` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-23
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-23.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8023
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-23.yaml
kubectl describe ingress routing-ingress-23
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0404: Ingress Path Routing with Rewrite Target #24
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-24` for host `app-24.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8024` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-24
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-24.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8024
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-24.yaml
kubectl describe ingress routing-ingress-24
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0405: Ingress Path Routing with Rewrite Target #25
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-25` for host `app-25.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8025` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-25
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-25.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8025
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-25.yaml
kubectl describe ingress routing-ingress-25
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0406: Ingress Path Routing with Rewrite Target #26
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-26` for host `app-26.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8026` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-26
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-26.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8026
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-26.yaml
kubectl describe ingress routing-ingress-26
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0407: Ingress Path Routing with Rewrite Target #27
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-27` for host `app-27.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8027` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-27
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-27.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8027
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-27.yaml
kubectl describe ingress routing-ingress-27
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0408: Ingress Path Routing with Rewrite Target #28
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-28` for host `app-28.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8028` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-28
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-28.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8028
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-28.yaml
kubectl describe ingress routing-ingress-28
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0409: Ingress Path Routing with Rewrite Target #29
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-29` for host `app-29.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8029` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-29
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-29.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8029
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-29.yaml
kubectl describe ingress routing-ingress-29
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0410: Ingress Path Routing with Rewrite Target #30
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-30` for host `app-30.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8030` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-30
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-30.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8030
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-30.yaml
kubectl describe ingress routing-ingress-30
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0411: Ingress Path Routing with Rewrite Target #31
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-31` for host `app-31.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8031` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-31
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-31.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8031
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-31.yaml
kubectl describe ingress routing-ingress-31
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0412: Ingress Path Routing with Rewrite Target #32
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-32` for host `app-32.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8032` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-32
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-32.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8032
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-32.yaml
kubectl describe ingress routing-ingress-32
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0413: Ingress Path Routing with Rewrite Target #33
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-33` for host `app-33.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8033` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-33
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-33.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8033
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-33.yaml
kubectl describe ingress routing-ingress-33
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0414: Ingress Path Routing with Rewrite Target #34
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-34` for host `app-34.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8034` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-34
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-34.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8034
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-34.yaml
kubectl describe ingress routing-ingress-34
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0415: Ingress Path Routing with Rewrite Target #35
**Domain:** Services & Networking | **Topic:** Ingress Routing | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create an Ingress resource named `routing-ingress-35` for host `app-35.company.org` using `ingressClassName: nginx`. Requests for path `/v1` (Prefix) must route to service `v1-service:8035` with rewrite-target `/`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: routing-ingress-35
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app-35.company.org
    http:
      paths:
      - path: /v1
        pathType: Prefix
        backend:
          service:
            name: v1-service
            port:
              number: 8035
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f ingress-35.yaml
kubectl describe ingress routing-ingress-35
```

#### 🧠 Key Explanation & Exam Pro-Tip
In Kubernetes v1.19+, `pathType` (Prefix, Exact, ImplementationSpecific) is mandatory in Ingress manifests.

---

### Q0416: NetworkPolicy Ingress & Egress Isolation #1
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-1`, configure a NetworkPolicy `isolate-db-1` for pods with label `role=db`. Allow incoming connections on TCP port `3001` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-1
  namespace: secure-zone-1
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3001
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-1 -n secure-zone-1
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0417: NetworkPolicy Ingress & Egress Isolation #2
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-2`, configure a NetworkPolicy `isolate-db-2` for pods with label `role=db`. Allow incoming connections on TCP port `3002` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-2
  namespace: secure-zone-2
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3002
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-2 -n secure-zone-2
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0418: NetworkPolicy Ingress & Egress Isolation #3
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-3`, configure a NetworkPolicy `isolate-db-3` for pods with label `role=db`. Allow incoming connections on TCP port `3003` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-3
  namespace: secure-zone-3
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3003
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-3 -n secure-zone-3
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0419: NetworkPolicy Ingress & Egress Isolation #4
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-4`, configure a NetworkPolicy `isolate-db-4` for pods with label `role=db`. Allow incoming connections on TCP port `3004` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-4
  namespace: secure-zone-4
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3004
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-4 -n secure-zone-4
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0420: NetworkPolicy Ingress & Egress Isolation #5
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-5`, configure a NetworkPolicy `isolate-db-5` for pods with label `role=db`. Allow incoming connections on TCP port `3005` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-5
  namespace: secure-zone-5
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3005
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-5 -n secure-zone-5
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0421: NetworkPolicy Ingress & Egress Isolation #6
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-6`, configure a NetworkPolicy `isolate-db-6` for pods with label `role=db`. Allow incoming connections on TCP port `3006` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-6
  namespace: secure-zone-6
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3006
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-6 -n secure-zone-6
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0422: NetworkPolicy Ingress & Egress Isolation #7
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-7`, configure a NetworkPolicy `isolate-db-7` for pods with label `role=db`. Allow incoming connections on TCP port `3007` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-7
  namespace: secure-zone-7
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3007
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-7 -n secure-zone-7
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0423: NetworkPolicy Ingress & Egress Isolation #8
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-8`, configure a NetworkPolicy `isolate-db-8` for pods with label `role=db`. Allow incoming connections on TCP port `3008` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-8
  namespace: secure-zone-8
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3008
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-8 -n secure-zone-8
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0424: NetworkPolicy Ingress & Egress Isolation #9
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-9`, configure a NetworkPolicy `isolate-db-9` for pods with label `role=db`. Allow incoming connections on TCP port `3009` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-9
  namespace: secure-zone-9
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3009
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-9 -n secure-zone-9
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0425: NetworkPolicy Ingress & Egress Isolation #10
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-10`, configure a NetworkPolicy `isolate-db-10` for pods with label `role=db`. Allow incoming connections on TCP port `3010` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-10
  namespace: secure-zone-10
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3010
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-10 -n secure-zone-10
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0426: NetworkPolicy Ingress & Egress Isolation #11
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-11`, configure a NetworkPolicy `isolate-db-11` for pods with label `role=db`. Allow incoming connections on TCP port `3011` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-11
  namespace: secure-zone-11
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3011
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-11 -n secure-zone-11
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0427: NetworkPolicy Ingress & Egress Isolation #12
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-12`, configure a NetworkPolicy `isolate-db-12` for pods with label `role=db`. Allow incoming connections on TCP port `3012` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-12
  namespace: secure-zone-12
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3012
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-12 -n secure-zone-12
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0428: NetworkPolicy Ingress & Egress Isolation #13
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-13`, configure a NetworkPolicy `isolate-db-13` for pods with label `role=db`. Allow incoming connections on TCP port `3013` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-13
  namespace: secure-zone-13
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3013
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-13 -n secure-zone-13
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0429: NetworkPolicy Ingress & Egress Isolation #14
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-14`, configure a NetworkPolicy `isolate-db-14` for pods with label `role=db`. Allow incoming connections on TCP port `3014` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-14
  namespace: secure-zone-14
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3014
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-14 -n secure-zone-14
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0430: NetworkPolicy Ingress & Egress Isolation #15
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-15`, configure a NetworkPolicy `isolate-db-15` for pods with label `role=db`. Allow incoming connections on TCP port `3015` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-15
  namespace: secure-zone-15
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3015
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-15 -n secure-zone-15
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0431: NetworkPolicy Ingress & Egress Isolation #16
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-16`, configure a NetworkPolicy `isolate-db-16` for pods with label `role=db`. Allow incoming connections on TCP port `3016` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-16
  namespace: secure-zone-16
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3016
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-16 -n secure-zone-16
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0432: NetworkPolicy Ingress & Egress Isolation #17
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-17`, configure a NetworkPolicy `isolate-db-17` for pods with label `role=db`. Allow incoming connections on TCP port `3017` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-17
  namespace: secure-zone-17
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3017
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-17 -n secure-zone-17
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0433: NetworkPolicy Ingress & Egress Isolation #18
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-18`, configure a NetworkPolicy `isolate-db-18` for pods with label `role=db`. Allow incoming connections on TCP port `3018` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-18
  namespace: secure-zone-18
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3018
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-18 -n secure-zone-18
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0434: NetworkPolicy Ingress & Egress Isolation #19
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-19`, configure a NetworkPolicy `isolate-db-19` for pods with label `role=db`. Allow incoming connections on TCP port `3019` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-19
  namespace: secure-zone-19
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3019
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-19 -n secure-zone-19
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0435: NetworkPolicy Ingress & Egress Isolation #20
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-20`, configure a NetworkPolicy `isolate-db-20` for pods with label `role=db`. Allow incoming connections on TCP port `3020` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-20
  namespace: secure-zone-20
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3020
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-20 -n secure-zone-20
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0436: NetworkPolicy Ingress & Egress Isolation #21
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-21`, configure a NetworkPolicy `isolate-db-21` for pods with label `role=db`. Allow incoming connections on TCP port `3021` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-21
  namespace: secure-zone-21
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3021
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-21 -n secure-zone-21
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0437: NetworkPolicy Ingress & Egress Isolation #22
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-22`, configure a NetworkPolicy `isolate-db-22` for pods with label `role=db`. Allow incoming connections on TCP port `3022` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-22
  namespace: secure-zone-22
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3022
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-22 -n secure-zone-22
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0438: NetworkPolicy Ingress & Egress Isolation #23
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-23`, configure a NetworkPolicy `isolate-db-23` for pods with label `role=db`. Allow incoming connections on TCP port `3023` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-23
  namespace: secure-zone-23
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3023
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-23 -n secure-zone-23
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0439: NetworkPolicy Ingress & Egress Isolation #24
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-24`, configure a NetworkPolicy `isolate-db-24` for pods with label `role=db`. Allow incoming connections on TCP port `3024` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-24
  namespace: secure-zone-24
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3024
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-24 -n secure-zone-24
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0440: NetworkPolicy Ingress & Egress Isolation #25
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-25`, configure a NetworkPolicy `isolate-db-25` for pods with label `role=db`. Allow incoming connections on TCP port `3025` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-25
  namespace: secure-zone-25
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3025
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-25 -n secure-zone-25
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0441: NetworkPolicy Ingress & Egress Isolation #26
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-26`, configure a NetworkPolicy `isolate-db-26` for pods with label `role=db`. Allow incoming connections on TCP port `3026` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-26
  namespace: secure-zone-26
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3026
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-26 -n secure-zone-26
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0442: NetworkPolicy Ingress & Egress Isolation #27
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-27`, configure a NetworkPolicy `isolate-db-27` for pods with label `role=db`. Allow incoming connections on TCP port `3027` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-27
  namespace: secure-zone-27
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3027
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-27 -n secure-zone-27
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0443: NetworkPolicy Ingress & Egress Isolation #28
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-28`, configure a NetworkPolicy `isolate-db-28` for pods with label `role=db`. Allow incoming connections on TCP port `3028` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-28
  namespace: secure-zone-28
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3028
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-28 -n secure-zone-28
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0444: NetworkPolicy Ingress & Egress Isolation #29
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-29`, configure a NetworkPolicy `isolate-db-29` for pods with label `role=db`. Allow incoming connections on TCP port `3029` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-29
  namespace: secure-zone-29
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3029
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-29 -n secure-zone-29
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0445: NetworkPolicy Ingress & Egress Isolation #30
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-30`, configure a NetworkPolicy `isolate-db-30` for pods with label `role=db`. Allow incoming connections on TCP port `3030` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-30
  namespace: secure-zone-30
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3030
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-30 -n secure-zone-30
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0446: NetworkPolicy Ingress & Egress Isolation #31
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-31`, configure a NetworkPolicy `isolate-db-31` for pods with label `role=db`. Allow incoming connections on TCP port `3031` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-31
  namespace: secure-zone-31
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3031
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-31 -n secure-zone-31
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0447: NetworkPolicy Ingress & Egress Isolation #32
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-32`, configure a NetworkPolicy `isolate-db-32` for pods with label `role=db`. Allow incoming connections on TCP port `3032` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-32
  namespace: secure-zone-32
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3032
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-32 -n secure-zone-32
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0448: NetworkPolicy Ingress & Egress Isolation #33
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-33`, configure a NetworkPolicy `isolate-db-33` for pods with label `role=db`. Allow incoming connections on TCP port `3033` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-33
  namespace: secure-zone-33
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3033
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-33 -n secure-zone-33
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0449: NetworkPolicy Ingress & Egress Isolation #34
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-34`, configure a NetworkPolicy `isolate-db-34` for pods with label `role=db`. Allow incoming connections on TCP port `3034` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-34
  namespace: secure-zone-34
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3034
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-34 -n secure-zone-34
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

### Q0450: NetworkPolicy Ingress & Egress Isolation #35
**Domain:** Services & Networking | **Topic:** NetworkPolicies | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
In namespace `secure-zone-35`, configure a NetworkPolicy `isolate-db-35` for pods with label `role=db`. Allow incoming connections on TCP port `3035` only from pods labeled `role=api` in the same namespace, while allowing egress only on UDP port 53 (DNS).

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-db-35
  namespace: secure-zone-35
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: api
    ports:
    - protocol: TCP
      port: 3035
  egress:
  - ports:
    - protocol: UDP
      port: 53
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe netpol isolate-db-35 -n secure-zone-35
```

#### 🧠 Key Explanation & Exam Pro-Tip
If `policyTypes` includes `Egress`, any traffic not explicitly whitelisted under `egress:` is dropped by the CNI plugin.

---

