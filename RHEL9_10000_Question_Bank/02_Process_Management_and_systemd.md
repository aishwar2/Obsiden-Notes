---
title: "RHEL 9 Domain 02: Process Management & systemd (#01001 - #02000)"
tags:
  - rhel9
  - systemd
  - processes
  - cgroups
  - rhcsa
  - rhce
created: 2026-11-04
updated: 2026-11-04
---

# ⚙️ Domain 02: Process Management & systemd (#01001 - #02000)

> 📚 **Part of RHEL 9 10,000 Question Bank** | Master Index: [[00_RHEL9_10000_Master_Study_Map]]  
> **Domain:** Process Management & systemd | **Scenarios:** 1,000 Labs (#01001 – #02000)

---

## 🗺️ systemd Hierarchy & Unit Architecture

```mermaid
flowchart TD
    Init["PID 1 (systemd)"]
    Targets["Targets (multi-user.target, graphical.target)"]
    Services["Services (.service)<br>Daemons & background processes"]
    Timers["Timers (.timer)<br>Scheduled jobs replacing crond"]
    Sockets["Sockets (.socket)<br>On-demand socket activation"]
    Dropins["Drop-ins (*.service.d/override.conf)<br>Resource limits (CPUQuota, MemoryMax)"]

    Init --> Targets
    Targets --> Services
    Timers --> Services
    Sockets --> Services
    Services --> Dropins
```

---

## ⚡ Core CLI Cheat Sheet

| Task | Command | Exam Pro-Tip |
| :--- | :--- | :--- |
| **Create Custom Service** | Write `/etc/systemd/system/app.service` | Always run `systemctl daemon-reload` after editing! |
| **Enable & Start Unit** | `systemctl enable --now app.service` | `--now` enables on boot AND starts immediately. |
| **Check Active Status** | `systemctl status app.service` | Look for `Active: active (running)` and PID. |
| **Unmask Masked Unit** | `systemctl unmask app.service` | A masked unit points to `/dev/null` symlink. |
| **Service Drop-in Override** | `systemctl edit app.service` | Writes cleanly to `/etc/systemd/system/app.service.d/override.conf`. |
| **Apply CPU Resource Quota** | Add `CPUQuota=40%` under `[Service]` | Throttles CPU consumption via cgroups v2. |
| **Enforce Memory Limit** | Add `MemoryMax=512M` under `[Service]` | Process is terminated/throttled if it exceeds limit. |
| **View Service Logs** | `journalctl -u app.service -b -e` | `-b` (current boot), `-e` (jump to end). |
| **Kill Process by Name** | `pkill -f app_daemon.bin` | Match against full command-line arguments. |
| **Adjust OOM Score** | Set `OOMScoreAdjust=-1000` in unit | Protects database from kernel Out-Of-Memory killer. |

---

## 🛠️ Core Incident Patterns & Solutions (Q01001 - Q02000)

### Incident Pattern 1: Custom systemd Service Deployment & Lifecycle Management
**Scenarios:** `#01001`, `#01011`, `#01021`, ...  
**Difficulty:** Junior SysAdmin | **Target Time:** 2 mins

#### 📝 Scenario Description
Deploy an API backend daemon located at `/opt/bin/daemon_X.sh` as a managed systemd service `/etc/systemd/system/microservice_X.service`. Configure automatic failure restarts (`Restart=always`), non-root execution (`User=candidate`), and ensure the service is enabled and started.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Create the unit definition file
cat <<'EOF' > /etc/systemd/system/microservice_X.service
[Unit]
Description=Microservice X Production Daemon
After=network.target

[Service]
Type=simple
ExecStart=/opt/bin/daemon_X.sh
Restart=always
RestartSec=5
User=candidate

[Install]
WantedBy=multi-user.target
EOF

# 2. Reload systemd manager configuration
systemctl daemon-reload

# 3. Enable for boot and start immediately
systemctl enable --now microservice_X.service
```

#### 🔍 Verification
```bash
systemctl is-active microservice_X.service # Must return "active"
systemctl is-enabled microservice_X.service # Must return "enabled"
```

---

### Incident Pattern 2: Native systemd Timer Scheduling (Replacing Crontab)
**Scenarios:** `#01002`, `#01012`, `#01022`, ...  
**Difficulty:** Senior SRE | **Target Time:** 3 mins

#### 📝 Scenario Description
Replace an unmonitored crontab job with a native systemd timer unit `/etc/systemd/system/maint_X.timer`. Configure the timer to execute `/usr/local/bin/maint_X.sh` daily at 03:00 UTC with persistent catch-up execution (`Persistent=true`).

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Create matching service unit
cat <<'EOF' > /etc/systemd/system/maint_X.service
[Unit]
Description=Scheduled Maintenance X Execution

[Service]
Type=oneshot
ExecStart=/usr/local/bin/maint_X.sh
EOF

# 2. Create timer unit
cat <<'EOF' > /etc/systemd/system/maint_X.timer
[Unit]
Description=Daily Maintenance X Timer (03:00 UTC)

[Timer]
OnCalendar=*-*-* 03:00:00
Persistent=true

[Install]
WantedBy=timers.target
EOF

# 3. Reload and enable timer
systemctl daemon-reload
systemctl enable --now maint_X.timer
```

#### 🔍 Verification
```bash
systemctl list-timers --all | grep maint_X
# Verify next scheduled execution date and time
```

---

### Incident Pattern 3: Cgroups v2 Resource Throttling via Drop-in Overrides
**Scenarios:** `#01003`, `#01013`, `#01023`, ...  
**Difficulty:** Production Firefighter | **Target Time:** 2 mins

#### 📝 Scenario Description
Background reporting job `batch_calc_X.service` is causing CPU starvation across web services. Create a drop-in override enforcing `CPUQuota=40%` without editing the vendor-managed unit file in `/usr/lib/systemd/system/`.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Create drop-in directory
mkdir -p /etc/systemd/system/batch_calc_X.service.d

# 2. Add resource constraint override
cat <<'EOF' > /etc/systemd/system/batch_calc_X.service.d/cpu.conf
[Service]
CPUQuota=40%
MemoryMax=512M
EOF

# 3. Reload systemd daemon to compile cgroups v2 parameters
systemctl daemon-reload
systemctl restart batch_calc_X.service
```

---

## 📋 Domain 02 Mastery Checklist
- [ ] Understand structure of `[Unit]`, `[Service]`, and `[Install]` sections.
- [ ] Master differences between service types: `Type=simple`, `forking`, `oneshot`.
- [ ] Can schedule calendar events with systemd timers (`OnCalendar=*-*-* 02:00:00`).
- [ ] Can unmask units: `systemctl unmask service_name`.
- [ ] Can constrain CPU and memory consumption with `CPUQuota=` and `MemoryMax=`.
- [ ] Master log inspection with `journalctl -u service -f` and `--vacuum-size=`.
