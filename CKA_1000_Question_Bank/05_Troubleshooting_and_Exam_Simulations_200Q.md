---
title: "CKA Module 5: Troubleshooting & Exam Simulations (200 Questions)"
tags:
  - kubernetes
  - cka
  - question-bank
  - devops
  - hands-on
created: 2026-11-01
updated: 2026-11-01
---

# CKA Module 5: Troubleshooting & Exam Simulations (200 Questions)

> 📚 **Part of CKA 1000 Question Bank** | Master Index: [[00_CKA_1000_Master_Index]]  
> **Domain:** Troubleshooting | **Total Labs in this Module:** 200

---

### Q0801: Troubleshooting CrashLoopBackOff: Missing Command Dependency #1
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-1` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-1 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-1 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-1 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-1
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0802: Troubleshooting CrashLoopBackOff: Missing Command Dependency #2
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-2` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-2 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-2 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-2 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-2
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0803: Troubleshooting CrashLoopBackOff: Missing Command Dependency #3
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-3` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-3 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-3 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-3 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-3
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0804: Troubleshooting CrashLoopBackOff: Missing Command Dependency #4
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-4` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-4 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-4 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-4 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-4
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0805: Troubleshooting CrashLoopBackOff: Missing Command Dependency #5
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-5` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-5 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-5 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-5 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-5
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0806: Troubleshooting CrashLoopBackOff: Missing Command Dependency #6
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-6` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-6 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-6 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-6 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-6
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0807: Troubleshooting CrashLoopBackOff: Missing Command Dependency #7
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-7` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-7 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-7 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-7 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-7
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0808: Troubleshooting CrashLoopBackOff: Missing Command Dependency #8
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-8` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-8 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-8 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-8 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-8
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0809: Troubleshooting CrashLoopBackOff: Missing Command Dependency #9
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-9` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-9 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-9 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-9 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-9
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0810: Troubleshooting CrashLoopBackOff: Missing Command Dependency #10
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-10` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-10 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-10 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-10 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-10
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0811: Troubleshooting CrashLoopBackOff: Missing Command Dependency #11
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-11` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-11 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-11 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-11 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-11
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0812: Troubleshooting CrashLoopBackOff: Missing Command Dependency #12
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-12` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-12 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-12 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-12 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-12
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0813: Troubleshooting CrashLoopBackOff: Missing Command Dependency #13
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-13` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-13 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-13 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-13 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-13
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0814: Troubleshooting CrashLoopBackOff: Missing Command Dependency #14
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-14` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-14 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-14 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-14 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-14
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0815: Troubleshooting CrashLoopBackOff: Missing Command Dependency #15
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-15` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-15 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-15 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-15 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-15
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0816: Troubleshooting CrashLoopBackOff: Missing Command Dependency #16
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-16` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-16 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-16 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-16 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-16
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0817: Troubleshooting CrashLoopBackOff: Missing Command Dependency #17
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-17` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-17 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-17 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-17 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-17
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0818: Troubleshooting CrashLoopBackOff: Missing Command Dependency #18
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-18` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-18 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-18 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-18 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-18
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0819: Troubleshooting CrashLoopBackOff: Missing Command Dependency #19
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-19` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-19 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-19 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-19 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-19
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0820: Troubleshooting CrashLoopBackOff: Missing Command Dependency #20
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-20` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-20 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-20 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-20 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-20
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0821: Troubleshooting CrashLoopBackOff: Missing Command Dependency #21
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-21` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-21 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-21 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-21 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-21
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0822: Troubleshooting CrashLoopBackOff: Missing Command Dependency #22
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-22` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-22 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-22 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-22 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-22
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0823: Troubleshooting CrashLoopBackOff: Missing Command Dependency #23
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-23` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-23 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-23 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-23 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-23
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0824: Troubleshooting CrashLoopBackOff: Missing Command Dependency #24
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-24` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-24 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-24 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-24 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-24
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0825: Troubleshooting CrashLoopBackOff: Missing Command Dependency #25
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-25` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-25 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-25 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-25 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-25
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0826: Troubleshooting CrashLoopBackOff: Missing Command Dependency #26
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-26` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-26 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-26 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-26 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-26
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0827: Troubleshooting CrashLoopBackOff: Missing Command Dependency #27
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-27` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-27 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-27 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-27 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-27
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0828: Troubleshooting CrashLoopBackOff: Missing Command Dependency #28
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-28` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-28 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-28 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-28 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-28
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0829: Troubleshooting CrashLoopBackOff: Missing Command Dependency #29
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-29` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-29 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-29 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-29 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-29
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0830: Troubleshooting CrashLoopBackOff: Missing Command Dependency #30
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-30` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-30 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-30 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-30 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-30
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0831: Troubleshooting CrashLoopBackOff: Missing Command Dependency #31
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-31` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-31 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-31 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-31 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-31
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0832: Troubleshooting CrashLoopBackOff: Missing Command Dependency #32
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-32` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-32 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-32 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-32 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-32
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0833: Troubleshooting CrashLoopBackOff: Missing Command Dependency #33
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-33` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-33 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-33 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-33 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-33
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0834: Troubleshooting CrashLoopBackOff: Missing Command Dependency #34
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-34` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-34 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-34 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-34 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-34
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0835: Troubleshooting CrashLoopBackOff: Missing Command Dependency #35
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-35` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-35 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-35 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-35 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-35
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0836: Troubleshooting CrashLoopBackOff: Missing Command Dependency #36
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-36` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-36 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-36 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-36 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-36
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0837: Troubleshooting CrashLoopBackOff: Missing Command Dependency #37
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-37` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-37 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-37 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-37 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-37
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0838: Troubleshooting CrashLoopBackOff: Missing Command Dependency #38
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-38` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-38 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-38 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-38 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-38
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0839: Troubleshooting CrashLoopBackOff: Missing Command Dependency #39
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-39` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-39 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-39 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-39 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-39
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0840: Troubleshooting CrashLoopBackOff: Missing Command Dependency #40
**Domain:** Troubleshooting | **Topic:** Pod Diagnostics | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Pod `crashed-worker-40` is stuck in `CrashLoopBackOff`. Identify the failure reason using `kubectl logs --previous` and correct the command in the pod definition.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Inspect previous crash logs
kubectl logs crashed-worker-40 --previous
# 2. Check exit code
kubectl describe pod crashed-worker-40 | grep -i "Exit Code"

# 3. If command failed (e.g., trying to run /nonexistent/script.sh), edit deployment or replace pod:
kubectl get pod crashed-worker-40 -o yaml > fix.yaml
# Edit fix.yaml with valid entrypoint (e.g., ['sleep', '3600'])
kubectl replace --force -f fix.yaml
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod crashed-worker-40
# STATUS must be Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Exit code 1 indicates general application failure; Exit code 127 indicates command/binary not found; Exit code 137 indicates container killed by OOM or SIGKILL.

---

### Q0841: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #1
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-1` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-1 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-1 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-1
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0842: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #2
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-2` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-2 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-2 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-2
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0843: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #3
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-3` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-3 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-3 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-3
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0844: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #4
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-4` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-4 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-4 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-4
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0845: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #5
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-5` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-5 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-5 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-5
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0846: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #6
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-6` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-6 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-6 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-6
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0847: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #7
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-7` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-7 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-7 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-7
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0848: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #8
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-8` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-8 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-8 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-8
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0849: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #9
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-9` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-9 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-9 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-9
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0850: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #10
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-10` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-10 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-10 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-10
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0851: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #11
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-11` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-11 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-11 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-11
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0852: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #12
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-12` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-12 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-12 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-12
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0853: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #13
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-13` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-13 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-13 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-13
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0854: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #14
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-14` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-14 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-14 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-14
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0855: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #15
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-15` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-15 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-15 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-15
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0856: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #16
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-16` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-16 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-16 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-16
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0857: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #17
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-17` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-17 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-17 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-17
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0858: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #18
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-18` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-18 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-18 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-18
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0859: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #19
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-19` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-19 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-19 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-19
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0860: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #20
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-20` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-20 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-20 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-20
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0861: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #21
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-21` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-21 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-21 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-21
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0862: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #22
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-22` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-22 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-22 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-22
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0863: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #23
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-23` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-23 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-23 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-23
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0864: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #24
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-24` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-24 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-24 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-24
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0865: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #25
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-25` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-25 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-25 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-25
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0866: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #26
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-26` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-26 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-26 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-26
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0867: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #27
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-27` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-27 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-27 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-27
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0868: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #28
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-28` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-28 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-28 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-28
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0869: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #29
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-29` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-29 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-29 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-29
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0870: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #30
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-30` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-30 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-30 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-30
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0871: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #31
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-31` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-31 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-31 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-31
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0872: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #32
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-32` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-32 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-32 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-32
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0873: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #33
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-33` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-33 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-33 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-33
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0874: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #34
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-34` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-34 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-34 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-34
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0875: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #35
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-35` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-35 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-35 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-35
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0876: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #36
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-36` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-36 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-36 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-36
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0877: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #37
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-37` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-37 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-37 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-37
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0878: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #38
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-38` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-38 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-38 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-38
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0879: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #39
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-39` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-39 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-39 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-39
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0880: Troubleshooting Pending Pods: Insufficient CPU / Node Taint #40
**Domain:** Troubleshooting | **Topic:** Scheduling Failures | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Pod `stuck-pod-40` remains in `Pending` status. Inspect the Pod events to determine whether failure is due to resource requests or node taints, and resolve it.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check Events
kubectl describe pod stuck-pod-40 | tail -n 15

