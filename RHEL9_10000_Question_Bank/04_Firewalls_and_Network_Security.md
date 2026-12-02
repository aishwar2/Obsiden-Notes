---
title: "RHEL 9 Domain 04: Firewalls & Network Security (#03001 - #04000)"
tags:
  - rhel9
  - firewalld
  - security
  - nftables
  - rhcsa
  - rhce
created: 2026-11-04
updated: 2026-11-04
---

# 🛡️ Domain 04: Firewalls & Network Security (#03001 - #04000)

> 📚 **Part of RHEL 9 10,000 Question Bank** | Master Index: [[00_RHEL9_10000_Master_Study_Map]]  
> **Domain:** Firewalls & Network Security | **Scenarios:** 1,000 Labs (#03001 – #04000)

---

## 🗺️ Firewalld Zones & Filter Pipeline

```mermaid
flowchart LR
    Packet["Incoming Packet"]
    ZoneCheck{"Zone Match Rule"}
    Trusted["trusted zone<br>(accept all)"]
    Public["public / dmz zone<br>(explicit services & rich rules)"]
    Drop["drop / block zone<br>(silent drop / reject)"]
    Dest["Local Service Socket<br>(e.g. port 80, 443, 22)"]

    Packet --> ZoneCheck
    ZoneCheck -->|Source / Interface| Trusted --> Dest
    ZoneCheck -->|Default / Interface| Public --> Dest
    ZoneCheck -->|Blacklisted / Unmatched| Drop
```

---

## ⚡ Core CLI Cheat Sheet

| Task | Command | Exam Pro-Tip |
| :--- | :--- | :--- |
| **Check Firewall State** | `firewall-cmd --state` | Verifies firewalld daemon is running. |
| **List Active Zone Rules** | `firewall-cmd --list-all` | Lists ports, services, rich rules, and forward ports. |
| **Allow Service (Permanent)** | `firewall-cmd --permanent --add-service=http` | Always include `--permanent`, then reload! |
| **Open Custom TCP Port** | `firewall-cmd --permanent --add-port=8080/tcp` | Remember protocol suffix `/tcp` or `/udp`. |
| **Add Source-Restricted Rich Rule** | `firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source address="10.0.0.0/24" port port="80" protocol="tcp" accept'` | Use single quotes to protect inner double quotes. |
| **Configure Port Forwarding** | `firewall-cmd --permanent --add-forward-port=port=80:proto=tcp:toport=8080` | Redirects external port 80 to internal 8080. |
| **Enable Outbound NAT** | `firewall-cmd --permanent --add-masquerade` | Required for router / container gateway nodes. |
| **Commit Changes** | `firewall-cmd --reload` | Synchronizes permanent configuration into runtime kernel. |

---

## 🛠️ Core Incident Patterns & Solutions (Q03001 - Q04000)

### Incident Pattern 1: Firewalld Rich Rules for Subnet Access Restriction
**Scenarios:** `#03001`, `#03011`, `#03021`, ...  
**Difficulty:** Senior SRE | **Target Time:** 2 mins

#### 📝 Scenario Description
Production security policy mandates that database port `5432/tcp` must only be accessible to application servers on subnet `10.200.50.0/24`. All other incoming connections to this port must be blocked.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Add permanent rich rule restricting access by source address
firewall-cmd --permanent --zone=public --add-rich-rule=\
'rule family="ipv4" source address="10.200.50.0/24" port port="5432" protocol="tcp" accept'

# 2. Reload firewall to apply changes
firewall-cmd --reload
```

#### 🔍 Verification
```bash
firewall-cmd --list-rich-rules
# Must display the exact rule:
# rule family="ipv4" source address="10.200.50.0/24" port port="5432" protocol="tcp" accept
```

---

### Incident Pattern 2: Incoming Port Redirection / Forwarding
**Scenarios:** `#03002`, `#03012`, `#03022`, ...  
**Difficulty:** Senior SRE | **Target Time:** 2 mins

#### 📝 Scenario Description
Configure firewalld to forward incoming traffic arriving on standard HTTP port `80/tcp` to internal non-privileged application listener port `8080/tcp`.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Add permanent port forward mapping
firewall-cmd --permanent --add-forward-port=port=80:proto=tcp:toport=8080

# 2. Ensure masquerade is enabled if forwarding across interfaces
firewall-cmd --permanent --add-masquerade

# 3. Reload firewall
firewall-cmd --reload
```

#### 🔍 Verification
```bash
firewall-cmd --list-forward-ports
# Must show: port=80:proto=tcp:toport=8080:toaddr=
```

---

## 📋 Domain 04 Mastery Checklist
- [ ] Understand distinction between runtime vs `--permanent` rules.
- [ ] Always execute `firewall-cmd --reload` after writing permanent rules.
- [ ] Master rich rule syntax (`rule family="ipv4" source ... port ... accept`).
- [ ] Know how to configure port redirection with `--add-forward-port`.
- [ ] Understand masquerading (`--add-masquerade`) for packet translation.
