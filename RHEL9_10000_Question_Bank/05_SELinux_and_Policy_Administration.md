---
title: "RHEL 9 Domain 05: SELinux & Policy Administration (#04001 - #05000)"
tags:
  - rhel9
  - selinux
  - security
  - semanage
  - restorecon
  - rhcsa
created: 2026-11-04
updated: 2026-11-04
---

# 🔒 Domain 05: SELinux & Policy Administration (#04001 - #05000)

> 📚 **Part of RHEL 9 10,000 Question Bank** | Master Index: [[00_RHEL9_10000_Master_Study_Map]]  
> **Domain:** SELinux & Policy Administration | **Scenarios:** 1,000 Labs (#04001 – #05000)

---

## 🗺️ SELinux Type Enforcement Architecture

```mermaid
flowchart TD
    Subject["Subject (Process)<br>httpd_t, mysqld_t"]
    Policy{"SELinux Policy Rules"}
    Object["Object (File / Socket / Port)<br>httpd_sys_content_t, http_port_t"]
    Action["Access Granted / Denied"]

    Subject --> Policy
    Object --> Policy
    Policy -->|Allowed by Type| Action
    Policy -->|Disallowed -> AVC Denial Log| Action
```

---

## ⚡ Core CLI Cheat Sheet

| Task | Command | Exam Pro-Tip |
| :--- | :--- | :--- |
| **Check Mode** | `getenforce` | `Enforcing`, `Permissive`, or `Disabled`. |
| **Set Temporary Mode** | `setenforce 1` or `setenforce 0` | 1 = Enforcing, 0 = Permissive. Does NOT survive reboot! |
| **Persist Mode** | Edit `/etc/selinux/config` | Change `SELINUX=enforcing`. |
| **View Contexts** | `ls -lZ` (files) or `ps -eZ` (processes) | Focus on the third field: `user:role:type:level`. |
| **Define Persistent fcontext** | `semanage fcontext -a -t httpd_sys_content_t '/srv/web(/.*)?'` | Quotes around regex are essential! |
| **Relabel Filesystem** | `restorecon -Rv /srv/web` | Applies the fcontext database definitions to disk. |
| **Inspect Booleans** | `getsebool -a \| grep httpd` | Shows `on` / `off` state of tunable toggles. |
| **Set Boolean (Permanent)** | `setsebool -P httpd_can_network_connect on` | Never forget `-P` (Persistent)! |
| **Add Custom Service Port** | `semanage port -a -t http_port_t -p tcp 8443` | Required when Apache/Nginx binds to non-standard port. |
| **Search Audit Denials** | `ausearch -m avc -ts recent` | Inspects `/var/log/audit/audit.log` for access violations. |

---

## 🛠️ Core Incident Patterns & Solutions (Q04001 - Q05000)

### Incident Pattern 1: Defining Persistent File Contexts for Custom Web Roots
**Scenarios:** `#04001`, `#04011`, `#04021`, ...  
**Difficulty:** Senior SRE | **Target Time:** 2 mins

#### 📝 Scenario Description
A web application was installed in non-standard path `/srv/webapp_X`. Even though file permissions are `0755`, Apache returns `403 Forbidden` because the directory inherited default context `default_t` or `var_t`. Permanently assign context `httpd_sys_content_t` and relabel the directory tree.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Define persistent context regex in SELinux database
semanage fcontext -a -t httpd_sys_content_t '/srv/webapp_X(/.*)?'

# 2. Relabel files matching policy
restorecon -Rv /srv/webapp_X
```

#### 🔍 Verification
```bash
ls -ldZ /srv/webapp_X
# Must show type: unconfined_u:object_r:httpd_sys_content_t:s0
```

#### 🧠 Key Explanation & Exam Hints
> [!caution] Avoid `chcon` for Persistent Changes!
> Using `chcon -t httpd_sys_content_t /srv/webapp_X` is only temporary. As soon as the system runs `restorecon` or an automatic filesystem relabel occurs, `chcon` changes are wiped out! In the RHCSA/RHCE exam, you **must** use `semanage fcontext` followed by `restorecon`.

---

### Incident Pattern 2: Permitting Web Server Outbound Database Connect
**Scenarios:** `#04002`, `#04012`, `#04022`, ...  
**Difficulty:** Junior SysAdmin | **Target Time:** 1 min

#### 📝 Scenario Description
A web application server throws network connection timeout errors when attempting to query a remote MySQL database on port 3306. SELinux is blocking Apache from opening outbound network sockets. Enable the appropriate boolean persistently.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Inspect current boolean state
getsebool httpd_can_network_connect_db

# 2. Toggle boolean permanently
setsebool -P httpd_can_network_connect_db on
```

---

### Incident Pattern 3: Custom Port Labeling for Non-Standard Listeners
**Scenarios:** `#04003`, `#04013`, `#04023`, ...  
**Difficulty:** Senior SRE | **Target Time:** 2 mins

#### 📝 Scenario Description
Apache was reconfigured to listen on custom port `8443/tcp`. Systemd fails to start the service with error `(13) Permission denied: AH00072: make_sock: could not bind to address`. Label port 8443 with type `http_port_t`.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Add port mapping to SELinux policy
semanage port -a -t http_port_t -p tcp 8443

# 2. Restart web service
systemctl restart httpd
```

---

## 📋 Domain 05 Mastery Checklist
- [ ] Understand why `setenforce 0` is forbidden in production exams.
- [ ] Know how to find SELinux booleans: `getsebool -a | grep <keyword>`.
- [ ] Always pass `-P` to `setsebool` for persistence.
- [ ] Master the 2-step workflow: `semanage fcontext -a -t ...` then `restorecon -Rv ...`.
- [ ] Understand port labeling with `semanage port -a -t ... -p tcp <port>`.