# If Insufficient cpu:
# Reduce cpu request in manifest (e.g., from 4000m to 100m)
kubectl patch pod stuck-pod-40 --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/resources/requests/cpu", "value": "100m"}]'

# If untolerated taint:
# Add matching toleration or remove taint from node:
kubectl taint nodes --all node-role.kubernetes.io/control-plane:NoSchedule-
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod stuck-pod-40
# Status transitions to Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
The `describe pod` Events section is the fastest place to diagnose why a Pod cannot be scheduled.

---

### Q0881: Troubleshooting Service Endpoint Mismatch #1
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-1` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-1`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-1

# 2. Inspect service selector
kubectl get svc svc-broken-1 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-1 -p '{"spec":{"selector":{"app":"live-1"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-1
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0882: Troubleshooting Service Endpoint Mismatch #2
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-2` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-2`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-2

# 2. Inspect service selector
kubectl get svc svc-broken-2 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-2 -p '{"spec":{"selector":{"app":"live-2"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-2
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0883: Troubleshooting Service Endpoint Mismatch #3
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-3` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-3`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-3

# 2. Inspect service selector
kubectl get svc svc-broken-3 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-3 -p '{"spec":{"selector":{"app":"live-3"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-3
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0884: Troubleshooting Service Endpoint Mismatch #4
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-4` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-4`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-4

