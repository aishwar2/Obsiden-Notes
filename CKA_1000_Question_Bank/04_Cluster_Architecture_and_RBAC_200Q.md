---
title: "CKA Module 4: Cluster Architecture, Maintenance & RBAC (200 Questions)"
tags:
  - kubernetes
  - cka
  - question-bank
  - devops
  - hands-on
created: 2026-11-01
updated: 2026-11-01
---

# CKA Module 4: Cluster Architecture, Maintenance & RBAC (200 Questions)

> 📚 **Part of CKA 1000 Question Bank** | Master Index: [[00_CKA_1000_Master_Index]]  
> **Domain:** Cluster Architecture & Maintenance | **Total Labs in this Module:** 200

---

### Q0601: Static Pod Manifest Architecture & Kubelet Discovery #1
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-1` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-1.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-1
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0602: Static Pod Manifest Architecture & Kubelet Discovery #2
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-2` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-2.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-2
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-2
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0603: Static Pod Manifest Architecture & Kubelet Discovery #3
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-3` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-3.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-3
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-3
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0604: Static Pod Manifest Architecture & Kubelet Discovery #4
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-4` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-4.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-4
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-4
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0605: Static Pod Manifest Architecture & Kubelet Discovery #5
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-5` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-5.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-5
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-5
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0606: Static Pod Manifest Architecture & Kubelet Discovery #6
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-6` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-6.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-6
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-6
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0607: Static Pod Manifest Architecture & Kubelet Discovery #7
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-7` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-7.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-7
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-7
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0608: Static Pod Manifest Architecture & Kubelet Discovery #8
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-8` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-8.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-8
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-8
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0609: Static Pod Manifest Architecture & Kubelet Discovery #9
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-9` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-9.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-9
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-9
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0610: Static Pod Manifest Architecture & Kubelet Discovery #10
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-10` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-10.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-10
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-10
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0611: Static Pod Manifest Architecture & Kubelet Discovery #11
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-11` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-11.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-11
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-11
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0612: Static Pod Manifest Architecture & Kubelet Discovery #12
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-12` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-12.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-12
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-12
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0613: Static Pod Manifest Architecture & Kubelet Discovery #13
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-13` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-13.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-13
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-13
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0614: Static Pod Manifest Architecture & Kubelet Discovery #14
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-14` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-14.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-14
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-14
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0615: Static Pod Manifest Architecture & Kubelet Discovery #15
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-15` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-15.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-15
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-15
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0616: Static Pod Manifest Architecture & Kubelet Discovery #16
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-16` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-16.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-16
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-16
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0617: Static Pod Manifest Architecture & Kubelet Discovery #17
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-17` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-17.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-17
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-17
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0618: Static Pod Manifest Architecture & Kubelet Discovery #18
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-18` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-18.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-18
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-18
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0619: Static Pod Manifest Architecture & Kubelet Discovery #19
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-19` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-19.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-19
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-19
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0620: Static Pod Manifest Architecture & Kubelet Discovery #20
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-20` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-20.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-20
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-20
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0621: Static Pod Manifest Architecture & Kubelet Discovery #21
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-21` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-21.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-21
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-21
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0622: Static Pod Manifest Architecture & Kubelet Discovery #22
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-22` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-22.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-22
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-22
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0623: Static Pod Manifest Architecture & Kubelet Discovery #23
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-23` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-23.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-23
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-23
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0624: Static Pod Manifest Architecture & Kubelet Discovery #24
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-24` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-24.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-24
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-24
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0625: Static Pod Manifest Architecture & Kubelet Discovery #25
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-25` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-25.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-25
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-25
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0626: Static Pod Manifest Architecture & Kubelet Discovery #26
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-26` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-26.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-26
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-26
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0627: Static Pod Manifest Architecture & Kubelet Discovery #27
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-27` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-27.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-27
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-27
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0628: Static Pod Manifest Architecture & Kubelet Discovery #28
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-28` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-28.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-28
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-28
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0629: Static Pod Manifest Architecture & Kubelet Discovery #29
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-29` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-29.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-29
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-29
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0630: Static Pod Manifest Architecture & Kubelet Discovery #30
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-30` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-30.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-30
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-30
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0631: Static Pod Manifest Architecture & Kubelet Discovery #31
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-31` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-31.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-31
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-31
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0632: Static Pod Manifest Architecture & Kubelet Discovery #32
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-32` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-32.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-32
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-32
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0633: Static Pod Manifest Architecture & Kubelet Discovery #33
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-33` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-33.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-33
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-33
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0634: Static Pod Manifest Architecture & Kubelet Discovery #34
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-34` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-34.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-34
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-34
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0635: Static Pod Manifest Architecture & Kubelet Discovery #35
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-35` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-35.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-35
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-35
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0636: Static Pod Manifest Architecture & Kubelet Discovery #36
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-36` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-36.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-36
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-36
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0637: Static Pod Manifest Architecture & Kubelet Discovery #37
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-37` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-37.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-37
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-37
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0638: Static Pod Manifest Architecture & Kubelet Discovery #38
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-38` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-38.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-38
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-38
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0639: Static Pod Manifest Architecture & Kubelet Discovery #39
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-39` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-39.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-39
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-39
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0640: Static Pod Manifest Architecture & Kubelet Discovery #40
**Domain:** Cluster Architecture | **Topic:** Static Pods & Kubeadm | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Identify the static pod path configured on the current node. Then create a static pod named `health-agent-40` running `nginx:alpine` in that directory.

#### 💡 Solution (Command / Manifest)
```bash
# Check static pod path in kubelet config
grep -i staticPodPath /var/lib/kubelet/config.yaml
# Typically: /etc/kubernetes/manifests

# Create manifest
sudo tee /etc/kubernetes/manifests/health-agent-40.yaml << 'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: health-agent-40
spec:
  containers:
  - name: agent
    image: nginx:alpine
