---
title: "RHEL 9 Domain 10: Containerization & Podman (#09001 - #10000)"
tags:
  - rhel9
  - podman
  - containers
  - quadlets
  - systemd
  - rhcsa
  - rhce
created: 2026-11-04
updated: 2026-11-04
---

# 🐳 Domain 10: Containerization & Podman (#09001 - #10000)

> 📚 **Part of RHEL 9 10,000 Question Bank** | Master Index: [[00_RHEL9_10000_Master_Study_Map]]  
> **Domain:** Containerization & Podman | **Scenarios:** 1,000 Labs (#09001 – #10000)

---

## 🗺️ Podman Daemonless & Rootless Architecture

```mermaid
flowchart TD
    User["Candidate / Unprivileged User"]
    UserNS["User Namespaces (subuid / subgid mapping)"]
    PodmanCLI["Podman CLI (Daemonless Fork/Exec)"]
    Storage["Container Storage (~/.local/share/containers/)"]
    Systemd["systemd Integration<br>(Quadlets / podman generate systemd)"]
    Container["Running Container<br>(Isolated PID, Net, Mount Namespaces)"]

    User --> UserNS
    UserNS --> PodmanCLI
    PodmanCLI --> Storage
    PodmanCLI --> Container
    Systemd --> Container
```

---

## ⚡ Core CLI Cheat Sheet

| Task | Command | Exam Pro-Tip |
| :--- | :--- | :--- |
| **Run Detached Container** | `podman run -d --name web -p 8080:80 nginx:latest` | Publishes container port 80 to host port 8080. |
| **Mount Host Volume with SELinux**| `podman run -d -v /opt/data:/data:Z ubi9/ubi-minimal` | **Crucial:** `:Z` applies private unshared SELinux container label! |
| **Generate systemd Unit** | `podman generate systemd --name web --files --new` | Creates `container-web.service`. |
| **Inspect Container JSON** | `podman inspect web --format '{{.NetworkSettings.IPAddress}}'` | Use Go templates to extract exact fields. |
| **View Container Logs** | `podman logs -f web` | Follow live container stdout/stderr. |
| **Execute Command Inside** | `podman exec -it web bash` | Opens interactive shell inside running container. |
| **User linger (Rootless on Boot)**| `loginctl enable-linger candidate` | Keeps rootless systemd services running when logged out! |

---

## 🛠️ Core Incident Patterns & Solutions (Q09001 - Q10000)

### Incident Pattern 1: Container Volume Mount with SELinux `:Z` Flag
**Scenarios:** `#09001`, `#09011`, `#09021`, ...  
**Difficulty:** Junior SysAdmin | **Target Time:** 2 mins

#### 📝 Scenario Description
Run a Podman container named `web_node_X` mounting host directory `/opt/data_X` to internal container mount `/app/data`. If SELinux is in enforcing mode, the container process will encounter `Permission Denied` when reading or writing to the volume unless the volume flag `:Z` is applied.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Create host directory
mkdir -p /opt/data_X

# 2. Run container with :Z flag
podman run -d --name web_node_X \
    --restart unless-stopped \
    -v /opt/data_X:/app/data:Z \
    registry.access.redhat.com/ubi9/ubi-minimal:latest sleep 3600
```

#### 🔍 Verification
```bash
# Verify mount and SELinux label
podman inspect web_node_X --format '{{json .Mounts}}'
ls -ldZ /opt/data_X
# Context will show container_file_t:s0:c...
```

---

### Incident Pattern 2: Auto-Generating systemd Service for Container Lifecycle
**Scenarios:** `#09002`, `#09012`, `#09022`, ...  
**Difficulty:** Senior SRE | **Target Time:** 3 mins

#### 📝 Scenario Description
Ensure existing Podman container `db_cache_X` automatically starts on host system boot under systemd management.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Generate systemd unit file
podman generate systemd --name db_cache_X --files --new

# 2. Move unit file into systemd path
mv container-db_cache_X.service /etc/systemd/system/container-db_cache_X.service

# 3. Reload daemon and enable
systemctl daemon-reload
systemctl enable container-db_cache_X.service
```

---

## 📋 Domain 10 Mastery Checklist
- [ ] Understand why Podman is daemonless compared to Docker.
- [ ] Master volume flags: `:Z` (private/isolated) vs `:z` (shared between containers).
- [ ] Know how to generate systemd units: `podman generate systemd --name ... --files --new`.
- [ ] Understand rootless containers and user lingering with `loginctl enable-linger`.
- [ ] Can inspect IP addresses, ports, and mounts with `podman inspect`.