# 2. Inspect service selector
kubectl get svc svc-broken-4 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-4 -p '{"spec":{"selector":{"app":"live-4"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-4
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0885: Troubleshooting Service Endpoint Mismatch #5
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-5` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-5`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-5

# 2. Inspect service selector
kubectl get svc svc-broken-5 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-5 -p '{"spec":{"selector":{"app":"live-5"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-5
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0886: Troubleshooting Service Endpoint Mismatch #6
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-6` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-6`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-6

# 2. Inspect service selector
kubectl get svc svc-broken-6 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-6 -p '{"spec":{"selector":{"app":"live-6"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-6
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0887: Troubleshooting Service Endpoint Mismatch #7
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-7` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-7`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-7

# 2. Inspect service selector
kubectl get svc svc-broken-7 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-7 -p '{"spec":{"selector":{"app":"live-7"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-7
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0888: Troubleshooting Service Endpoint Mismatch #8
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-8` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-8`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-8

# 2. Inspect service selector
kubectl get svc svc-broken-8 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-8 -p '{"spec":{"selector":{"app":"live-8"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-8
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0889: Troubleshooting Service Endpoint Mismatch #9
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-9` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-9`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-9

# 2. Inspect service selector
kubectl get svc svc-broken-9 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-9 -p '{"spec":{"selector":{"app":"live-9"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-9
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0890: Troubleshooting Service Endpoint Mismatch #10
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-10` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-10`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-10

# 2. Inspect service selector
kubectl get svc svc-broken-10 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-10 -p '{"spec":{"selector":{"app":"live-10"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-10
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0891: Troubleshooting Service Endpoint Mismatch #11
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-11` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-11`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-11

# 2. Inspect service selector
kubectl get svc svc-broken-11 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-11 -p '{"spec":{"selector":{"app":"live-11"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-11
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0892: Troubleshooting Service Endpoint Mismatch #12
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-12` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-12`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-12

# 2. Inspect service selector
kubectl get svc svc-broken-12 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-12 -p '{"spec":{"selector":{"app":"live-12"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-12
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0893: Troubleshooting Service Endpoint Mismatch #13
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-13` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-13`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-13

# 2. Inspect service selector
kubectl get svc svc-broken-13 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-13 -p '{"spec":{"selector":{"app":"live-13"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-13
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0894: Troubleshooting Service Endpoint Mismatch #14
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-14` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-14`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-14

# 2. Inspect service selector
kubectl get svc svc-broken-14 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-14 -p '{"spec":{"selector":{"app":"live-14"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-14
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0895: Troubleshooting Service Endpoint Mismatch #15
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-15` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-15`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-15

# 2. Inspect service selector
kubectl get svc svc-broken-15 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-15 -p '{"spec":{"selector":{"app":"live-15"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-15
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0896: Troubleshooting Service Endpoint Mismatch #16
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-16` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-16`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-16

# 2. Inspect service selector
kubectl get svc svc-broken-16 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-16 -p '{"spec":{"selector":{"app":"live-16"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-16
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0897: Troubleshooting Service Endpoint Mismatch #17
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-17` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-17`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-17

