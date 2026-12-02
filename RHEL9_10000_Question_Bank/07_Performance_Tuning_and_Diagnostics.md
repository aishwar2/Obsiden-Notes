---
title: "RHEL 9 Domain 07: Performance Tuning & Diagnostics (#06001 - #07000)"
tags:
  - rhel9
  - performance
  - sysctl
  - tuned
  - diagnostics
  - sre
created: 2026-11-04
updated: 2026-11-04
---

# ⚡ Domain 07: Performance Tuning & Diagnostics (#06001 - #07000)

> 📚 **Part of RHEL 9 10,000 Question Bank** | Master Index: [[00_RHEL9_10000_Master_Study_Map]]  
> **Domain:** Performance Tuning & Diagnostics | **Scenarios:** 1,000 Labs (#06001 – #07000)

---

## 🗺️ Linux Kernel Tuning & Subsystems

```mermaid
flowchart TD
    App["Workloads & User Applications"]
    VFS["VFS & File Descriptors<br>fs.file-max"]
    Memory["Virtual Memory & Page Cache<br>vm.swappiness, vm.dirty_ratio"]
    Net["Network Socket Buffers<br>net.core.somaxconn"]
    Tuned["Tuned Daemon Engine<br>(tuned-adm profile)"]

    App --> VFS
    App --> Memory
    App --> Net
    Tuned -.->|Dynamic Profile Optimization| VFS
    Tuned -.->|Dynamic Profile Optimization| Memory
    Tuned -.->|Dynamic Profile Optimization| Net
```

---

## ⚡ Core CLI Cheat Sheet

| Task | Command | Exam Pro-Tip |
| :--- | :--- | :--- |
| **View Active Tuned Profile** | `tuned-adm active` | Displays currently recommended profile. |
| **Switch Tuned Profile** | `tuned-adm profile throughput-performance` | Applies kernel sysctl and disk scheduler overrides. |
| **Inspect Running sysctl Knob**| `sysctl vm.swappiness` | Reads live kernel value from `/proc/sys/`. |
| **Set Live sysctl Knob** | `sysctl -w vm.swappiness=10` | Only affects running kernel; not persistent! |
| **Persist sysctl Knob** | Write `/etc/sysctl.d/99-custom.conf` | Then execute `sysctl --system` or `sysctl -p /etc/sysctl.d/99-custom.conf`. |
| **Monitor I/O Wait & CPU** | `vmstat 1 5` | Watch `wa` (I/O wait) and `b` (blocked processes). |
| **Disk I/O Diagnostics** | `iostat -xz 1 5` | Watch `%util` and `await` per block device. |
| **Historical Metrics** | `sar -u` (CPU), `sar -r` (RAM) | Read from sysstat daily archives in `/var/log/sa/`. |

---

## 🛠️ Core Incident Patterns & Solutions (Q06001 - Q07000)

### Incident Pattern 1: Persistent Kernel Parameter Tuning via `/etc/sysctl.d/`
**Scenarios:** `#06001`, `#06011`, `#06021`, ...  
**Difficulty:** Junior SysAdmin | **Target Time:** 2 mins

#### 📝 Scenario Description
On a database node experiencing unnecessary swap paging, reduce kernel swappiness to `10` persistently by creating `/etc/sysctl.d/99-swappiness_X.conf` and loading it live without rebooting.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Create persistent sysctl drop-in
echo "vm.swappiness = 10" > /etc/sysctl.d/99-swappiness_X.conf

# 2. Load settings live into running kernel
sysctl -p /etc/sysctl.d/99-swappiness_X.conf
```

#### 🔍 Verification
```bash
sysctl vm.swappiness
# Must return: vm.swappiness = 10
cat /proc/sys/vm/swappiness # Must show 10
```

---

### Incident Pattern 2: Expanding System-Wide Open File Descriptor Limits
**Scenarios:** `#06003`, `#06013`, `#06023`, ...  
**Difficulty:** Production Firefighter | **Target Time:** 2 mins

#### 📝 Scenario Description
Under heavy web concurrency, Nginx and Apache are throwing `Too many open files in system` errors. Expand the maximum global kernel file descriptor limit `fs.file-max` to `2097152` permanently.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Write drop-in file
cat <<'EOF' > /etc/sysctl.d/70-filemax_X.conf
fs.file-max = 2097152
EOF

# 2. Reload sysctl hierarchy
sysctl --system
```

---

## 📋 Domain 07 Mastery Checklist
- [ ] Understand priority of drop-ins in `/etc/sysctl.d/` (lexicographical sorting: `99-` overrides `10-`).
- [ ] Understand tuned profile roles: `throughput-performance` (storage/servers) vs `latency-performance` (trading/low jitter).
- [ ] Know how to check live disk I/O schedulers: `cat /sys/block/sda/queue/scheduler`.
- [ ] Can interpret `vmstat` columns: `r` (runnable), `b` (blocked), `si`/`so` (swap in/out).
