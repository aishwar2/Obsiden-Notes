---
title: "RHEL 9 Domain 08: Packaging & DNF Repositories (#07001 - #08000)"
tags:
  - rhel9
  - packaging
  - dnf
  - rpm
  - repositories
  - rhcsa
created: 2026-11-04
updated: 2026-11-04
---

# 📦 Domain 08: Packaging & DNF Repositories (#07001 - #08000)

> 📚 **Part of RHEL 9 10,000 Question Bank** | Master Index: [[00_RHEL9_10000_Master_Study_Map]]  
> **Domain:** Packaging & DNF Repositories | **Scenarios:** 1,000 Labs (#07001 – #08000)

---

## 🗺️ DNF & RPM Architecture

```mermaid
flowchart TD
    Remote["Remote / Local RPM Repository<br>(baseurl=http:// or file:///)"]
    RepoFile["Repository Definition<br>(/etc/yum.repos.d/*.repo)"]
    DNF["DNF Package Manager<br>(Resolves deps, downloads packages)"]
    RPMDB["RPM Database (/var/lib/rpm)<br>Local package database"]
    Files["Installed Binaries & Configs<br>(/usr/bin/*, /etc/*)"]

    Remote --> DNF
    RepoFile --> DNF
    DNF --> RPMDB
    RPMDB --> Files
```

---

## ⚡ Core CLI Cheat Sheet

| Task | Command | Exam Pro-Tip |
| :--- | :--- | :--- |
| **List Repositories** | `dnf repolist` | Displays repo ID, repo name, and status. |
| **Create Repo File** | Write `/etc/yum.repos.d/custom.repo` | Requires `[repo_id]`, `name=`, `baseurl=`, `enabled=1`. |
| **Verify Package Files** | `rpm -V package_name` | Detects modified binaries, permissions, or config files. |
| **Find File Owner** | `rpm -qf /path/to/binary` | Identifies which package installed a specific file. |
| **List Package Files** | `rpm -ql package_name` | Lists all files installed by package. |
| **List Config Files** | `rpm -qc package_name` | Lists only configuration files installed by package. |
| **Manage App Streams** | `dnf module list nodejs` | RHEL 9 AppStream module versions. |
| **Switch Module Stream** | `dnf module enable nodejs:18` | Switches default stream before installing. |
| **Clean Package Cache** | `dnf clean all` | Purges cached repository metadata and packages. |

---

## 🛠️ Core Incident Patterns & Solutions (Q07001 - Q08000)

### Incident Pattern 1: Local Offline DNF Repository Configuration
**Scenarios:** `#07001`, `#07011`, `#07021`, ...  
**Difficulty:** Junior SysAdmin | **Target Time:** 2 mins

#### 📝 Scenario Description
Configure a local DNF repository file `/etc/yum.repos.d/local_X.repo` pointing to directory `file:///opt/local_repo_X`. Set `gpgcheck=0` and ensure the repository is enabled and visible in `dnf repolist`.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Create the repository definition
cat <<'EOF' > /etc/yum.repos.d/local_X.repo
[local_X]
name=Internal Local Mirror X
baseurl=file:///opt/local_repo_X
enabled=1
gpgcheck=0
EOF

# 2. Rebuild DNF metadata cache
dnf clean all
dnf repolist
```

#### 🔍 Verification
```bash
dnf repolist | grep "local_X"
# Must display repo ID local_X enabled
```

---

### Incident Pattern 2: Security Auditing of Modified System Files with `rpm -V`
**Scenarios:** `#07002`, `#07012`, `#07022`, ...  
**Difficulty:** Senior SRE | **Target Time:** 2 mins

#### 📝 Scenario Description
A system security scanner detected that a critical package binary may have been altered or replaced. Run an RPM verification audit on package `curl`, identify changes, and output findings.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Run RPM verification
rpm -V curl

# Interpreting output flags:
# S: file Size differs
# M: Mode/permissions differ
# 5: MD5/SHA256 checksum differs (content was modified!)
# D: Device major/minor mismatch
# L: readLink path mismatch
# U: User ownership differs
# G: Group ownership differs
# T: Modification Time differs
```

---

## 📋 Domain 08 Mastery Checklist
- [ ] Understand repository file syntax (`[id]`, `name`, `baseurl`, `gpgcheck`, `enabled`).
- [ ] Master querying package ownership (`rpm -qf /bin/ls`).
- [ ] Understand DNF modules and streams (`dnf module enable/install`).
- [ ] Master RPM verification flags (`rpm -V`).