# 2. Inspect service selector
kubectl get svc svc-broken-17 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-17 -p '{"spec":{"selector":{"app":"live-17"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-17
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0898: Troubleshooting Service Endpoint Mismatch #18
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-18` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-18`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-18

# 2. Inspect service selector
kubectl get svc svc-broken-18 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-18 -p '{"spec":{"selector":{"app":"live-18"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-18
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0899: Troubleshooting Service Endpoint Mismatch #19
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-19` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-19`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-19

# 2. Inspect service selector
kubectl get svc svc-broken-19 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-19 -p '{"spec":{"selector":{"app":"live-19"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-19
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0900: Troubleshooting Service Endpoint Mismatch #20
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-20` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-20`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-20

# 2. Inspect service selector
kubectl get svc svc-broken-20 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-20 -p '{"spec":{"selector":{"app":"live-20"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-20
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0901: Troubleshooting Service Endpoint Mismatch #21
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-21` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-21`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-21

# 2. Inspect service selector
kubectl get svc svc-broken-21 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-21 -p '{"spec":{"selector":{"app":"live-21"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-21
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0902: Troubleshooting Service Endpoint Mismatch #22
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-22` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-22`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-22

# 2. Inspect service selector
kubectl get svc svc-broken-22 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-22 -p '{"spec":{"selector":{"app":"live-22"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-22
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0903: Troubleshooting Service Endpoint Mismatch #23
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-23` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-23`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-23

# 2. Inspect service selector
kubectl get svc svc-broken-23 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-23 -p '{"spec":{"selector":{"app":"live-23"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-23
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0904: Troubleshooting Service Endpoint Mismatch #24
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-24` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-24`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-24

# 2. Inspect service selector
kubectl get svc svc-broken-24 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-24 -p '{"spec":{"selector":{"app":"live-24"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-24
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0905: Troubleshooting Service Endpoint Mismatch #25
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-25` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-25`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-25

# 2. Inspect service selector
kubectl get svc svc-broken-25 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-25 -p '{"spec":{"selector":{"app":"live-25"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-25
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0906: Troubleshooting Service Endpoint Mismatch #26
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-26` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-26`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-26

# 2. Inspect service selector
kubectl get svc svc-broken-26 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-26 -p '{"spec":{"selector":{"app":"live-26"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-26
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0907: Troubleshooting Service Endpoint Mismatch #27
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-27` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-27`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-27

# 2. Inspect service selector
kubectl get svc svc-broken-27 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-27 -p '{"spec":{"selector":{"app":"live-27"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-27
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0908: Troubleshooting Service Endpoint Mismatch #28
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-28` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-28`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-28

# 2. Inspect service selector
kubectl get svc svc-broken-28 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-28 -p '{"spec":{"selector":{"app":"live-28"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-28
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0909: Troubleshooting Service Endpoint Mismatch #29
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-29` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-29`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-29

# 2. Inspect service selector
kubectl get svc svc-broken-29 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-29 -p '{"spec":{"selector":{"app":"live-29"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-29
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0910: Troubleshooting Service Endpoint Mismatch #30
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-30` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-30`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-30

# 2. Inspect service selector
kubectl get svc svc-broken-30 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-30 -p '{"spec":{"selector":{"app":"live-30"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-30
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0911: Troubleshooting Service Endpoint Mismatch #31
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-31` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-31`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-31

# 2. Inspect service selector
kubectl get svc svc-broken-31 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-31 -p '{"spec":{"selector":{"app":"live-31"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-31
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0912: Troubleshooting Service Endpoint Mismatch #32
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-32` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-32`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-32

# 2. Inspect service selector
kubectl get svc svc-broken-32 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-32 -p '{"spec":{"selector":{"app":"live-32"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-32
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0913: Troubleshooting Service Endpoint Mismatch #33
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-33` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-33`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-33

# 2. Inspect service selector
kubectl get svc svc-broken-33 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-33 -p '{"spec":{"selector":{"app":"live-33"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-33
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0914: Troubleshooting Service Endpoint Mismatch #34
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-34` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-34`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-34

# 2. Inspect service selector
kubectl get svc svc-broken-34 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-34 -p '{"spec":{"selector":{"app":"live-34"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-34
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0915: Troubleshooting Service Endpoint Mismatch #35
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-35` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-35`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-35

# 2. Inspect service selector
kubectl get svc svc-broken-35 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-35 -p '{"spec":{"selector":{"app":"live-35"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-35
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0916: Troubleshooting Service Endpoint Mismatch #36
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-36` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-36`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-36

# 2. Inspect service selector
kubectl get svc svc-broken-36 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-36 -p '{"spec":{"selector":{"app":"live-36"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-36
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0917: Troubleshooting Service Endpoint Mismatch #37
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-37` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-37`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-37

