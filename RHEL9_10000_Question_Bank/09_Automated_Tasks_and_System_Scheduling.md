---
title: "RHEL 9 Domain 09: Automated Tasks & System Scheduling (#08001 - #09000)"
tags:
  - rhel9
  - cron
  - logrotate
  - scheduling
  - automation
  - rhcsa
created: 2026-11-04
updated: 2026-11-04
---

# ⏱️ Domain 09: Automated Tasks & System Scheduling (#08001 - #09000)

> 📚 **Part of RHEL 9 10,000 Question Bank** | Master Index: [[00_RHEL9_10000_Master_Study_Map]]  
> **Domain:** Automated Tasks & System Scheduling | **Scenarios:** 1,000 Labs (#08001 – #09000)

---

## 🗺️ Task Scheduling & Log Retention Ecosystem

```mermaid
flowchart TD
    Clock["System Real-Time Clock / Monotonic Timer"]
    Cron["crond Daemon (/etc/cron.d/, crontab)"]
    Timers["systemd Timers (*.timer OnCalendar)"]
    Paths["systemd Path Units (*.path PathModified)"]
    Logrotate["Logrotate Daemon (/etc/logrotate.d/)"]
    Workloads["Backups, Maintenance Scripts, Compressed Logs"]

    Clock --> Cron
    Clock --> Timers
    Paths --> Workloads
    Cron --> Workloads
    Timers --> Workloads
    Logrotate --> Workloads
```

---

## ⚡ Core CLI Cheat Sheet

| Task | Command | Exam Pro-Tip |
| :--- | :--- | :--- |
| **Edit User Crontab** | `crontab -e` (for current user) or `crontab -u candidate -e` | Remember 5 fields: `min hour day month weekday command`. |
| **Drop-in System Cron** | Create `/etc/cron.d/job_name` | Includes 6th field: **username** before command! |
| **Crontab Syntax Check** | `crontab -l` | Lists scheduled crontab entries. |
| **Test Logrotate Dry-Run** | `logrotate -d /etc/logrotate.d/app` | Prints debug evaluation without modifying logs. |
| **Force Logrotate Live** | `logrotate -f /etc/logrotate.d/app` | Forces rotation immediately to test scripts. |
| **Create Path Unit** | Write `/etc/systemd/system/watcher.path` | Activates `watcher.service` on filesystem changes. |

---

## 🛠️ Core Incident Patterns & Solutions (Q08001 - Q09000)

### Incident Pattern 1: Scheduled Unattended Backup via `/etc/cron.d/`
**Scenarios:** `#08001`, `#08011`, `#08021`, ...  
**Difficulty:** Junior SysAdmin | **Target Time:** 2 mins

#### 📝 Scenario Description
Schedule a system maintenance job `/opt/scripts/backup_X.sh` for user `root` to execute automatically every night at 02:45 UTC without interactive crontab dependencies.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Create drop-in cron definition
cat <<'EOF' > /etc/cron.d/db_backup_X
# Minute Hour Day Month Weekday User Command
45 2 * * * root /opt/scripts/backup_X.sh
EOF

# 2. Enforce strict permissions (cron requires non-executable 0644)
chmod 0644 /etc/cron.d/db_backup_X
```

---

### Incident Pattern 2: Logrotate Retention & Gzip Compression Policy
**Scenarios:** `#08002`, `#08012`, `#08022`, ...  
**Difficulty:** Senior SRE | **Target Time:** 2 mins

#### 📝 Scenario Description
Application logs in `/var/log/app_X/*.log` are filling up the root partition. Deploy a logrotate policy rotating files weekly, keeping 4 rotated generations, compressing rotated logs with gzip, and skipping empty files.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Create logrotate policy
cat <<'EOF' > /etc/logrotate.d/app_X
/var/log/app_X/*.log {
    weekly
    rotate 4
    compress
    missingok
    notifempty
    create 0640 candidate candidate
}
EOF

# 2. Test configuration with debug dry-run
logrotate -d /etc/logrotate.d/app_X
```

---

## 📋 Domain 09 Mastery Checklist
- [ ] Understand 5 fields in `crontab -e` vs 6 fields in `/etc/cron.d/`.
- [ ] Master logrotate directives (`weekly`, `rotate 4`, `compress`, `postrotate`).
- [ ] Understand systemd `.path` units for event-driven automation.
- [ ] Know how to verify cron jobs in logs: `grep CRON /var/log/cron` or `journalctl -u crond`.