EOF
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod | grep health-agent-40
```

#### 🧠 Key Explanation & Exam Pro-Tip
Static pods are managed directly by the Kubelet on a specific node without API server controller supervision. Deleting the manifest file automatically destroys the static pod.

---

### Q0641: Worker Node Drain and Kubelet Upgrade Sequence #1
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0642: Worker Node Drain and Kubelet Upgrade Sequence #2
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0643: Worker Node Drain and Kubelet Upgrade Sequence #3
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0644: Worker Node Drain and Kubelet Upgrade Sequence #4
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0645: Worker Node Drain and Kubelet Upgrade Sequence #5
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0646: Worker Node Drain and Kubelet Upgrade Sequence #6
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0647: Worker Node Drain and Kubelet Upgrade Sequence #7
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0648: Worker Node Drain and Kubelet Upgrade Sequence #8
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0649: Worker Node Drain and Kubelet Upgrade Sequence #9
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0650: Worker Node Drain and Kubelet Upgrade Sequence #10
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0651: Worker Node Drain and Kubelet Upgrade Sequence #11
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0652: Worker Node Drain and Kubelet Upgrade Sequence #12
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0653: Worker Node Drain and Kubelet Upgrade Sequence #13
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0654: Worker Node Drain and Kubelet Upgrade Sequence #14
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0655: Worker Node Drain and Kubelet Upgrade Sequence #15
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0656: Worker Node Drain and Kubelet Upgrade Sequence #16
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0657: Worker Node Drain and Kubelet Upgrade Sequence #17
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0658: Worker Node Drain and Kubelet Upgrade Sequence #18
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0659: Worker Node Drain and Kubelet Upgrade Sequence #19
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0660: Worker Node Drain and Kubelet Upgrade Sequence #20
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0661: Worker Node Drain and Kubelet Upgrade Sequence #21
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0662: Worker Node Drain and Kubelet Upgrade Sequence #22
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0663: Worker Node Drain and Kubelet Upgrade Sequence #23
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0664: Worker Node Drain and Kubelet Upgrade Sequence #24
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0665: Worker Node Drain and Kubelet Upgrade Sequence #25
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0666: Worker Node Drain and Kubelet Upgrade Sequence #26
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0667: Worker Node Drain and Kubelet Upgrade Sequence #27
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0668: Worker Node Drain and Kubelet Upgrade Sequence #28
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0669: Worker Node Drain and Kubelet Upgrade Sequence #29
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0670: Worker Node Drain and Kubelet Upgrade Sequence #30
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0671: Worker Node Drain and Kubelet Upgrade Sequence #31
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0672: Worker Node Drain and Kubelet Upgrade Sequence #32
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0673: Worker Node Drain and Kubelet Upgrade Sequence #33
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0674: Worker Node Drain and Kubelet Upgrade Sequence #34
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0675: Worker Node Drain and Kubelet Upgrade Sequence #35
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0676: Worker Node Drain and Kubelet Upgrade Sequence #36
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0677: Worker Node Drain and Kubelet Upgrade Sequence #37
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0678: Worker Node Drain and Kubelet Upgrade Sequence #38
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.30.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.30.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0679: Worker Node Drain and Kubelet Upgrade Sequence #39
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node02` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.28.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.28.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.28.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node02
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node02
# Status must be Ready and display version v1.28.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0680: Worker Node Drain and Kubelet Upgrade Sequence #40
**Domain:** Cluster Architecture | **Topic:** Cluster Upgrades | **Difficulty:** Hard | **Target Time:** 5 mins

#### 📝 Scenario & Task
Safely drain node `node01` ignoring DaemonSets and deleting local data. Upgrade its `kubeadm` package to `1.29.0-1.1`, run `kubeadm upgrade node`, upgrade `kubelet`, and uncordon the node.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Drain node
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data --force

# 2. Upgrade kubeadm on worker
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.29.0-1.1
sudo apt-mark hold kubeadm

# 3. Upgrade node config
sudo kubeadm upgrade node