# 2. Inspect service selector
kubectl get svc svc-broken-37 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-37 -p '{"spec":{"selector":{"app":"live-37"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-37
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0918: Troubleshooting Service Endpoint Mismatch #38
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-38` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-38`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-38

# 2. Inspect service selector
kubectl get svc svc-broken-38 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-38 -p '{"spec":{"selector":{"app":"live-38"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-38
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0919: Troubleshooting Service Endpoint Mismatch #39
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-39` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-39`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-39

# 2. Inspect service selector
kubectl get svc svc-broken-39 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-39 -p '{"spec":{"selector":{"app":"live-39"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-39
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0920: Troubleshooting Service Endpoint Mismatch #40
**Domain:** Troubleshooting | **Topic:** Service Reachability | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Service `svc-broken-40` has no endpoints (`<none>`) despite pods being running. Diagnose the selector mismatch and align the service with target pods labeled `app=live-40`.

#### 💡 Solution (Command / Manifest)
```bash
# 1. Check endpoints
kubectl get endpoints svc-broken-40

# 2. Inspect service selector
kubectl get svc svc-broken-40 -o jsonpath='{.spec.selector}'

# 3. Patch service to match pod label
kubectl patch svc svc-broken-40 -p '{"spec":{"selector":{"app":"live-40"}}}'
```

#### 🔍 Verification & Expected Output
```bash
kubectl get endpoints svc-broken-40
# Endpoints column must now show Pod IP addresses
```

#### 🧠 Key Explanation & Exam Pro-Tip
A Kubernetes Service finds its backend Pods through label matching. If the selector has even a single character typo or missing label, no endpoints will be attached.

---

### Q0921: JSONPath Extraction: Node Internal IPs & Pod Images #1
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-1.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-1.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-1.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0922: JSONPath Extraction: Node Internal IPs & Pod Images #2
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-2.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-2.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-2.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0923: JSONPath Extraction: Node Internal IPs & Pod Images #3
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-3.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-3.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-3.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0924: JSONPath Extraction: Node Internal IPs & Pod Images #4
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-4.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-4.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-4.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0925: JSONPath Extraction: Node Internal IPs & Pod Images #5
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-5.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-5.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-5.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0926: JSONPath Extraction: Node Internal IPs & Pod Images #6
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-6.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-6.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-6.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0927: JSONPath Extraction: Node Internal IPs & Pod Images #7
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-7.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-7.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-7.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0928: JSONPath Extraction: Node Internal IPs & Pod Images #8
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-8.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-8.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-8.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0929: JSONPath Extraction: Node Internal IPs & Pod Images #9
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-9.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-9.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-9.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0930: JSONPath Extraction: Node Internal IPs & Pod Images #10
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-10.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-10.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-10.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0931: JSONPath Extraction: Node Internal IPs & Pod Images #11
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-11.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-11.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-11.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0932: JSONPath Extraction: Node Internal IPs & Pod Images #12
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-12.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-12.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-12.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0933: JSONPath Extraction: Node Internal IPs & Pod Images #13
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-13.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-13.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-13.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0934: JSONPath Extraction: Node Internal IPs & Pod Images #14
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-14.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-14.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-14.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0935: JSONPath Extraction: Node Internal IPs & Pod Images #15
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-15.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-15.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-15.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0936: JSONPath Extraction: Node Internal IPs & Pod Images #16
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-16.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-16.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-16.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0937: JSONPath Extraction: Node Internal IPs & Pod Images #17
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-17.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-17.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-17.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0938: JSONPath Extraction: Node Internal IPs & Pod Images #18
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-18.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-18.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-18.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0939: JSONPath Extraction: Node Internal IPs & Pod Images #19
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-19.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-19.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-19.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0940: JSONPath Extraction: Node Internal IPs & Pod Images #20
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-20.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-20.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-20.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0941: JSONPath Extraction: Node Internal IPs & Pod Images #21
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-21.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-21.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-21.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0942: JSONPath Extraction: Node Internal IPs & Pod Images #22
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-22.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-22.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-22.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0943: JSONPath Extraction: Node Internal IPs & Pod Images #23
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-23.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-23.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-23.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0944: JSONPath Extraction: Node Internal IPs & Pod Images #24
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-24.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-24.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-24.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0945: JSONPath Extraction: Node Internal IPs & Pod Images #25
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-25.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-25.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-25.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0946: JSONPath Extraction: Node Internal IPs & Pod Images #26
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-26.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-26.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-26.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0947: JSONPath Extraction: Node Internal IPs & Pod Images #27
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-27.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-27.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-27.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0948: JSONPath Extraction: Node Internal IPs & Pod Images #28
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-28.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-28.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-28.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0949: JSONPath Extraction: Node Internal IPs & Pod Images #29
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-29.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-29.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-29.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0950: JSONPath Extraction: Node Internal IPs & Pod Images #30
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-30.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-30.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-30.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0951: JSONPath Extraction: Node Internal IPs & Pod Images #31
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-31.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-31.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-31.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0952: JSONPath Extraction: Node Internal IPs & Pod Images #32
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-32.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-32.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-32.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0953: JSONPath Extraction: Node Internal IPs & Pod Images #33
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-33.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-33.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-33.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0954: JSONPath Extraction: Node Internal IPs & Pod Images #34
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-34.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-34.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-34.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0955: JSONPath Extraction: Node Internal IPs & Pod Images #35
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-35.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-35.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-35.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0956: JSONPath Extraction: Node Internal IPs & Pod Images #36
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-36.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-36.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-36.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0957: JSONPath Extraction: Node Internal IPs & Pod Images #37
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-37.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-37.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-37.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0958: JSONPath Extraction: Node Internal IPs & Pod Images #38
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-38.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-38.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-38.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0959: JSONPath Extraction: Node Internal IPs & Pod Images #39
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-39.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-39.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-39.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0960: JSONPath Extraction: Node Internal IPs & Pod Images #40
**Domain:** Troubleshooting | **Topic:** JSONPath & Custom Columns | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Using `kubectl` with `-o jsonpath`, extract the internal IP addresses of all cluster nodes and save them to `/opt/output-40.txt` separated by spaces or newlines.

