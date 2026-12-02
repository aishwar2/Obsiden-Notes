---
title: "CKA 1000 Hands-On Question Bank: Master Directory"
tags:
  - kubernetes
  - cka
  - question-bank
  - exam-prep
  - index
created: 2026-11-01
updated: 2026-11-01
---

# CKA 1000 Hands-On Question Bank: Master Directory

Welcome to the **1,000 Hands-On CKA Question Bank**, structured specifically for Obsidian. Every single question provides the exact problem statement, terminal commands, production YAML manifests, verification commands, expected outputs, and exam explanations.

---

## 🗺️ Master Domain Map & Module Directory

```mermaid
flowchart TD
    Bank["CKA 1000 Question Repository"]

    Bank --> M1["[[01_Workloads_and_Scheduling_250Q]]<br><b>250 Questions (Q0001 - Q0250)</b>"]
    M1 --> M1_Sub["Pods, Multi-Containers, Sidecars, InitContainers<br>Deployments, RollingUpdates, Rollbacks<br>Jobs, CronJobs, DaemonSets, StatefulSets<br>NodeAffinity, PodAntiAffinity, Taints & Tolerations"]

    Bank --> M2["[[02_Services_and_Networking_200Q]]<br><b>200 Questions (Q0251 - Q0450)</b>"]
    M2 --> M2_Sub["ClusterIP & NodePort Services<br>Headless Services & CoreDNS Resolution<br>Ingress Controllers, Paths & Rewrites<br>NetworkPolicies (Ingress / Egress Whitelists)"]

    Bank --> M3["[[03_Storage_and_SecurityContext_150Q]]<br><b>150 Questions (Q0451 - Q0600)</b>"]
    M3 --> M3_Sub["emptyDir, hostPath & projected volumes<br>ConfigMaps & Secrets (Env & Volume Mounts)<br>PV & PVC Lifecycle (RWO, Retain, Binding)<br>StorageClasses & Dynamic Volume Expansion"]

    Bank --> M4["[[04_Cluster_Architecture_and_RBAC_200Q]]<br><b>200 Questions (Q0601 - Q0800)</b>"]
    M4 --> M4_Sub["Kubeadm Init, Join & Static Pods<br>Control Plane & Worker Node Upgrades<br>etcdctl Snapshot Backup & Disaster Restore<br>RBAC ServiceAccounts, Roles & ClusterRoles"]

    Bank --> M5["[[05_Troubleshooting_and_Exam_Simulations_200Q]]<br><b>200 Questions (Q0801 - Q1000)</b>"]
    M5 --> M5_Sub["CrashLoopBackOff & Container Exit Codes<br>Pending Pods, Memory Pressure & OOMKilled<br>Service Endpoints Mismatch & CNI Debugging<br>JSONPath Extraction & Full End-to-End Exams"]

    classDef main fill:#1565c0,stroke:#0d47a1,stroke-width:2px,color:#fff;
    classDef mod fill:#f3f4f6,stroke:#374151,stroke-width:2px;
    class Bank main;
    class M1,M2,M3,M4,M5 mod;
```

---

## 📚 Direct Module Links

| Module | Exam Domain | Range | Total Labs | Link |
| :--- | :--- | :--- | :--- | :--- |
| **Module 1** | Workloads & Scheduling | Q0001 – Q0250 | **250 Labs** | [[01_Workloads_and_Scheduling_250Q]] |
| **Module 2** | Services & Networking | Q0251 – Q0450 | **200 Labs** | [[02_Services_and_Networking_200Q]] |
| **Module 3** | Storage & SecurityContext | Q0451 – Q0600 | **150 Labs** | [[03_Storage_and_SecurityContext_150Q]] |
| **Module 4** | Cluster Architecture & RBAC | Q0601 – Q0800 | **200 Labs** | [[04_Cluster_Architecture_and_RBAC_200Q]] |
| **Module 5** | Troubleshooting & Simulations | Q0801 – Q1000 | **200 Labs** | [[05_Troubleshooting_and_Exam_Simulations_200Q]] |
| **Total** | **All 5 CKA Domains** | **Q0001 – Q1000** | **1,000 Labs** | *(Complete)* |

---

## ⚡ Recommended 30-Day Question Cadence

To finish all 1,000 hands-on questions in 30 days:
- **Days 1–8**: Complete **Module 1** (approx. 30 questions/day).
- **Days 9–15**: Complete **Module 2** (approx. 30 questions/day).
- **Days 16–20**: Complete **Module 3** (approx. 30 questions/day).
- **Days 21–25**: Complete **Module 4** (approx. 40 questions/day).
- **Days 26–30**: Complete **Module 5** (approx. 40 questions/day).

---

## 🔗 Related Notes in Your Obsidian Vault
- [[CKA]]: Master 30-Day Curriculum, Architecture Maps & Speed Drills
- [[CKA_HandsOn_Exam_QnA]]: Top 40 Real Exam Scenario Walkthroughs
