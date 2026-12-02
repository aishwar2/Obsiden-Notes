---
title: "CKA Module 3: Storage & Security Context (150 Questions)"
tags:
  - kubernetes
  - cka
  - question-bank
  - devops
  - hands-on
created: 2026-11-01
updated: 2026-11-01
---

# CKA Module 3: Storage & Security Context (150 Questions)

> 📚 **Part of CKA 1000 Question Bank** | Master Index: [[00_CKA_1000_Master_Index]]  
> **Domain:** Storage | **Total Labs in this Module:** 150

---

### Q0451: HostPath Volume Mount with DirectoryOrCreate #1
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-1` running `busybox` that mounts host directory `/var/data/vol-1` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-1
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-1
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-1.yaml
kubectl exec host-logger-1 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0452: HostPath Volume Mount with DirectoryOrCreate #2
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-2` running `busybox` that mounts host directory `/var/data/vol-2` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-2
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-2
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-2.yaml
kubectl exec host-logger-2 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0453: HostPath Volume Mount with DirectoryOrCreate #3
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-3` running `busybox` that mounts host directory `/var/data/vol-3` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-3
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-3
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-3.yaml
kubectl exec host-logger-3 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0454: HostPath Volume Mount with DirectoryOrCreate #4
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-4` running `busybox` that mounts host directory `/var/data/vol-4` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-4
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-4
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-4.yaml
kubectl exec host-logger-4 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0455: HostPath Volume Mount with DirectoryOrCreate #5
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-5` running `busybox` that mounts host directory `/var/data/vol-5` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-5
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-5
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-5.yaml
kubectl exec host-logger-5 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0456: HostPath Volume Mount with DirectoryOrCreate #6
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-6` running `busybox` that mounts host directory `/var/data/vol-6` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-6
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-6
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-6.yaml
kubectl exec host-logger-6 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0457: HostPath Volume Mount with DirectoryOrCreate #7
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-7` running `busybox` that mounts host directory `/var/data/vol-7` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-7
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-7
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-7.yaml
kubectl exec host-logger-7 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0458: HostPath Volume Mount with DirectoryOrCreate #8
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-8` running `busybox` that mounts host directory `/var/data/vol-8` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-8
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-8
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-8.yaml
kubectl exec host-logger-8 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0459: HostPath Volume Mount with DirectoryOrCreate #9
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-9` running `busybox` that mounts host directory `/var/data/vol-9` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-9
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-9
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-9.yaml
kubectl exec host-logger-9 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0460: HostPath Volume Mount with DirectoryOrCreate #10
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-10` running `busybox` that mounts host directory `/var/data/vol-10` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-10
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-10
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-10.yaml
kubectl exec host-logger-10 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0461: HostPath Volume Mount with DirectoryOrCreate #11
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-11` running `busybox` that mounts host directory `/var/data/vol-11` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-11
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-11
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-11.yaml
kubectl exec host-logger-11 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0462: HostPath Volume Mount with DirectoryOrCreate #12
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-12` running `busybox` that mounts host directory `/var/data/vol-12` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-12
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-12
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-12.yaml
kubectl exec host-logger-12 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0463: HostPath Volume Mount with DirectoryOrCreate #13
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-13` running `busybox` that mounts host directory `/var/data/vol-13` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-13
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-13
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-13.yaml
kubectl exec host-logger-13 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0464: HostPath Volume Mount with DirectoryOrCreate #14
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-14` running `busybox` that mounts host directory `/var/data/vol-14` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-14
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-14
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-14.yaml
kubectl exec host-logger-14 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0465: HostPath Volume Mount with DirectoryOrCreate #15
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-15` running `busybox` that mounts host directory `/var/data/vol-15` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-15
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-15
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-15.yaml
kubectl exec host-logger-15 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0466: HostPath Volume Mount with DirectoryOrCreate #16
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-16` running `busybox` that mounts host directory `/var/data/vol-16` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-16
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-16
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-16.yaml
kubectl exec host-logger-16 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0467: HostPath Volume Mount with DirectoryOrCreate #17
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-17` running `busybox` that mounts host directory `/var/data/vol-17` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-17
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-17
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-17.yaml
kubectl exec host-logger-17 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0468: HostPath Volume Mount with DirectoryOrCreate #18
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-18` running `busybox` that mounts host directory `/var/data/vol-18` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-18
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-18
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-18.yaml
kubectl exec host-logger-18 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0469: HostPath Volume Mount with DirectoryOrCreate #19
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-19` running `busybox` that mounts host directory `/var/data/vol-19` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-19
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-19
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-19.yaml
kubectl exec host-logger-19 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0470: HostPath Volume Mount with DirectoryOrCreate #20
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-20` running `busybox` that mounts host directory `/var/data/vol-20` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-20
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-20
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-20.yaml
kubectl exec host-logger-20 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0471: HostPath Volume Mount with DirectoryOrCreate #21
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-21` running `busybox` that mounts host directory `/var/data/vol-21` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-21
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-21
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-21.yaml
kubectl exec host-logger-21 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0472: HostPath Volume Mount with DirectoryOrCreate #22
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-22` running `busybox` that mounts host directory `/var/data/vol-22` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-22
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-22
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-22.yaml
kubectl exec host-logger-22 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0473: HostPath Volume Mount with DirectoryOrCreate #23
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-23` running `busybox` that mounts host directory `/var/data/vol-23` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-23
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-23
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-23.yaml
kubectl exec host-logger-23 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0474: HostPath Volume Mount with DirectoryOrCreate #24
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-24` running `busybox` that mounts host directory `/var/data/vol-24` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-24
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-24
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-24.yaml
kubectl exec host-logger-24 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0475: HostPath Volume Mount with DirectoryOrCreate #25
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-25` running `busybox` that mounts host directory `/var/data/vol-25` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-25
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-25
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-25.yaml
kubectl exec host-logger-25 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0476: HostPath Volume Mount with DirectoryOrCreate #26
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-26` running `busybox` that mounts host directory `/var/data/vol-26` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-26
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-26
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-26.yaml
kubectl exec host-logger-26 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0477: HostPath Volume Mount with DirectoryOrCreate #27
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-27` running `busybox` that mounts host directory `/var/data/vol-27` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-27
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-27
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-27.yaml
kubectl exec host-logger-27 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0478: HostPath Volume Mount with DirectoryOrCreate #28
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-28` running `busybox` that mounts host directory `/var/data/vol-28` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-28
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-28
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-28.yaml
kubectl exec host-logger-28 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0479: HostPath Volume Mount with DirectoryOrCreate #29
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-29` running `busybox` that mounts host directory `/var/data/vol-29` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-29
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-29
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-29.yaml
kubectl exec host-logger-29 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0480: HostPath Volume Mount with DirectoryOrCreate #30
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-30` running `busybox` that mounts host directory `/var/data/vol-30` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-30
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-30
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-30.yaml
kubectl exec host-logger-30 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0481: HostPath Volume Mount with DirectoryOrCreate #31
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-31` running `busybox` that mounts host directory `/var/data/vol-31` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-31
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-31
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-31.yaml
kubectl exec host-logger-31 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0482: HostPath Volume Mount with DirectoryOrCreate #32
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-32` running `busybox` that mounts host directory `/var/data/vol-32` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-32
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-32
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-32.yaml
kubectl exec host-logger-32 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0483: HostPath Volume Mount with DirectoryOrCreate #33
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-33` running `busybox` that mounts host directory `/var/data/vol-33` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-33
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-33
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-33.yaml
kubectl exec host-logger-33 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0484: HostPath Volume Mount with DirectoryOrCreate #34
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-34` running `busybox` that mounts host directory `/var/data/vol-34` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-34
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-34
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-34.yaml
kubectl exec host-logger-34 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0485: HostPath Volume Mount with DirectoryOrCreate #35
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-35` running `busybox` that mounts host directory `/var/data/vol-35` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-35
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-35
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-35.yaml
kubectl exec host-logger-35 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0486: HostPath Volume Mount with DirectoryOrCreate #36
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-36` running `busybox` that mounts host directory `/var/data/vol-36` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-36
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-36
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-36.yaml
kubectl exec host-logger-36 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0487: HostPath Volume Mount with DirectoryOrCreate #37
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-37` running `busybox` that mounts host directory `/var/data/vol-37` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-37
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-37
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-37.yaml
kubectl exec host-logger-37 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0488: HostPath Volume Mount with DirectoryOrCreate #38
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-38` running `busybox` that mounts host directory `/var/data/vol-38` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-38
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-38
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-38.yaml
kubectl exec host-logger-38 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0489: HostPath Volume Mount with DirectoryOrCreate #39
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-39` running `busybox` that mounts host directory `/var/data/vol-39` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-39
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-39
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-39.yaml
kubectl exec host-logger-39 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0490: HostPath Volume Mount with DirectoryOrCreate #40
**Domain:** Storage | **Topic:** Pod Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `host-logger-40` running `busybox` that mounts host directory `/var/data/vol-40` to container path `/mnt/logs` using `type: DirectoryOrCreate`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: host-logger-40
spec:
  volumes:
  - name: host-dir
    hostPath:
      path: /var/data/vol-40
      type: DirectoryOrCreate
  containers:
  - name: logger
    image: busybox
    command: ["sh", "-c", "echo 'Host volume ready' > /mnt/logs/status.txt && sleep 3600"]
    volumeMounts:
    - name: host-dir
      mountPath: /mnt/logs
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f host-vol-40.yaml
kubectl exec host-logger-40 -- cat /mnt/logs/status.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
`DirectoryOrCreate` ensures the hostPath directory is automatically initialized if it does not already exist on the worker node.

---

### Q0491: ConfigMap Volume Mount with SubPath #1
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-1` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-1 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-1
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-1
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-1 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0492: ConfigMap Volume Mount with SubPath #2
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-2` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-2 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-2
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-2
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-2 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0493: ConfigMap Volume Mount with SubPath #3
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-3` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-3 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-3
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-3
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-3 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0494: ConfigMap Volume Mount with SubPath #4
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-4` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-4 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-4
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-4
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-4 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0495: ConfigMap Volume Mount with SubPath #5
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-5` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-5 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-5
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-5
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-5 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0496: ConfigMap Volume Mount with SubPath #6
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-6` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-6 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-6
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-6
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-6 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0497: ConfigMap Volume Mount with SubPath #7
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-7` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-7 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-7
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-7
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-7 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0498: ConfigMap Volume Mount with SubPath #8
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-8` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-8 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-8
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-8
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-8 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0499: ConfigMap Volume Mount with SubPath #9
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-9` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-9 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-9
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-9
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-9 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0500: ConfigMap Volume Mount with SubPath #10
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-10` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-10 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-10
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-10
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-10 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0501: ConfigMap Volume Mount with SubPath #11
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-11` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-11 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-11
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-11
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-11 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0502: ConfigMap Volume Mount with SubPath #12
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-12` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-12 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-12
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-12
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-12 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0503: ConfigMap Volume Mount with SubPath #13
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-13` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-13 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-13
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-13
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-13 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0504: ConfigMap Volume Mount with SubPath #14
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-14` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-14 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-14
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-14
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-14 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0505: ConfigMap Volume Mount with SubPath #15
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-15` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-15 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-15
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-15
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-15 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0506: ConfigMap Volume Mount with SubPath #16
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-16` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-16 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-16
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-16
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-16 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0507: ConfigMap Volume Mount with SubPath #17
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-17` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-17 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-17
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-17
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-17 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0508: ConfigMap Volume Mount with SubPath #18
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-18` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-18 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-18
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-18
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-18 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0509: ConfigMap Volume Mount with SubPath #19
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-19` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-19 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-19
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-19
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-19 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0510: ConfigMap Volume Mount with SubPath #20
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-20` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-20 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-20
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-20
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-20 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0511: ConfigMap Volume Mount with SubPath #21
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-21` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-21 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-21
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-21
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-21 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0512: ConfigMap Volume Mount with SubPath #22
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-22` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-22 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-22
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-22
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-22 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0513: ConfigMap Volume Mount with SubPath #23
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-23` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-23 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-23
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-23
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-23 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0514: ConfigMap Volume Mount with SubPath #24
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-24` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-24 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-24
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-24
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-24 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0515: ConfigMap Volume Mount with SubPath #25
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-25` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-25 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-25
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-25
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-25 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0516: ConfigMap Volume Mount with SubPath #26
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-26` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-26 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-26
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-26
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-26 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0517: ConfigMap Volume Mount with SubPath #27
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-27` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-27 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-27
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-27
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-27 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0518: ConfigMap Volume Mount with SubPath #28
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-28` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-28 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-28
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-28
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-28 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0519: ConfigMap Volume Mount with SubPath #29
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-29` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-29 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-29
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-29
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-29 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0520: ConfigMap Volume Mount with SubPath #30
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-30` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-30 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-30
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-30
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-30 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0521: ConfigMap Volume Mount with SubPath #31
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-31` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-31 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-31
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-31
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-31 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0522: ConfigMap Volume Mount with SubPath #32
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-32` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-32 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-32
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-32
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-32 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0523: ConfigMap Volume Mount with SubPath #33
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-33` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-33 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-33
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-33
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-33 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0524: ConfigMap Volume Mount with SubPath #34
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-34` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-34 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-34
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-34
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-34 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0525: ConfigMap Volume Mount with SubPath #35
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-35` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-35 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-35
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-35
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-35 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0526: ConfigMap Volume Mount with SubPath #36
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-36` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-36 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-36
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-36
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-36 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0527: ConfigMap Volume Mount with SubPath #37
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-37` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-37 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-37
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-37
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-37 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0528: ConfigMap Volume Mount with SubPath #38
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-38` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-38 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-38
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-38
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-38 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0529: ConfigMap Volume Mount with SubPath #39
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-39` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-39 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-39
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-39
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-39 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0530: ConfigMap Volume Mount with SubPath #40
**Domain:** Storage | **Topic:** ConfigMaps & Volumes | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
1. Create a ConfigMap `nginx-conf-40` containing key `custom.conf` with value `server { listen 8080; }`.
2. Mount `custom.conf` into an Nginx pod at `/etc/nginx/conf.d/custom.conf` without overwriting other files in that directory (use `subPath`).