# 4. Upgrade kubelet
sudo apt-mark unhold kubelet
sudo apt-get update && sudo apt-get install -y kubelet=1.29.0-1.1
sudo apt-mark hold kubelet
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon
kubectl uncordon node01
```

#### 🔍 Verification & Expected Output
```bash
kubectl get nodes node01
# Status must be Ready and display version v1.29.0
```

#### 🧠 Key Explanation & Exam Pro-Tip
Never run `kubeadm upgrade apply` on worker nodes; that command is exclusively for the first control plane node. Worker nodes always use `kubeadm upgrade node`.

---

### Q0681: etcdctl Snapshot Save & TLS Authentication #1
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-1.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-1.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-1.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0682: etcdctl Snapshot Save & TLS Authentication #2
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-2.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-2.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-2.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0683: etcdctl Snapshot Save & TLS Authentication #3
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-3.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-3.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-3.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0684: etcdctl Snapshot Save & TLS Authentication #4
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-4.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-4.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-4.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0685: etcdctl Snapshot Save & TLS Authentication #5
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-5.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-5.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-5.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0686: etcdctl Snapshot Save & TLS Authentication #6
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-6.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-6.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-6.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0687: etcdctl Snapshot Save & TLS Authentication #7
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-7.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-7.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-7.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0688: etcdctl Snapshot Save & TLS Authentication #8
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-8.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-8.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-8.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0689: etcdctl Snapshot Save & TLS Authentication #9
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-9.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-9.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-9.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0690: etcdctl Snapshot Save & TLS Authentication #10
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-10.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-10.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-10.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0691: etcdctl Snapshot Save & TLS Authentication #11
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-11.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-11.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-11.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0692: etcdctl Snapshot Save & TLS Authentication #12
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-12.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-12.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-12.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0693: etcdctl Snapshot Save & TLS Authentication #13
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-13.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-13.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-13.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0694: etcdctl Snapshot Save & TLS Authentication #14
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-14.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-14.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-14.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0695: etcdctl Snapshot Save & TLS Authentication #15
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-15.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-15.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-15.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0696: etcdctl Snapshot Save & TLS Authentication #16
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-16.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-16.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-16.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0697: etcdctl Snapshot Save & TLS Authentication #17
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-17.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-17.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-17.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0698: etcdctl Snapshot Save & TLS Authentication #18
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-18.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-18.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-18.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0699: etcdctl Snapshot Save & TLS Authentication #19
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-19.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-19.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-19.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0700: etcdctl Snapshot Save & TLS Authentication #20
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-20.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-20.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-20.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0701: etcdctl Snapshot Save & TLS Authentication #21
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-21.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-21.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-21.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0702: etcdctl Snapshot Save & TLS Authentication #22
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-22.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-22.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-22.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0703: etcdctl Snapshot Save & TLS Authentication #23
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-23.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-23.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-23.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0704: etcdctl Snapshot Save & TLS Authentication #24
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-24.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-24.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-24.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0705: etcdctl Snapshot Save & TLS Authentication #25
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-25.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-25.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-25.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0706: etcdctl Snapshot Save & TLS Authentication #26
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-26.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-26.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-26.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0707: etcdctl Snapshot Save & TLS Authentication #27
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-27.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-27.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-27.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0708: etcdctl Snapshot Save & TLS Authentication #28
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-28.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-28.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-28.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0709: etcdctl Snapshot Save & TLS Authentication #29
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-29.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-29.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-29.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0710: etcdctl Snapshot Save & TLS Authentication #30
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-30.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-30.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-30.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0711: etcdctl Snapshot Save & TLS Authentication #31
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-31.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-31.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-31.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0712: etcdctl Snapshot Save & TLS Authentication #32
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-32.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-32.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-32.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0713: etcdctl Snapshot Save & TLS Authentication #33
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-33.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-33.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-33.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0714: etcdctl Snapshot Save & TLS Authentication #34
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-34.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-34.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-34.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0715: etcdctl Snapshot Save & TLS Authentication #35
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-35.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-35.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-35.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0716: etcdctl Snapshot Save & TLS Authentication #36
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-36.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-36.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-36.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0717: etcdctl Snapshot Save & TLS Authentication #37
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-37.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-37.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-37.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0718: etcdctl Snapshot Save & TLS Authentication #38
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-38.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-38.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-38.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0719: etcdctl Snapshot Save & TLS Authentication #39
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-39.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-39.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-39.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0720: etcdctl Snapshot Save & TLS Authentication #40
**Domain:** Cluster Architecture | **Topic:** etcd Backup & Restore | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Save an etcd snapshot to `/opt/etcd-backup-40.db` using TLS certificates located at `/etc/kubernetes/pki/etcd/`. Verify the saved snapshot status table.

#### 💡 Solution (Command / Manifest)
```bash
ETCDCTL_API=3 etcdctl snapshot save /opt/etcd-backup-40.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification & Expected Output
```bash
ETCDCTL_API=3 etcdctl snapshot status /opt/etcd-backup-40.db --write-out=table
```

#### 🧠 Key Explanation & Exam Pro-Tip
Remember to export `ETCDCTL_API=3` before running `etcdctl`, otherwise it defaults to etcd v2 API and fails against Kubernetes v1.20+ clusters.

---

