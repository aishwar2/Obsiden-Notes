---
title: "RHEL 9 Domain 03: Network Configuration & Routing (#02001 - #03000)"
tags:
  - rhel9
  - networking
  - nmcli
  - routes
  - bonding
  - rhcsa
  - rhce
created: 2026-11-04
updated: 2026-11-04
---

# 🌐 Domain 03: Network Configuration & Routing (#02001 - #03000)

> 📚 **Part of RHEL 9 10,000 Question Bank** | Master Index: [[00_RHEL9_10000_Master_Study_Map]]  
> **Domain:** Network Configuration & Routing | **Scenarios:** 1,000 Labs (#02001 – #03000)

---

## 🗺️ NetworkManager Architecture in RHEL 9

```mermaid
flowchart TD
    NM["NetworkManager Daemon"]
    Profiles["Keyfile Profiles<br>(/etc/NetworkManager/system-connections/*.nmconnection)"]
    CLI["nmcli CLI / nmtui TUI"]
    Kernel["Linux Kernel Networking Stack (iproute2)"]
    Devices["Interfaces (eth0, bond0, br0, team0)"]

    CLI --> NM
    NM --> Profiles
    NM --> Kernel
    Kernel --> Devices
```

---

## ⚡ Core CLI Cheat Sheet

| Task | Command | Exam Pro-Tip |
| :--- | :--- | :--- |
| **Show Connections** | `nmcli connection show` | Note Connection Name vs Device Name. |
| **Show Active Devices** | `nmcli device status` | Check if interface is `connected` or `disconnected`. |
| **Static IPv4 Config** | `nmcli con mod con_name ipv4.method manual ipv4.addresses IP/24 ipv4.gateway GW ipv4.dns DNS` | Don't forget `ipv4.method manual`! |
| **Add Secondary IP** | `nmcli con mod con_name +ipv4.addresses 10.0.0.5/24` | Notice the `+` sign to append without overwriting! |
| **Add Persistent Route** | `nmcli con mod con_name +ipv4.routes "172.16.0.0/24 192.168.1.1"` | Appends static routing entry to connection keyfile. |
| **Reactivate Connection** | `nmcli con up con_name` | Required to apply changes made via `nmcli con mod`. |
| **Create Active-Backup Bond** | `nmcli con add type bond con-name bond0 ifname bond0 bond.options "mode=active-backup"` | Mode 1 provides simple failover without switch LACP. |
| **Attach Bond Slave** | `nmcli con add type ethernet con-name bond0-p1 ifname eth1 master bond0` | Slaves inherit master device binding. |
| **Create Network Bridge** | `nmcli con add type bridge con-name br0 ifname br0` | Used for KVM virtualization and container pods. |

---

## 🛠️ Core Incident Patterns & Solutions (Q02001 - Q03000)

### Incident Pattern 1: Static IPv4 & DNS Configuration with nmcli
**Scenarios:** `#02001`, `#02011`, `#02021`, ...  
**Difficulty:** Junior SysAdmin | **Target Time:** 2 mins

#### 📝 Scenario Description
Provision a static network profile `con_eth_X` on device `eth0` with IP `192.168.10.X/24`, default gateway `192.168.10.1`, and DNS server `8.8.8.8`. Ensure the configuration automatically activates on boot.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Create or modify network connection profile
nmcli connection add type ethernet con-name con_eth_X ifname eth0 \
    ipv4.method manual \
    ipv4.addresses 192.168.10.X/24 \
    ipv4.gateway 192.168.10.1 \
    ipv4.dns 8.8.8.8 \
    connection.autoconnect yes

# 2. Activate the connection
nmcli connection up con_eth_X
```

#### 🔍 Verification
```bash
ip addr show eth0 # Must display 192.168.10.X/24
ip route show default # Must display default via 192.168.10.1
cat /etc/resolv.conf # Must list nameserver 8.8.8.8
```

---

### Incident Pattern 2: Adding Persistent Static Route to Internal Subnet
**Scenarios:** `#02003`, `#02013`, `#02023`, ...  
**Difficulty:** Senior SRE | **Target Time:** 2 mins

#### 📝 Scenario Description
Traffic destined for the internal microservice subnet `172.16.50.0/24` must be routed through router `192.168.1.254` on profile `static_con_X`. Configure a persistent route that survives reboots and interface restarts.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Append route using the + modifier
nmcli connection modify static_con_X +ipv4.routes "172.16.50.0/24 192.168.1.254"

# 2. Re-apply connection settings to update kernel routing table
nmcli connection up static_con_X
```

#### 🔍 Verification
```bash
ip route | grep "172.16.50.0/24"
# Must display: 172.16.50.0/24 via 192.168.1.254 dev eth0
```

---

### Incident Pattern 3: High-Availability Network Bond (Active-Backup) Setup
**Scenarios:** `#02004`, `#02014`, `#02024`, ...  
**Difficulty:** Production Firefighter | **Target Time:** 3 mins

#### 📝 Scenario Description
Configure a resilient active-backup network bond `bond0` grouping physical interfaces `eth1` and `eth2` to prevent single-NIC failure outages.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Create bond master interface
nmcli con add type bond con-name bond0 ifname bond0 \
    bond.options "mode=active-backup,miimon=100" \
    ipv4.method manual ipv4.addresses 10.0.10.100/24

# 2. Attach physical slave interfaces
nmcli con add type ethernet con-name bond0-s1 ifname eth1 master bond0
nmcli con add type ethernet con-name bond0-s2 ifname eth2 master bond0

# 3. Bring up master bond
nmcli con up bond0
```

---

## 📋 Domain 03 Mastery Checklist
- [ ] Understand keyfile storage in `/etc/NetworkManager/system-connections/`.
- [ ] Can configure manual IPv4 and IPv6 addresses using `nmcli`.
- [ ] Know how to append routes using `+ipv4.routes`.
- [ ] Can configure network bonding and team interfaces.
- [ ] Master link troubleshooting with `ip link`, `ip route`, `ss -tulpn`.