#### 💡 Solution (Command / Manifest)
```bash
kubectl create configmap nginx-conf-40 --from-literal=custom.conf='server { listen 8080; }'
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-custom-40
spec:
  volumes:
  - name: conf-vol
    configMap:
      name: nginx-conf-40
  containers:
  - name: web
    image: nginx:alpine
    volumeMounts:
    - name: conf-vol
      mountPath: /etc/nginx/conf.d/custom.conf
      subPath: custom.conf
```

#### 🔍 Verification & Expected Output
```bash
kubectl exec nginx-custom-40 -- cat /etc/nginx/conf.d/custom.conf
```

#### 🧠 Key Explanation & Exam Pro-Tip
Mounting a volume to a directory normally masks all existing files. Using `subPath` mounts only the individual file into the directory, preserving existing contents.

---

### Q0531: PersistentVolume & Claim Binding with Retain Policy #1
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-1` with capacity `2Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-1` requesting `2Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-1
spec:
  capacity:
    storage: 2Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-1
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-1
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 2Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-1.yaml
kubectl get pvc pvc-store-1
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0532: PersistentVolume & Claim Binding with Retain Policy #2
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-2` with capacity `3Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-2` requesting `3Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-2
spec:
  capacity:
    storage: 3Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-2
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-2
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 3Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-2.yaml
kubectl get pvc pvc-store-2
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0533: PersistentVolume & Claim Binding with Retain Policy #3
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-3` with capacity `4Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-3` requesting `4Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-3
spec:
  capacity:
    storage: 4Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-3
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-3
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 4Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-3.yaml
kubectl get pvc pvc-store-3
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0534: PersistentVolume & Claim Binding with Retain Policy #4
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-4` with capacity `5Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-4` requesting `5Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-4
spec:
  capacity:
    storage: 5Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-4
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-4
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 5Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-4.yaml
kubectl get pvc pvc-store-4
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0535: PersistentVolume & Claim Binding with Retain Policy #5
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-5` with capacity `1Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-5` requesting `1Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-5
spec:
  capacity:
    storage: 1Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-5
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-5
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-5.yaml
kubectl get pvc pvc-store-5
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0536: PersistentVolume & Claim Binding with Retain Policy #6
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-6` with capacity `2Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-6` requesting `2Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-6
spec:
  capacity:
    storage: 2Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-6
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-6
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 2Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-6.yaml
kubectl get pvc pvc-store-6
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0537: PersistentVolume & Claim Binding with Retain Policy #7
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-7` with capacity `3Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-7` requesting `3Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-7
spec:
  capacity:
    storage: 3Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-7
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-7
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 3Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-7.yaml
kubectl get pvc pvc-store-7
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0538: PersistentVolume & Claim Binding with Retain Policy #8
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-8` with capacity `4Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-8` requesting `4Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-8
spec:
  capacity:
    storage: 4Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-8
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-8
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 4Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-8.yaml
kubectl get pvc pvc-store-8
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0539: PersistentVolume & Claim Binding with Retain Policy #9
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-9` with capacity `5Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-9` requesting `5Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-9
spec:
  capacity:
    storage: 5Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-9
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-9
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 5Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-9.yaml
kubectl get pvc pvc-store-9
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0540: PersistentVolume & Claim Binding with Retain Policy #10
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-10` with capacity `1Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-10` requesting `1Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-10
spec:
  capacity:
    storage: 1Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-10
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-10
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-10.yaml
kubectl get pvc pvc-store-10
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0541: PersistentVolume & Claim Binding with Retain Policy #11
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-11` with capacity `2Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-11` requesting `2Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-11
spec:
  capacity:
    storage: 2Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-11
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-11
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 2Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-11.yaml
kubectl get pvc pvc-store-11
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0542: PersistentVolume & Claim Binding with Retain Policy #12
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-12` with capacity `3Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-12` requesting `3Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-12
spec:
  capacity:
    storage: 3Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-12
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-12
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 3Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-12.yaml
kubectl get pvc pvc-store-12
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0543: PersistentVolume & Claim Binding with Retain Policy #13
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-13` with capacity `4Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-13` requesting `4Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-13
spec:
  capacity:
    storage: 4Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-13
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-13
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 4Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-13.yaml
kubectl get pvc pvc-store-13
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0544: PersistentVolume & Claim Binding with Retain Policy #14
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-14` with capacity `5Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-14` requesting `5Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-14
spec:
  capacity:
    storage: 5Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-14
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-14
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 5Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-14.yaml
kubectl get pvc pvc-store-14
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0545: PersistentVolume & Claim Binding with Retain Policy #15
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-15` with capacity `1Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-15` requesting `1Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-15
spec:
  capacity:
    storage: 1Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-15
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-15
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-15.yaml
kubectl get pvc pvc-store-15
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0546: PersistentVolume & Claim Binding with Retain Policy #16
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-16` with capacity `2Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-16` requesting `2Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-16
spec:
  capacity:
    storage: 2Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-16
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-16
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 2Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-16.yaml
kubectl get pvc pvc-store-16
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0547: PersistentVolume & Claim Binding with Retain Policy #17
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-17` with capacity `3Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-17` requesting `3Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-17
spec:
  capacity:
    storage: 3Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-17
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-17
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 3Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-17.yaml
kubectl get pvc pvc-store-17
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0548: PersistentVolume & Claim Binding with Retain Policy #18
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-18` with capacity `4Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-18` requesting `4Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-18
spec:
  capacity:
    storage: 4Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-18
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-18
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 4Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-18.yaml
kubectl get pvc pvc-store-18
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0549: PersistentVolume & Claim Binding with Retain Policy #19
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-19` with capacity `5Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-19` requesting `5Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-19
spec:
  capacity:
    storage: 5Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-19
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-19
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 5Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-19.yaml
kubectl get pvc pvc-store-19
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0550: PersistentVolume & Claim Binding with Retain Policy #20
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-20` with capacity `1Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-20` requesting `1Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-20
spec:
  capacity:
    storage: 1Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-20
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-20
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-20.yaml
kubectl get pvc pvc-store-20
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0551: PersistentVolume & Claim Binding with Retain Policy #21
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-21` with capacity `2Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-21` requesting `2Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-21
spec:
  capacity:
    storage: 2Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-21
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-21
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 2Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-21.yaml
kubectl get pvc pvc-store-21
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0552: PersistentVolume & Claim Binding with Retain Policy #22
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-22` with capacity `3Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-22` requesting `3Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-22
spec:
  capacity:
    storage: 3Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-22
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-22
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 3Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-22.yaml
kubectl get pvc pvc-store-22
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0553: PersistentVolume & Claim Binding with Retain Policy #23
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-23` with capacity `4Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-23` requesting `4Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-23
spec:
  capacity:
    storage: 4Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-23
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-23
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 4Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-23.yaml
kubectl get pvc pvc-store-23
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0554: PersistentVolume & Claim Binding with Retain Policy #24
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-24` with capacity `5Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-24` requesting `5Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-24
spec:
  capacity:
    storage: 5Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-24
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-24
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 5Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-24.yaml
kubectl get pvc pvc-store-24
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0555: PersistentVolume & Claim Binding with Retain Policy #25
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-25` with capacity `1Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-25` requesting `1Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-25
spec:
  capacity:
    storage: 1Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-25
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-25
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-25.yaml
kubectl get pvc pvc-store-25
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0556: PersistentVolume & Claim Binding with Retain Policy #26
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-26` with capacity `2Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-26` requesting `2Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-26
spec:
  capacity:
    storage: 2Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-26
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-26
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 2Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-26.yaml
kubectl get pvc pvc-store-26
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0557: PersistentVolume & Claim Binding with Retain Policy #27
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-27` with capacity `3Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-27` requesting `3Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-27
spec:
  capacity:
    storage: 3Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-27
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-27
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 3Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-27.yaml
kubectl get pvc pvc-store-27
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0558: PersistentVolume & Claim Binding with Retain Policy #28
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-28` with capacity `4Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-28` requesting `4Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-28
spec:
  capacity:
    storage: 4Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-28
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-28
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 4Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-28.yaml
kubectl get pvc pvc-store-28
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0559: PersistentVolume & Claim Binding with Retain Policy #29
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-29` with capacity `5Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-29` requesting `5Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-29
spec:
  capacity:
    storage: 5Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-29
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-29
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 5Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-29.yaml
kubectl get pvc pvc-store-29
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0560: PersistentVolume & Claim Binding with Retain Policy #30
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-30` with capacity `1Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-30` requesting `1Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-30
spec:
  capacity:
    storage: 1Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-30
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-30
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-30.yaml
kubectl get pvc pvc-store-30
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0561: PersistentVolume & Claim Binding with Retain Policy #31
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-31` with capacity `2Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-31` requesting `2Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-31
spec:
  capacity:
    storage: 2Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-31
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-31
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 2Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-31.yaml
kubectl get pvc pvc-store-31
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0562: PersistentVolume & Claim Binding with Retain Policy #32
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-32` with capacity `3Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-32` requesting `3Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-32
spec:
  capacity:
    storage: 3Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-32
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-32
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 3Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-32.yaml
kubectl get pvc pvc-store-32
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0563: PersistentVolume & Claim Binding with Retain Policy #33
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-33` with capacity `4Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-33` requesting `4Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-33
spec:
  capacity:
    storage: 4Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-33
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-33
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 4Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-33.yaml
kubectl get pvc pvc-store-33
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0564: PersistentVolume & Claim Binding with Retain Policy #34
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-34` with capacity `5Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-34` requesting `5Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-34
spec:
  capacity:
    storage: 5Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-34
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-34
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 5Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-34.yaml
kubectl get pvc pvc-store-34
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0565: PersistentVolume & Claim Binding with Retain Policy #35
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-35` with capacity `1Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-35` requesting `1Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-35
spec:
  capacity:
    storage: 1Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-35
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-35
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-35.yaml
kubectl get pvc pvc-store-35
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0566: PersistentVolume & Claim Binding with Retain Policy #36
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-36` with capacity `2Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-36` requesting `2Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-36
spec:
  capacity:
    storage: 2Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-36
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-36
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 2Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-36.yaml
kubectl get pvc pvc-store-36
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0567: PersistentVolume & Claim Binding with Retain Policy #37
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-37` with capacity `3Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-37` requesting `3Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-37
spec:
  capacity:
    storage: 3Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-37
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-37
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 3Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-37.yaml
kubectl get pvc pvc-store-37
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0568: PersistentVolume & Claim Binding with Retain Policy #38
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-38` with capacity `4Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-38` requesting `4Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-38
spec:
  capacity:
    storage: 4Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-38
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-38
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 4Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-38.yaml
kubectl get pvc pvc-store-38
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0569: PersistentVolume & Claim Binding with Retain Policy #39
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-39` with capacity `5Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-39` requesting `5Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-39
spec:
  capacity:
    storage: 5Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-39
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-39
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 5Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-39.yaml
kubectl get pvc pvc-store-39
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0570: PersistentVolume & Claim Binding with Retain Policy #40
**Domain:** Storage | **Topic:** PV & PVC Lifecycle | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a PersistentVolume `pv-store-40` with capacity `1Gi`, `ReadWriteOnce`, `storageClassName: manual`, and `persistentVolumeReclaimPolicy: Retain`. Then create a PVC `pvc-store-40` requesting `1Gi`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv-store-40
spec:
  capacity:
    storage: 1Gi
  accessModes:
  - ReadWriteOnce
  storageClassName: manual
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /data/store-40
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-store-40
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pv-pvc-40.yaml
kubectl get pvc pvc-store-40
# STATUS must be Bound
```

#### 🧠 Key Explanation & Exam Pro-Tip
For a PVC to bind to a PV, the `storageClassName`, `accessModes`, and capacity criteria must be satisfied.

---

### Q0571: StorageClass with WaitForFirstConsumer & Expansion #1
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-1` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-1
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-1
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0572: StorageClass with WaitForFirstConsumer & Expansion #2
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-2` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-2
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-2
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0573: StorageClass with WaitForFirstConsumer & Expansion #3
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-3` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-3
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-3
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0574: StorageClass with WaitForFirstConsumer & Expansion #4
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-4` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-4
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-4
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0575: StorageClass with WaitForFirstConsumer & Expansion #5
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-5` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-5
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-5
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0576: StorageClass with WaitForFirstConsumer & Expansion #6
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-6` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-6
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-6
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0577: StorageClass with WaitForFirstConsumer & Expansion #7
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-7` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-7
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-7
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0578: StorageClass with WaitForFirstConsumer & Expansion #8
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-8` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-8
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-8
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0579: StorageClass with WaitForFirstConsumer & Expansion #9
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-9` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-9
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-9
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0580: StorageClass with WaitForFirstConsumer & Expansion #10
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-10` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-10
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-10
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0581: StorageClass with WaitForFirstConsumer & Expansion #11
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-11` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-11
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-11
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0582: StorageClass with WaitForFirstConsumer & Expansion #12
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-12` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-12
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-12
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0583: StorageClass with WaitForFirstConsumer & Expansion #13
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-13` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-13
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-13
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0584: StorageClass with WaitForFirstConsumer & Expansion #14
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-14` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-14
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-14
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0585: StorageClass with WaitForFirstConsumer & Expansion #15
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-15` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-15
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-15
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0586: StorageClass with WaitForFirstConsumer & Expansion #16
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-16` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-16
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-16
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0587: StorageClass with WaitForFirstConsumer & Expansion #17
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-17` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-17
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-17
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0588: StorageClass with WaitForFirstConsumer & Expansion #18
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-18` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-18
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-18
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0589: StorageClass with WaitForFirstConsumer & Expansion #19
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-19` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-19
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-19
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0590: StorageClass with WaitForFirstConsumer & Expansion #20
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-20` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-20
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-20
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0591: StorageClass with WaitForFirstConsumer & Expansion #21
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-21` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-21
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-21
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0592: StorageClass with WaitForFirstConsumer & Expansion #22
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-22` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-22
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-22
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0593: StorageClass with WaitForFirstConsumer & Expansion #23
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-23` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-23
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-23
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0594: StorageClass with WaitForFirstConsumer & Expansion #24
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-24` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-24
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-24
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0595: StorageClass with WaitForFirstConsumer & Expansion #25
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-25` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-25
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-25
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0596: StorageClass with WaitForFirstConsumer & Expansion #26
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-26` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-26
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-26
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0597: StorageClass with WaitForFirstConsumer & Expansion #27
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-27` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-27
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-27
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0598: StorageClass with WaitForFirstConsumer & Expansion #28
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-28` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-28
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-28
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0599: StorageClass with WaitForFirstConsumer & Expansion #29
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-29` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-29
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-29
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

### Q0600: StorageClass with WaitForFirstConsumer & Expansion #30
**Domain:** Storage | **Topic:** StorageClasses | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a StorageClass named `delayed-storage-30` using provisioner `kubernetes.io/no-provisioner` with `volumeBindingMode: WaitForFirstConsumer` and `allowVolumeExpansion: true`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: delayed-storage-30
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe sc delayed-storage-30
```

#### 🧠 Key Explanation & Exam Pro-Tip
`WaitForFirstConsumer` delays binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created, ensuring correct node topology alignment.

---