#### 💡 Solution (Command / Manifest)
```bash
kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}' > /opt/output-40.txt
```

#### 🔍 Verification & Expected Output
```bash
cat /opt/output-40.txt
```

#### 🧠 Key Explanation & Exam Pro-Tip
JSONPath filtering with `[?(@.type=="InternalIP")]` is heavily tested on the CKA exam for extracting node IPs, images, and pod statuses.

---

### Q0961: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #1
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-1`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-1
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-1
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-1
  template:
    metadata:
      labels:
        app: api-1
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-1
spec:
  selector:
    app: api-1
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-1
spec:
  podSelector:
    matchLabels:
      app: api-1
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-1
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-1 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0962: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #2
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-2`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-2
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-2
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-2
  template:
    metadata:
      labels:
        app: api-2
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-2
spec:
  selector:
    app: api-2
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-2
spec:
  podSelector:
    matchLabels:
      app: api-2
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-2
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-2 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0963: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #3
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-3`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-3
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-3
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-3
  template:
    metadata:
      labels:
        app: api-3
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-3
spec:
  selector:
    app: api-3
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-3
spec:
  podSelector:
    matchLabels:
      app: api-3
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-3
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-3 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0964: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #4
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-4`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-4
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-4
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-4
  template:
    metadata:
      labels:
        app: api-4
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-4
spec:
  selector:
    app: api-4
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-4
spec:
  podSelector:
    matchLabels:
      app: api-4
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-4
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-4 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0965: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #5
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-5`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-5
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-5
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-5
  template:
    metadata:
      labels:
        app: api-5
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-5
spec:
  selector:
    app: api-5
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-5
spec:
  podSelector:
    matchLabels:
      app: api-5
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-5
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-5 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0966: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #6
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-6`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-6
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-6
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-6
  template:
    metadata:
      labels:
        app: api-6
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-6
spec:
  selector:
    app: api-6
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-6
spec:
  podSelector:
    matchLabels:
      app: api-6
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-6
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-6 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0967: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #7
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-7`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-7
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-7
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-7
  template:
    metadata:
      labels:
        app: api-7
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-7
spec:
  selector:
    app: api-7
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-7
spec:
  podSelector:
    matchLabels:
      app: api-7
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-7
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-7 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0968: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #8
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-8`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-8
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-8
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-8
  template:
    metadata:
      labels:
        app: api-8
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-8
spec:
  selector:
    app: api-8
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-8
spec:
  podSelector:
    matchLabels:
      app: api-8
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-8
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-8 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0969: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #9
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-9`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-9
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-9
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-9
  template:
    metadata:
      labels:
        app: api-9
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-9
spec:
  selector:
    app: api-9
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-9
spec:
  podSelector:
    matchLabels:
      app: api-9
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-9
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-9 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0970: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #10
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-10`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-10
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-10
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-10
  template:
    metadata:
      labels:
        app: api-10
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-10
spec:
  selector:
    app: api-10
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-10
spec:
  podSelector:
    matchLabels:
      app: api-10
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-10
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-10 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0971: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #11
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-11`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-11
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-11
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-11
  template:
    metadata:
      labels:
        app: api-11
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-11
spec:
  selector:
    app: api-11
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-11
spec:
  podSelector:
    matchLabels:
      app: api-11
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-11
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-11 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0972: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #12
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-12`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-12
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-12
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-12
  template:
    metadata:
      labels:
        app: api-12
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-12
spec:
  selector:
    app: api-12
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-12
spec:
  podSelector:
    matchLabels:
      app: api-12
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-12
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-12 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0973: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #13
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-13`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-13
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-13
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-13
  template:
    metadata:
      labels:
        app: api-13
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-13
spec:
  selector:
    app: api-13
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-13
spec:
  podSelector:
    matchLabels:
      app: api-13
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-13
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-13 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0974: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #14
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-14`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-14
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-14
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-14
  template:
    metadata:
      labels:
        app: api-14
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-14
spec:
  selector:
    app: api-14
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-14
spec:
  podSelector:
    matchLabels:
      app: api-14
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-14
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-14 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0975: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #15
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-15`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-15
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-15
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-15
  template:
    metadata:
      labels:
        app: api-15
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-15
spec:
  selector:
    app: api-15
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-15
spec:
  podSelector:
    matchLabels:
      app: api-15
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-15
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-15 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0976: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #16
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-16`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-16
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-16
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-16
  template:
    metadata:
      labels:
        app: api-16
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-16
spec:
  selector:
    app: api-16
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-16
spec:
  podSelector:
    matchLabels:
      app: api-16
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-16
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-16 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0977: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #17
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-17`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-17
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-17
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-17
  template:
    metadata:
      labels:
        app: api-17
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-17
spec:
  selector:
    app: api-17
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-17
spec:
  podSelector:
    matchLabels:
      app: api-17
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-17
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-17 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0978: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #18
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-18`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-18
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-18
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-18
  template:
    metadata:
      labels:
        app: api-18
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-18
spec:
  selector:
    app: api-18
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-18
spec:
  podSelector:
    matchLabels:
      app: api-18
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-18
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-18 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0979: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #19
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-19`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-19
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-19
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-19
  template:
    metadata:
      labels:
        app: api-19
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-19
spec:
  selector:
    app: api-19
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-19
spec:
  podSelector:
    matchLabels:
      app: api-19
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-19
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-19 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0980: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #20
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-20`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-20
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-20
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-20
  template:
    metadata:
      labels:
        app: api-20
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-20
spec:
  selector:
    app: api-20
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-20
spec:
  podSelector:
    matchLabels:
      app: api-20
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-20
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-20 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0981: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #21
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-21`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-21
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-21
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-21
  template:
    metadata:
      labels:
        app: api-21
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-21
spec:
  selector:
    app: api-21
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-21
spec:
  podSelector:
    matchLabels:
      app: api-21
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-21
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-21 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0982: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #22
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-22`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-22
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-22
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-22
  template:
    metadata:
      labels:
        app: api-22
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-22
spec:
  selector:
    app: api-22
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-22
spec:
  podSelector:
    matchLabels:
      app: api-22
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-22
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-22 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0983: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #23
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-23`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-23
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-23
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-23
  template:
    metadata:
      labels:
        app: api-23
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-23
spec:
  selector:
    app: api-23
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-23
spec:
  podSelector:
    matchLabels:
      app: api-23
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-23
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-23 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0984: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #24
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-24`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-24
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-24
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-24
  template:
    metadata:
      labels:
        app: api-24
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-24
spec:
  selector:
    app: api-24
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-24
spec:
  podSelector:
    matchLabels:
      app: api-24
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-24
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-24 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0985: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #25
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-25`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-25
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-25
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-25
  template:
    metadata:
      labels:
        app: api-25
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-25
spec:
  selector:
    app: api-25
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-25
spec:
  podSelector:
    matchLabels:
      app: api-25
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-25
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-25 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0986: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #26
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-26`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-26
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-26
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-26
  template:
    metadata:
      labels:
        app: api-26
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-26
spec:
  selector:
    app: api-26
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-26
spec:
  podSelector:
    matchLabels:
      app: api-26
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-26
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-26 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0987: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #27
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-27`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-27
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-27
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-27
  template:
    metadata:
      labels:
        app: api-27
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-27
spec:
  selector:
    app: api-27
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-27
spec:
  podSelector:
    matchLabels:
      app: api-27
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-27
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-27 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0988: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #28
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-28`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-28
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-28
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-28
  template:
    metadata:
      labels:
        app: api-28
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-28
spec:
  selector:
    app: api-28
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-28
spec:
  podSelector:
    matchLabels:
      app: api-28
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-28
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-28 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0989: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #29
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-29`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-29
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-29
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-29
  template:
    metadata:
      labels:
        app: api-29
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-29
spec:
  selector:
    app: api-29
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-29
spec:
  podSelector:
    matchLabels:
      app: api-29
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-29
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-29 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0990: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #30
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-30`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-30
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-30
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-30
  template:
    metadata:
      labels:
        app: api-30
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-30
spec:
  selector:
    app: api-30
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-30
spec:
  podSelector:
    matchLabels:
      app: api-30
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-30
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-30 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0991: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #31
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-31`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-31
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-31
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-31
  template:
    metadata:
      labels:
        app: api-31
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-31
spec:
  selector:
    app: api-31
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-31
spec:
  podSelector:
    matchLabels:
      app: api-31
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-31
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-31 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0992: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #32
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-32`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-32
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-32
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-32
  template:
    metadata:
      labels:
        app: api-32
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-32
spec:
  selector:
    app: api-32
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-32
spec:
  podSelector:
    matchLabels:
      app: api-32
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-32
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-32 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0993: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #33
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-33`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-33
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-33
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-33
  template:
    metadata:
      labels:
        app: api-33
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-33
spec:
  selector:
    app: api-33
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-33
spec:
  podSelector:
    matchLabels:
      app: api-33
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-33
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-33 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0994: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #34
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-34`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-34
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-34
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-34
  template:
    metadata:
      labels:
        app: api-34
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-34
spec:
  selector:
    app: api-34
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-34
spec:
  podSelector:
    matchLabels:
      app: api-34
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-34
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-34 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0995: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #35
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-35`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-35
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-35
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-35
  template:
    metadata:
      labels:
        app: api-35
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-35
spec:
  selector:
    app: api-35
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-35
spec:
  podSelector:
    matchLabels:
      app: api-35
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-35
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-35 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0996: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #36
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-36`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-36
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-36
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-36
  template:
    metadata:
      labels:
        app: api-36
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-36
spec:
  selector:
    app: api-36
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-36
spec:
  podSelector:
    matchLabels:
      app: api-36
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-36
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-36 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0997: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #37
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-37`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-37
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-37
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-37
  template:
    metadata:
      labels:
        app: api-37
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-37
spec:
  selector:
    app: api-37
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-37
spec:
  podSelector:
    matchLabels:
      app: api-37
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-37
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-37 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0998: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #38
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-38`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-38
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-38
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-38
  template:
    metadata:
      labels:
        app: api-38
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-38
spec:
  selector:
    app: api-38
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-38
spec:
  podSelector:
    matchLabels:
      app: api-38
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-38
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-38 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q0999: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #39
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-39`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-39
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-39
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-39
  template:
    metadata:
      labels:
        app: api-39
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-39
spec:
  selector:
    app: api-39
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-39
spec:
  podSelector:
    matchLabels:
      app: api-39
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-39
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-39 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

### Q1000: End-to-End Exam Simulation: Full Multi-Tier Microservice Stack #40
**Domain:** Troubleshooting | **Topic:** Exam Simulations | **Difficulty:** Hard | **Target Time:** 6 mins

#### 📝 Scenario & Task
In namespace `sim-40`:
1. Create a PVC `data-pvc` (1Gi, ReadWriteOnce).
2. Create a Deployment `api-server` (2 replicas, image `nginx:alpine`) mounting `data-pvc` at `/data`.
3. Expose it via ClusterIP `api-svc` on port 80.
4. Apply a NetworkPolicy allowing ingress only from pods labeled `tier=frontend`.
5. Verify reachability using a temporary curl pod.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
  namespace: sim-40
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-server
  namespace: sim-40
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api-40
  template:
    metadata:
      labels:
        app: api-40
    spec:
      volumes:
      - name: storage
        persistentVolumeClaim:
          claimName: data-pvc
      containers:
      - name: web
        image: nginx:alpine
        volumeMounts:
        - name: storage
          mountPath: /data
---
apiVersion: v1
kind: Service
metadata:
  name: api-svc
  namespace: sim-40
spec:
  selector:
    app: api-40
  ports:
  - port: 80
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: api-netpol
  namespace: sim-40
spec:
  podSelector:
    matchLabels:
      app: api-40
  policyTypes: [Ingress]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 80
```

#### 🔍 Verification & Expected Output
```bash
kubectl get all,pvc,netpol -n sim-40
# Test connectivity from authorized pod:
kubectl run client --image=busybox -n sim-40 --labels='tier=frontend' --rm -it --restart=Never -- wget -qO- http://api-svc
```

#### 🧠 Key Explanation & Exam Pro-Tip
This multi-tier lab combines Storage (PVC), Workloads (Deployment), Networking (ClusterIP), and Security (NetworkPolicy), accurately simulating multi-point exam problems.

---