### Q0721: Scoped RBAC Role and ServiceAccount Assignment #1
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-1`, create a ServiceAccount named `deploy-bot-1`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-1`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-1
kubectl create sa deploy-bot-1 -n engineering-1
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-1
kubectl create rolebinding deploy-bot-1-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-1:deploy-bot-1 \
  -n engineering-1
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-1 --as=system:serviceaccount:engineering-1:deploy-bot-1
# Returns: yes
kubectl auth can-i delete pods -n engineering-1 --as=system:serviceaccount:engineering-1:deploy-bot-1
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0722: Scoped RBAC Role and ServiceAccount Assignment #2
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-2`, create a ServiceAccount named `deploy-bot-2`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-2`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-2
kubectl create sa deploy-bot-2 -n engineering-2
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-2
kubectl create rolebinding deploy-bot-2-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-2:deploy-bot-2 \
  -n engineering-2
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-2 --as=system:serviceaccount:engineering-2:deploy-bot-2
# Returns: yes
kubectl auth can-i delete pods -n engineering-2 --as=system:serviceaccount:engineering-2:deploy-bot-2
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0723: Scoped RBAC Role and ServiceAccount Assignment #3
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-3`, create a ServiceAccount named `deploy-bot-3`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-3`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-3
kubectl create sa deploy-bot-3 -n engineering-3
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-3
kubectl create rolebinding deploy-bot-3-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-3:deploy-bot-3 \
  -n engineering-3
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-3 --as=system:serviceaccount:engineering-3:deploy-bot-3
# Returns: yes
kubectl auth can-i delete pods -n engineering-3 --as=system:serviceaccount:engineering-3:deploy-bot-3
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0724: Scoped RBAC Role and ServiceAccount Assignment #4
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-4`, create a ServiceAccount named `deploy-bot-4`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-4`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-4
kubectl create sa deploy-bot-4 -n engineering-4
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-4
kubectl create rolebinding deploy-bot-4-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-4:deploy-bot-4 \
  -n engineering-4
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-4 --as=system:serviceaccount:engineering-4:deploy-bot-4
# Returns: yes
kubectl auth can-i delete pods -n engineering-4 --as=system:serviceaccount:engineering-4:deploy-bot-4
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0725: Scoped RBAC Role and ServiceAccount Assignment #5
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-5`, create a ServiceAccount named `deploy-bot-5`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-5`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-5
kubectl create sa deploy-bot-5 -n engineering-5
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-5
kubectl create rolebinding deploy-bot-5-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-5:deploy-bot-5 \
  -n engineering-5
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-5 --as=system:serviceaccount:engineering-5:deploy-bot-5
# Returns: yes
kubectl auth can-i delete pods -n engineering-5 --as=system:serviceaccount:engineering-5:deploy-bot-5
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0726: Scoped RBAC Role and ServiceAccount Assignment #6
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-6`, create a ServiceAccount named `deploy-bot-6`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-6`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-6
kubectl create sa deploy-bot-6 -n engineering-6
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-6
kubectl create rolebinding deploy-bot-6-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-6:deploy-bot-6 \
  -n engineering-6
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-6 --as=system:serviceaccount:engineering-6:deploy-bot-6
# Returns: yes
kubectl auth can-i delete pods -n engineering-6 --as=system:serviceaccount:engineering-6:deploy-bot-6
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0727: Scoped RBAC Role and ServiceAccount Assignment #7
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-7`, create a ServiceAccount named `deploy-bot-7`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-7`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-7
kubectl create sa deploy-bot-7 -n engineering-7
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-7
kubectl create rolebinding deploy-bot-7-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-7:deploy-bot-7 \
  -n engineering-7
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-7 --as=system:serviceaccount:engineering-7:deploy-bot-7
# Returns: yes
kubectl auth can-i delete pods -n engineering-7 --as=system:serviceaccount:engineering-7:deploy-bot-7
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0728: Scoped RBAC Role and ServiceAccount Assignment #8
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-8`, create a ServiceAccount named `deploy-bot-8`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-8`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-8
kubectl create sa deploy-bot-8 -n engineering-8
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-8
kubectl create rolebinding deploy-bot-8-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-8:deploy-bot-8 \
  -n engineering-8
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-8 --as=system:serviceaccount:engineering-8:deploy-bot-8
# Returns: yes
kubectl auth can-i delete pods -n engineering-8 --as=system:serviceaccount:engineering-8:deploy-bot-8
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0729: Scoped RBAC Role and ServiceAccount Assignment #9
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-9`, create a ServiceAccount named `deploy-bot-9`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-9`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-9
kubectl create sa deploy-bot-9 -n engineering-9
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-9
kubectl create rolebinding deploy-bot-9-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-9:deploy-bot-9 \
  -n engineering-9
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-9 --as=system:serviceaccount:engineering-9:deploy-bot-9
# Returns: yes
kubectl auth can-i delete pods -n engineering-9 --as=system:serviceaccount:engineering-9:deploy-bot-9
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0730: Scoped RBAC Role and ServiceAccount Assignment #10
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-10`, create a ServiceAccount named `deploy-bot-10`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-10`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-10
kubectl create sa deploy-bot-10 -n engineering-10
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-10
kubectl create rolebinding deploy-bot-10-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-10:deploy-bot-10 \
  -n engineering-10
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-10 --as=system:serviceaccount:engineering-10:deploy-bot-10
# Returns: yes
kubectl auth can-i delete pods -n engineering-10 --as=system:serviceaccount:engineering-10:deploy-bot-10
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0731: Scoped RBAC Role and ServiceAccount Assignment #11
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-11`, create a ServiceAccount named `deploy-bot-11`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-11`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-11
kubectl create sa deploy-bot-11 -n engineering-11
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-11
kubectl create rolebinding deploy-bot-11-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-11:deploy-bot-11 \
  -n engineering-11
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-11 --as=system:serviceaccount:engineering-11:deploy-bot-11
# Returns: yes
kubectl auth can-i delete pods -n engineering-11 --as=system:serviceaccount:engineering-11:deploy-bot-11
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0732: Scoped RBAC Role and ServiceAccount Assignment #12
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-12`, create a ServiceAccount named `deploy-bot-12`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-12`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-12
kubectl create sa deploy-bot-12 -n engineering-12
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-12
kubectl create rolebinding deploy-bot-12-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-12:deploy-bot-12 \
  -n engineering-12
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-12 --as=system:serviceaccount:engineering-12:deploy-bot-12
# Returns: yes
kubectl auth can-i delete pods -n engineering-12 --as=system:serviceaccount:engineering-12:deploy-bot-12
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0733: Scoped RBAC Role and ServiceAccount Assignment #13
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-13`, create a ServiceAccount named `deploy-bot-13`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-13`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-13
kubectl create sa deploy-bot-13 -n engineering-13
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-13
kubectl create rolebinding deploy-bot-13-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-13:deploy-bot-13 \
  -n engineering-13
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-13 --as=system:serviceaccount:engineering-13:deploy-bot-13
# Returns: yes
kubectl auth can-i delete pods -n engineering-13 --as=system:serviceaccount:engineering-13:deploy-bot-13
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0734: Scoped RBAC Role and ServiceAccount Assignment #14
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-14`, create a ServiceAccount named `deploy-bot-14`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-14`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-14
kubectl create sa deploy-bot-14 -n engineering-14
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-14
kubectl create rolebinding deploy-bot-14-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-14:deploy-bot-14 \
  -n engineering-14
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-14 --as=system:serviceaccount:engineering-14:deploy-bot-14
# Returns: yes
kubectl auth can-i delete pods -n engineering-14 --as=system:serviceaccount:engineering-14:deploy-bot-14
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0735: Scoped RBAC Role and ServiceAccount Assignment #15
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-15`, create a ServiceAccount named `deploy-bot-15`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-15`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-15
kubectl create sa deploy-bot-15 -n engineering-15
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-15
kubectl create rolebinding deploy-bot-15-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-15:deploy-bot-15 \
  -n engineering-15
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-15 --as=system:serviceaccount:engineering-15:deploy-bot-15
# Returns: yes
kubectl auth can-i delete pods -n engineering-15 --as=system:serviceaccount:engineering-15:deploy-bot-15
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0736: Scoped RBAC Role and ServiceAccount Assignment #16
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-16`, create a ServiceAccount named `deploy-bot-16`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-16`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-16
kubectl create sa deploy-bot-16 -n engineering-16
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-16
kubectl create rolebinding deploy-bot-16-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-16:deploy-bot-16 \
  -n engineering-16
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-16 --as=system:serviceaccount:engineering-16:deploy-bot-16
# Returns: yes
kubectl auth can-i delete pods -n engineering-16 --as=system:serviceaccount:engineering-16:deploy-bot-16
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0737: Scoped RBAC Role and ServiceAccount Assignment #17
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-17`, create a ServiceAccount named `deploy-bot-17`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-17`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-17
kubectl create sa deploy-bot-17 -n engineering-17
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-17
kubectl create rolebinding deploy-bot-17-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-17:deploy-bot-17 \
  -n engineering-17
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-17 --as=system:serviceaccount:engineering-17:deploy-bot-17
# Returns: yes
kubectl auth can-i delete pods -n engineering-17 --as=system:serviceaccount:engineering-17:deploy-bot-17
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0738: Scoped RBAC Role and ServiceAccount Assignment #18
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-18`, create a ServiceAccount named `deploy-bot-18`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-18`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-18
kubectl create sa deploy-bot-18 -n engineering-18
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-18
kubectl create rolebinding deploy-bot-18-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-18:deploy-bot-18 \
  -n engineering-18
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-18 --as=system:serviceaccount:engineering-18:deploy-bot-18
# Returns: yes
kubectl auth can-i delete pods -n engineering-18 --as=system:serviceaccount:engineering-18:deploy-bot-18
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0739: Scoped RBAC Role and ServiceAccount Assignment #19
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-19`, create a ServiceAccount named `deploy-bot-19`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-19`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-19
kubectl create sa deploy-bot-19 -n engineering-19
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-19
kubectl create rolebinding deploy-bot-19-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-19:deploy-bot-19 \
  -n engineering-19
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-19 --as=system:serviceaccount:engineering-19:deploy-bot-19
# Returns: yes
kubectl auth can-i delete pods -n engineering-19 --as=system:serviceaccount:engineering-19:deploy-bot-19
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0740: Scoped RBAC Role and ServiceAccount Assignment #20
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-20`, create a ServiceAccount named `deploy-bot-20`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-20`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-20
kubectl create sa deploy-bot-20 -n engineering-20
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-20
kubectl create rolebinding deploy-bot-20-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-20:deploy-bot-20 \
  -n engineering-20
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-20 --as=system:serviceaccount:engineering-20:deploy-bot-20
# Returns: yes
kubectl auth can-i delete pods -n engineering-20 --as=system:serviceaccount:engineering-20:deploy-bot-20
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0741: Scoped RBAC Role and ServiceAccount Assignment #21
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-21`, create a ServiceAccount named `deploy-bot-21`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-21`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-21
kubectl create sa deploy-bot-21 -n engineering-21
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-21
kubectl create rolebinding deploy-bot-21-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-21:deploy-bot-21 \
  -n engineering-21
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-21 --as=system:serviceaccount:engineering-21:deploy-bot-21
# Returns: yes
kubectl auth can-i delete pods -n engineering-21 --as=system:serviceaccount:engineering-21:deploy-bot-21
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0742: Scoped RBAC Role and ServiceAccount Assignment #22
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-22`, create a ServiceAccount named `deploy-bot-22`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-22`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-22
kubectl create sa deploy-bot-22 -n engineering-22
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-22
kubectl create rolebinding deploy-bot-22-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-22:deploy-bot-22 \
  -n engineering-22
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-22 --as=system:serviceaccount:engineering-22:deploy-bot-22
# Returns: yes
kubectl auth can-i delete pods -n engineering-22 --as=system:serviceaccount:engineering-22:deploy-bot-22
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0743: Scoped RBAC Role and ServiceAccount Assignment #23
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-23`, create a ServiceAccount named `deploy-bot-23`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-23`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-23
kubectl create sa deploy-bot-23 -n engineering-23
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-23
kubectl create rolebinding deploy-bot-23-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-23:deploy-bot-23 \
  -n engineering-23
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-23 --as=system:serviceaccount:engineering-23:deploy-bot-23
# Returns: yes
kubectl auth can-i delete pods -n engineering-23 --as=system:serviceaccount:engineering-23:deploy-bot-23
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0744: Scoped RBAC Role and ServiceAccount Assignment #24
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-24`, create a ServiceAccount named `deploy-bot-24`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-24`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-24
kubectl create sa deploy-bot-24 -n engineering-24
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-24
kubectl create rolebinding deploy-bot-24-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-24:deploy-bot-24 \
  -n engineering-24
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-24 --as=system:serviceaccount:engineering-24:deploy-bot-24
# Returns: yes
kubectl auth can-i delete pods -n engineering-24 --as=system:serviceaccount:engineering-24:deploy-bot-24
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0745: Scoped RBAC Role and ServiceAccount Assignment #25
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-25`, create a ServiceAccount named `deploy-bot-25`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-25`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-25
kubectl create sa deploy-bot-25 -n engineering-25
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-25
kubectl create rolebinding deploy-bot-25-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-25:deploy-bot-25 \
  -n engineering-25
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-25 --as=system:serviceaccount:engineering-25:deploy-bot-25
# Returns: yes
kubectl auth can-i delete pods -n engineering-25 --as=system:serviceaccount:engineering-25:deploy-bot-25
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0746: Scoped RBAC Role and ServiceAccount Assignment #26
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-26`, create a ServiceAccount named `deploy-bot-26`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-26`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-26
kubectl create sa deploy-bot-26 -n engineering-26
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-26
kubectl create rolebinding deploy-bot-26-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-26:deploy-bot-26 \
  -n engineering-26
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-26 --as=system:serviceaccount:engineering-26:deploy-bot-26
# Returns: yes
kubectl auth can-i delete pods -n engineering-26 --as=system:serviceaccount:engineering-26:deploy-bot-26
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0747: Scoped RBAC Role and ServiceAccount Assignment #27
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-27`, create a ServiceAccount named `deploy-bot-27`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-27`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-27
kubectl create sa deploy-bot-27 -n engineering-27
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-27
kubectl create rolebinding deploy-bot-27-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-27:deploy-bot-27 \
  -n engineering-27
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-27 --as=system:serviceaccount:engineering-27:deploy-bot-27
# Returns: yes
kubectl auth can-i delete pods -n engineering-27 --as=system:serviceaccount:engineering-27:deploy-bot-27
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0748: Scoped RBAC Role and ServiceAccount Assignment #28
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-28`, create a ServiceAccount named `deploy-bot-28`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-28`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-28
kubectl create sa deploy-bot-28 -n engineering-28
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-28
kubectl create rolebinding deploy-bot-28-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-28:deploy-bot-28 \
  -n engineering-28
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-28 --as=system:serviceaccount:engineering-28:deploy-bot-28
# Returns: yes
kubectl auth can-i delete pods -n engineering-28 --as=system:serviceaccount:engineering-28:deploy-bot-28
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0749: Scoped RBAC Role and ServiceAccount Assignment #29
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-29`, create a ServiceAccount named `deploy-bot-29`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-29`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-29
kubectl create sa deploy-bot-29 -n engineering-29
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-29
kubectl create rolebinding deploy-bot-29-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-29:deploy-bot-29 \
  -n engineering-29
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-29 --as=system:serviceaccount:engineering-29:deploy-bot-29
# Returns: yes
kubectl auth can-i delete pods -n engineering-29 --as=system:serviceaccount:engineering-29:deploy-bot-29
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0750: Scoped RBAC Role and ServiceAccount Assignment #30
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-30`, create a ServiceAccount named `deploy-bot-30`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-30`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-30
kubectl create sa deploy-bot-30 -n engineering-30
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-30
kubectl create rolebinding deploy-bot-30-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-30:deploy-bot-30 \
  -n engineering-30
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-30 --as=system:serviceaccount:engineering-30:deploy-bot-30
# Returns: yes
kubectl auth can-i delete pods -n engineering-30 --as=system:serviceaccount:engineering-30:deploy-bot-30
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0751: Scoped RBAC Role and ServiceAccount Assignment #31
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-31`, create a ServiceAccount named `deploy-bot-31`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-31`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-31
kubectl create sa deploy-bot-31 -n engineering-31
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-31
kubectl create rolebinding deploy-bot-31-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-31:deploy-bot-31 \
  -n engineering-31
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-31 --as=system:serviceaccount:engineering-31:deploy-bot-31
# Returns: yes
kubectl auth can-i delete pods -n engineering-31 --as=system:serviceaccount:engineering-31:deploy-bot-31
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0752: Scoped RBAC Role and ServiceAccount Assignment #32
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-32`, create a ServiceAccount named `deploy-bot-32`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-32`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-32
kubectl create sa deploy-bot-32 -n engineering-32
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-32
kubectl create rolebinding deploy-bot-32-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-32:deploy-bot-32 \
  -n engineering-32
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-32 --as=system:serviceaccount:engineering-32:deploy-bot-32
# Returns: yes
kubectl auth can-i delete pods -n engineering-32 --as=system:serviceaccount:engineering-32:deploy-bot-32
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0753: Scoped RBAC Role and ServiceAccount Assignment #33
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-33`, create a ServiceAccount named `deploy-bot-33`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-33`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-33
kubectl create sa deploy-bot-33 -n engineering-33
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-33
kubectl create rolebinding deploy-bot-33-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-33:deploy-bot-33 \
  -n engineering-33
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-33 --as=system:serviceaccount:engineering-33:deploy-bot-33
# Returns: yes
kubectl auth can-i delete pods -n engineering-33 --as=system:serviceaccount:engineering-33:deploy-bot-33
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0754: Scoped RBAC Role and ServiceAccount Assignment #34
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-34`, create a ServiceAccount named `deploy-bot-34`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-34`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-34
kubectl create sa deploy-bot-34 -n engineering-34
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-34
kubectl create rolebinding deploy-bot-34-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-34:deploy-bot-34 \
  -n engineering-34
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-34 --as=system:serviceaccount:engineering-34:deploy-bot-34
# Returns: yes
kubectl auth can-i delete pods -n engineering-34 --as=system:serviceaccount:engineering-34:deploy-bot-34
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0755: Scoped RBAC Role and ServiceAccount Assignment #35
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-35`, create a ServiceAccount named `deploy-bot-35`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-35`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-35
kubectl create sa deploy-bot-35 -n engineering-35
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-35
kubectl create rolebinding deploy-bot-35-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-35:deploy-bot-35 \
  -n engineering-35
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-35 --as=system:serviceaccount:engineering-35:deploy-bot-35
# Returns: yes
kubectl auth can-i delete pods -n engineering-35 --as=system:serviceaccount:engineering-35:deploy-bot-35
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0756: Scoped RBAC Role and ServiceAccount Assignment #36
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-36`, create a ServiceAccount named `deploy-bot-36`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-36`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-36
kubectl create sa deploy-bot-36 -n engineering-36
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-36
kubectl create rolebinding deploy-bot-36-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-36:deploy-bot-36 \
  -n engineering-36
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-36 --as=system:serviceaccount:engineering-36:deploy-bot-36
# Returns: yes
kubectl auth can-i delete pods -n engineering-36 --as=system:serviceaccount:engineering-36:deploy-bot-36
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0757: Scoped RBAC Role and ServiceAccount Assignment #37
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-37`, create a ServiceAccount named `deploy-bot-37`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-37`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-37
kubectl create sa deploy-bot-37 -n engineering-37
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-37
kubectl create rolebinding deploy-bot-37-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-37:deploy-bot-37 \
  -n engineering-37
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-37 --as=system:serviceaccount:engineering-37:deploy-bot-37
# Returns: yes
kubectl auth can-i delete pods -n engineering-37 --as=system:serviceaccount:engineering-37:deploy-bot-37
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0758: Scoped RBAC Role and ServiceAccount Assignment #38
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-38`, create a ServiceAccount named `deploy-bot-38`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-38`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-38
kubectl create sa deploy-bot-38 -n engineering-38
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-38
kubectl create rolebinding deploy-bot-38-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-38:deploy-bot-38 \
  -n engineering-38
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-38 --as=system:serviceaccount:engineering-38:deploy-bot-38
# Returns: yes
kubectl auth can-i delete pods -n engineering-38 --as=system:serviceaccount:engineering-38:deploy-bot-38
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0759: Scoped RBAC Role and ServiceAccount Assignment #39
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-39`, create a ServiceAccount named `deploy-bot-39`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-39`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-39
kubectl create sa deploy-bot-39 -n engineering-39
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-39
kubectl create rolebinding deploy-bot-39-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-39:deploy-bot-39 \
  -n engineering-39
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-39 --as=system:serviceaccount:engineering-39:deploy-bot-39
# Returns: yes
kubectl auth can-i delete pods -n engineering-39 --as=system:serviceaccount:engineering-39:deploy-bot-39
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0760: Scoped RBAC Role and ServiceAccount Assignment #40
**Domain:** Cluster Architecture | **Topic:** RBAC & Security | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
In namespace `engineering-40`, create a ServiceAccount named `deploy-bot-40`. Create a Role named `deployment-manager` that allows `create, get, list, update, delete` on `deployments` in API group `apps`. Bind this role to `deploy-bot-40`.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create ns engineering-40
kubectl create sa deploy-bot-40 -n engineering-40
kubectl create role deployment-manager \
  --verb=create,get,list,update,delete \
  --resource=deployments \
  -n engineering-40
