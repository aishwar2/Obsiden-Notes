---
title: "RHEL 9 Domain 06: User, Group & Identity Management (#05001 - #06000)"
tags:
  - rhel9
  - users
  - groups
  - sudoers
  - permissions
  - rhcsa
created: 2026-11-04
updated: 2026-11-04
---

# 👤 Domain 06: User, Group & Identity Management (#05001 - #06000)

> 📚 **Part of RHEL 9 10,000 Question Bank** | Master Index: [[00_RHEL9_10000_Master_Study_Map]]  
> **Domain:** User, Group & Identity Management | **Scenarios:** 1,000 Labs (#05001 – #06000)

---

## 🗺️ Linux Permissions & Identity Hierarchy

```mermaid
flowchart TD
    User["User (UID) & Group (GID)"]
    Perms["Standard UNIX Bits (rwx rwx rwx)"]
    Special["Special Permission Bits"]
    SUID["SUID (4xxx)<br>Run with file owner UID"]
    SGID["SGID (2xxx)<br>Inherit directory group ownership"]
    Sticky["Sticky Bit (1xxx)<br>Only file owner can delete"]
    Sudo["Granular Sudo (/etc/sudoers.d/)"]

    User --> Perms
    Perms --> Special
    Special --> SUID
    Special --> SGID
    Special --> Sticky
    User --> Sudo
```

---

## ⚡ Core CLI Cheat Sheet

| Task | Command | Exam Pro-Tip |
| :--- | :--- | :--- |
| **Create User with UID & Shell** | `useradd -u 2500 -s /sbin/nologin -g groupname username` | `-s /sbin/nologin` disables interactive shell access. |
| **Add Secondary Group** | `usermod -aG developers username` | **Always** include `-a` (append) or secondary groups are wiped! |
| **Configure Password Aging** | `chage -m 2 -M 90 -W 7 username` | `-m` (min days), `-M` (max days), `-W` (warning days). |
| **Create Passwordless Sudo Drop-in**| `echo "user ALL=(ALL) NOPASSWD: /path/bin" > /etc/sudoers.d/user` | Set permissions to `0440` and validate with `visudo -cf`! |
| **Enforce SGID on Directory** | `chmod 2775 /shared/folder` or `chmod g+s /shared/folder` | Notice `drwxrwsr-x` (`s` in group execute position). |
| **Enforce Sticky Bit** | `chmod 1777 /shared/scratch` or `chmod +t /shared/scratch` | Notice `drwxrwxrwt` (`t` in others execute position). |
| **Lock / Unlock Account** | `usermod -L username` / `usermod -U username` | Adds `!` prefix to password hash in `/etc/shadow`. |

---

## 🛠️ Core Incident Patterns & Solutions (Q05001 - Q06000)

### Incident Pattern 1: Service User Provisioning with Specific UID & Secondary Groups
**Scenarios:** `#05001`, `#05011`, `#05021`, ...  
**Difficulty:** Junior SysAdmin | **Target Time:** 2 mins

#### 📝 Scenario Description
Provision a system service user `svc_app_X` with specific UID `2050`, primary group `appusers_X`, supplementary group `wheel`, and restricted non-interactive login shell `/sbin/nologin`.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Create primary group first
groupadd appusers_X

# 2. Create user with required flags
useradd -u 2050 -g appusers_X -G wheel -s /sbin/nologin -m svc_app_X
```

#### 🔍 Verification
```bash
id svc_app_X
# Must show: uid=2050(svc_app_X) gid=...(appusers_X) groups=...(appusers_X),...(wheel)
grep svc_app_X /etc/passwd | cut -d: -f7 # Must show /sbin/nologin
```

---

### Incident Pattern 2: Granular Passwordless Sudo Privileges in `/etc/sudoers.d/`
**Scenarios:** `#05002`, `#05012`, `#05022`, ...  
**Difficulty:** Senior SRE | **Target Time:** 2 mins

#### 📝 Scenario Description
Allow developer `dev_ops_X` to execute administrative restart commands on `httpd` (`/usr/bin/systemctl restart httpd`) with root privileges without prompting for a password. Do NOT give them blanket full root access.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Write drop-in definition
cat <<'EOF' > /etc/sudoers.d/dev_ops_X
dev_ops_X ALL=(root) NOPASSWD: /usr/bin/systemctl restart httpd, /usr/bin/systemctl status httpd
EOF

# 2. Enforce strict permissions (required by sudo)
chmod 0440 /etc/sudoers.d/dev_ops_X

# 3. Validate sudoers syntax
visudo -cf /etc/sudoers.d/dev_ops_X
# Must return: /etc/sudoers.d/dev_ops_X: parsed OK
```

---

### Incident Pattern 3: Collaborative Team Directory with SGID Bit
**Scenarios:** `#05003`, `#05013`, `#05023`, ...  
**Difficulty:** Junior SysAdmin | **Target Time:** 2 mins

#### 📝 Scenario Description
Create a collaborative directory `/data/collab_X` owned by group `finance_X`. Ensure that any file created inside this directory automatically inherits group `finance_X` regardless of the creating user's primary group.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Create directory and assign group
mkdir -p /data/collab_X
chgrp finance_X /data/collab_X

# 2. Apply SGID bit (octal 2xxx or symbolic g+s)
chmod 2775 /data/collab_X
```

#### 🔍 Verification
```bash
ls -ld /data/collab_X
# Must show permissions: drwxrwsr-x ... finance_X
```

---

## 📋 Domain 06 Mastery Checklist
- [ ] Understand UID allocations (UID < 1000 = system, UID >= 1000 = regular users).
- [ ] Always validate sudo drop-ins using `visudo -cf <file>`.
- [ ] Never edit `/etc/sudoers` directly if drop-in `/etc/sudoers.d/` is available.
- [ ] Understand SGID on directories (group inheritance) vs SGID on binaries.
- [ ] Master sticky bit (`chmod +t`) for shared public scratchpads.