kubectl create rolebinding deploy-bot-40-deploy-bind \
  --role=deployment-manager \
  --serviceaccount=engineering-40:deploy-bot-40 \
  -n engineering-40
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i create deployments -n engineering-40 --as=system:serviceaccount:engineering-40:deploy-bot-40
# Returns: yes
kubectl auth can-i delete pods -n engineering-40 --as=system:serviceaccount:engineering-40:deploy-bot-40
# Returns: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
Deployments belong to the `apps` API group. Using imperative `kubectl create role` automatically maps resources to their proper API group.

---

### Q0761: ClusterRole Node & PersistentVolume Inspection #1
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-1` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-1` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-1 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-1-global-bind \
  --clusterrole=global-viewer-1 \
  --user=auditor-user-1
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-1
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-1
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0762: ClusterRole Node & PersistentVolume Inspection #2
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-2` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-2` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-2 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-2-global-bind \
  --clusterrole=global-viewer-2 \
  --user=auditor-user-2
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-2
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-2
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0763: ClusterRole Node & PersistentVolume Inspection #3
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-3` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-3` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-3 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-3-global-bind \
  --clusterrole=global-viewer-3 \
  --user=auditor-user-3
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-3
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-3
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0764: ClusterRole Node & PersistentVolume Inspection #4
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-4` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-4` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-4 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-4-global-bind \
  --clusterrole=global-viewer-4 \
  --user=auditor-user-4
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-4
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-4
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0765: ClusterRole Node & PersistentVolume Inspection #5
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-5` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-5` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-5 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-5-global-bind \
  --clusterrole=global-viewer-5 \
  --user=auditor-user-5
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-5
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-5
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0766: ClusterRole Node & PersistentVolume Inspection #6
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-6` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-6` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-6 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-6-global-bind \
  --clusterrole=global-viewer-6 \
  --user=auditor-user-6
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-6
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-6
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0767: ClusterRole Node & PersistentVolume Inspection #7
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-7` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-7` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-7 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-7-global-bind \
  --clusterrole=global-viewer-7 \
  --user=auditor-user-7
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-7
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-7
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0768: ClusterRole Node & PersistentVolume Inspection #8
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-8` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-8` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-8 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-8-global-bind \
  --clusterrole=global-viewer-8 \
  --user=auditor-user-8
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-8
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-8
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0769: ClusterRole Node & PersistentVolume Inspection #9
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-9` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-9` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-9 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-9-global-bind \
  --clusterrole=global-viewer-9 \
  --user=auditor-user-9
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-9
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-9
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0770: ClusterRole Node & PersistentVolume Inspection #10
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-10` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-10` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-10 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-10-global-bind \
  --clusterrole=global-viewer-10 \
  --user=auditor-user-10
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-10
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-10
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0771: ClusterRole Node & PersistentVolume Inspection #11
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-11` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-11` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-11 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-11-global-bind \
  --clusterrole=global-viewer-11 \
  --user=auditor-user-11
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-11
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-11
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0772: ClusterRole Node & PersistentVolume Inspection #12
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-12` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-12` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-12 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-12-global-bind \
  --clusterrole=global-viewer-12 \
  --user=auditor-user-12
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-12
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-12
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0773: ClusterRole Node & PersistentVolume Inspection #13
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-13` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-13` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-13 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-13-global-bind \
  --clusterrole=global-viewer-13 \
  --user=auditor-user-13
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-13
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-13
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0774: ClusterRole Node & PersistentVolume Inspection #14
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-14` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-14` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-14 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-14-global-bind \
  --clusterrole=global-viewer-14 \
  --user=auditor-user-14
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-14
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-14
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0775: ClusterRole Node & PersistentVolume Inspection #15
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-15` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-15` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-15 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-15-global-bind \
  --clusterrole=global-viewer-15 \
  --user=auditor-user-15
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-15
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-15
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0776: ClusterRole Node & PersistentVolume Inspection #16
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-16` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-16` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-16 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-16-global-bind \
  --clusterrole=global-viewer-16 \
  --user=auditor-user-16
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-16
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-16
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0777: ClusterRole Node & PersistentVolume Inspection #17
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-17` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-17` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-17 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-17-global-bind \
  --clusterrole=global-viewer-17 \
  --user=auditor-user-17
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-17
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-17
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0778: ClusterRole Node & PersistentVolume Inspection #18
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-18` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-18` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-18 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-18-global-bind \
  --clusterrole=global-viewer-18 \
  --user=auditor-user-18
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-18
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-18
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0779: ClusterRole Node & PersistentVolume Inspection #19
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-19` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-19` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-19 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-19-global-bind \
  --clusterrole=global-viewer-19 \
  --user=auditor-user-19
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-19
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-19
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0780: ClusterRole Node & PersistentVolume Inspection #20
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-20` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-20` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-20 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-20-global-bind \
  --clusterrole=global-viewer-20 \
  --user=auditor-user-20
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-20
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-20
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0781: ClusterRole Node & PersistentVolume Inspection #21
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-21` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-21` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-21 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-21-global-bind \
  --clusterrole=global-viewer-21 \
  --user=auditor-user-21
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-21
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-21
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0782: ClusterRole Node & PersistentVolume Inspection #22
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-22` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-22` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-22 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-22-global-bind \
  --clusterrole=global-viewer-22 \
  --user=auditor-user-22
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-22
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-22
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0783: ClusterRole Node & PersistentVolume Inspection #23
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-23` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-23` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-23 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-23-global-bind \
  --clusterrole=global-viewer-23 \
  --user=auditor-user-23
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-23
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-23
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0784: ClusterRole Node & PersistentVolume Inspection #24
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-24` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-24` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-24 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-24-global-bind \
  --clusterrole=global-viewer-24 \
  --user=auditor-user-24
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-24
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-24
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0785: ClusterRole Node & PersistentVolume Inspection #25
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-25` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-25` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-25 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-25-global-bind \
  --clusterrole=global-viewer-25 \
  --user=auditor-user-25
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-25
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-25
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0786: ClusterRole Node & PersistentVolume Inspection #26
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-26` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-26` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-26 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-26-global-bind \
  --clusterrole=global-viewer-26 \
  --user=auditor-user-26
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-26
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-26
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0787: ClusterRole Node & PersistentVolume Inspection #27
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-27` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-27` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-27 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-27-global-bind \
  --clusterrole=global-viewer-27 \
  --user=auditor-user-27
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-27
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-27
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0788: ClusterRole Node & PersistentVolume Inspection #28
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-28` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-28` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-28 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-28-global-bind \
  --clusterrole=global-viewer-28 \
  --user=auditor-user-28
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-28
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-28
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0789: ClusterRole Node & PersistentVolume Inspection #29
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-29` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-29` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-29 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-29-global-bind \
  --clusterrole=global-viewer-29 \
  --user=auditor-user-29
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-29
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-29
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0790: ClusterRole Node & PersistentVolume Inspection #30
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-30` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-30` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-30 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-30-global-bind \
  --clusterrole=global-viewer-30 \
  --user=auditor-user-30
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-30
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-30
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0791: ClusterRole Node & PersistentVolume Inspection #31
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-31` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-31` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-31 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-31-global-bind \
  --clusterrole=global-viewer-31 \
  --user=auditor-user-31
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-31
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-31
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0792: ClusterRole Node & PersistentVolume Inspection #32
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-32` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-32` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-32 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-32-global-bind \
  --clusterrole=global-viewer-32 \
  --user=auditor-user-32
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-32
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-32
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0793: ClusterRole Node & PersistentVolume Inspection #33
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-33` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-33` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-33 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-33-global-bind \
  --clusterrole=global-viewer-33 \
  --user=auditor-user-33
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-33
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-33
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0794: ClusterRole Node & PersistentVolume Inspection #34
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-34` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-34` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-34 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-34-global-bind \
  --clusterrole=global-viewer-34 \
  --user=auditor-user-34
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-34
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-34
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0795: ClusterRole Node & PersistentVolume Inspection #35
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-35` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-35` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-35 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-35-global-bind \
  --clusterrole=global-viewer-35 \
  --user=auditor-user-35
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-35
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-35
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0796: ClusterRole Node & PersistentVolume Inspection #36
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-36` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-36` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-36 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-36-global-bind \
  --clusterrole=global-viewer-36 \
  --user=auditor-user-36
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-36
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-36
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0797: ClusterRole Node & PersistentVolume Inspection #37
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-37` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-37` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-37 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-37-global-bind \
  --clusterrole=global-viewer-37 \
  --user=auditor-user-37
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-37
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-37
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0798: ClusterRole Node & PersistentVolume Inspection #38
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-38` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-38` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-38 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-38-global-bind \
  --clusterrole=global-viewer-38 \
  --user=auditor-user-38
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-38
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-38
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0799: ClusterRole Node & PersistentVolume Inspection #39
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-39` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-39` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-39 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-39-global-bind \
  --clusterrole=global-viewer-39 \
  --user=auditor-user-39
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-39
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-39
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

### Q0800: ClusterRole Node & PersistentVolume Inspection #40
**Domain:** Cluster Architecture | **Topic:** ClusterRoles | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a ClusterRole named `global-viewer-40` granting `get, list` permissions across cluster-scoped resources `nodes` and `persistentvolumes`. Bind it to user `auditor-user-40` via a ClusterRoleBinding.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create clusterrole global-viewer-40 \
  --verb=get,list \
  --resource=nodes,persistentvolumes

kubectl create clusterrolebinding auditor-user-40-global-bind \
  --clusterrole=global-viewer-40 \
  --user=auditor-user-40
```

#### 🔍 Verification & Expected Output
```bash
kubectl auth can-i get nodes --as=auditor-user-40
# Output: yes
kubectl auth can-i delete pv --as=auditor-user-40
# Output: no
```

#### 🧠 Key Explanation & Exam Pro-Tip
ClusterRoles operate cluster-wide and are required when granting access to non-namespaced resources such as Nodes, PVs, and StorageClasses.

---

