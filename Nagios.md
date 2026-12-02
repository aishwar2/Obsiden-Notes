---
title: "Nagios Enterprise Infrastructure Monitoring & Custom Plugin Engineering Master Guide"
tags:
  - devops
  - nagios
  - monitoring
  - observability
  - sysadmin
  - nrpe
  - alerting
  - sre
date_created: 2026-11-02
status: complete
---

# Nagios Enterprise Infrastructure Monitoring & Custom Plugin Engineering Master Guide

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **Systems & Scripting**: [[Linux]] | [[Bash]] | [[Python]] | [[Ports]] | [[Ansible]] | [[Docker]]

---

## 1. Visual Architecture & Nagios Monitoring Mind Map

```mermaid
mindmap
  root((Nagios Core))
    Core Architecture & Daemon
      Event Scheduler nagios.cfg
      Object Configuration Engine
      Runtime Status status.dat
      State Retention retention.dat
      Named Pipe nagios.cmd
    Object Hierarchy & Relationships
      Hosts and Hostgroups
      Services and Servicegroups
      Contacts and Escalations
      Commands and Macro Expansions
      Timeperiods 24x7 vs Workhours
    Check Mechanisms
      Active Checks Nagios Initiated
        ICMP Ping check_ping
        TCP UDP Ports check_http check_tcp
        SNMP Network Switches
      Passive Checks Agent Pushed
        NSCA Service Check Acceptor
        Direct Injection into nagios.cmd
      Remote Agent NRPE Port 5666
        SSL Encryption allowed_hosts
        dont_blame_nrpe Security
    State Machine & Alerting
      Hard vs Soft States
      max_check_attempts and retry_interval
      Flap Detection Thresholds
      Notification Escalation Trees
    Custom Plugin Development
      Exit Codes 0 OK 1 WARN 2 CRIT 3 UNKNOWN
      Performance Data Syntax Label Value UOM
      Custom Bash and Python Plugins
    Evolution & Modern SRE
      Nagios State Checks vs Prometheus Time-Series
      Grafana and Alertmanager Integration
```

---

## 2. Distributed NRPE Monitoring Architecture

```mermaid
graph TD
    NagiosMaster["Nagios Core Monitoring Server (10.0.1.50)"]
    
    subgraph Core_Daemon ["Nagios Core Daemon"]
        NagiosMaster --> Scheduler[Event Scheduler & Check Queue]
        Scheduler --> CheckNRPE["check_nrpe Plugin Binary"]
    end

    CheckNRPE -->|TCP 5666 SSL Encrypted Query| Host1["Remote Web Server (10.0.1.10)"]
    CheckNRPE -->|TCP 5666 SSL Encrypted Query| Host2["Remote DB Server (10.0.2.20)"]

    subgraph Remote_Managed_Host ["Remote Managed Host (10.0.1.10)"]
        Host1 --> NRPE_Daemon["nagios-nrpe-server (/etc/nagios/nrpe.cfg)"]
        NRPE_Daemon --> CheckDisk["/usr/lib/nagios/plugins/check_disk"]
        NRPE_Daemon --> CheckMem["/usr/lib/nagios/plugins/custom_check_mem.py"]
        NRPE_Daemon --> CheckProc["/usr/lib/nagios/plugins/check_procs"]
        CheckDisk --> NRPE_Daemon
        CheckMem --> NRPE_Daemon
        CheckProc --> NRPE_Daemon
    end

    NRPE_Daemon -->>|Returns Exit Code 0-3 + Text + Perfdata| CheckNRPE
```

---

## 3. Nagios State Machine: Soft vs Hard States & Flapping

```mermaid
stateDiagram-v2
    [*] --> OK
    OK --> Soft_Warning: Check Fails (Attempt 1 of 3)
    Soft_Warning --> Soft_Warning: Check Fails (Attempt 2 of 3)
    Soft_Warning --> Hard_Critical: Check Fails (Attempt 3 of 3)
    
    note right of Soft_Warning
      SOFT STATE:
      • No notifications sent!
      • Scheduled at 'retry_interval'
    end note

    note right of Hard_Critical
      HARD STATE:
      • Alerts & PagerDuty notifications DISPATCHED!
      • Handlers triggered
    end note

    Hard_Critical --> OK: Service Recovers (Attempt 1)
    note right of OK
      RECOVERY:
      • Notification sent: Service RECOVERED
    end note
```

### Soft State vs Hard State Definitions
1. **Soft State**: When a service or host check fails for the first time, it enters a Soft state. Nagios does **not** send notifications during soft states. It reschedules the check at the aggressive `retry_interval` (e.g. every 1 minute) up to `max_check_attempts` (e.g. 3 attempts).
2. **Hard State**: When a service remains in a non-OK state after exceeding `max_check_attempts`, the state transitions to a **Hard State**. Nagios immediately dispatches notification emails/webhooks to contacts and triggers event handlers.
3. **Flapping Detection**: If a service alternates rapidly between OK and CRITICAL, Nagios flags the service as **flapping**, temporarily muting notifications to prevent on-call alert fatigue until the service stabilizes.

---

## 4. Nagios Plugin API Standard & Exit Codes

Every custom Nagios plugin is an executable script or binary that conforms to the POSIX exit code contract:

| Exit Code | State Severity | Nagios UI Color | Meaning |
|:---:|:---:|:---:|:---|
| **`0`** | **OK** | **Green** | Service is functioning normally within all thresholds. |
| **`1`** | **WARNING** | **Yellow** | Service is operational but has breached warning thresholds. |
| **`2`** | **CRITICAL** | **Red** | Service has failed or breached critical thresholds. |
| **`3`** | **UNKNOWN** | **Orange** | Plugin execution error (missing dependency, invalid arguments, network timeout). |

### Performance Data (Perfdata) Syntax Specification
Plugins return performance data separated from human-readable text by the pipe (`|`) character:
```text
TEXT OUTPUT | 'label'=value[UOM];[warn];[crit];[min];[max]
```
- **`UOM`** (Unit of Measure): `s` (seconds), `%` (percentage), `B`/`KB`/`MB`/`GB` (bytes), `c` (continuous counter).
- **Example**: `DISK OK - /var free: 12GB (30%) | /var=28GB;32;36;0;40`

---

## 5. Custom Production Monitoring Plugins

### Plugin 1: SSL/TLS Expiration Check Plugin (Bash)

```bash
#!/usr/bin/env bash
# ==============================================================================
# Script: check_ssl_cert.sh
# Purpose: Nagios plugin to check SSL certificate days remaining
# ==============================================================================
set -euo pipefail

HOST="${1:?Usage: $0 <host> [warn_days] [crit_days]}"
PORT="${2:-443}"
WARN_DAYS="${3:-30}"
CRIT_DAYS="${4:-14}"

# Fetch expiration date string
EXPIRY_STR=$(echo | openssl s_client -servername "${HOST}" -connect "${HOST}:${PORT}" 2>/dev/null | openssl x509 -noout -enddate 2>/dev/null | cut -d= -f2)

if [[ -z "${EXPIRY_STR}" ]]; then
    echo "UNKNOWN - Unable to connect to ${HOST}:${PORT} or retrieve TLS certificate"
    exit 3
fi

EXPIRY_EPOCH=$(date -d "${EXPIRY_STR}" +%s)
NOW_EPOCH=$(date +%s)
DAYS_LEFT=$(( (EXPIRY_EPOCH - NOW_EPOCH) / 86400 ))

PERFDATA="| days_remaining=${DAYS_LEFT}d;${WARN_DAYS};${CRIT_DAYS};0;"

if [[ "${DAYS_LEFT}" -le "${CRIT_DAYS}" ]]; then
    echo "CRITICAL - Certificate for ${HOST} expires in ${DAYS_LEFT} days (${EXPIRY_STR}) ${PERFDATA}"
    exit 2
elif [[ "${DAYS_LEFT}" -le "${WARN_DAYS}" ]]; then
    echo "WARNING - Certificate for ${HOST} expires in ${DAYS_LEFT} days (${EXPIRY_STR}) ${PERFDATA}"
    exit 1
else
    echo "OK - Certificate for ${HOST} valid for ${DAYS_LEFT} days (${EXPIRY_STR}) ${PERFDATA}"
    exit 0
fi
```

---

### Plugin 2: Redis Memory Utilization & Perfdata Monitor (Python)

```python
#!/usr/bin/env python3
"""
Nagios plugin to check Redis memory usage percentage with perfdata.
Usage: check_redis_mem.py -H <host> -p <port> -a <password> -w <warn_pct> -c <crit_pct>
"""
import sys
import argparse
import socket

def query_redis_info(host: str, port: int, password: str = None) -> dict:
    try:
        with socket.create_connection((host, port), timeout=5) as s:
            if password:
                s.sendall(f"AUTH {password}\r\n".encode("utf-8"))
                resp = s.recv(1024).decode("utf-8")
                if "+OK" not in resp:
                    print(f"UNKNOWN - Redis authentication failed: {resp.strip()}")
                    sys.exit(3)
                    
            s.sendall(b"INFO memory\r\n")
            data = b""
            while True:
                chunk = s.recv(4096)
                data += chunk
                if len(chunk) < 4096:
                    break
                    
            info = {}
            for line in data.decode("utf-8", errors="ignore").splitlines():
                if ":" in line and not line.startswith("#"):
                    k, v = line.split(":", 1)
                    info[k.strip()] = v.strip()
            return info
    except Exception as e:
        print(f"UNKNOWN - Connection to Redis on {host}:{port} failed: {e}")
        sys.exit(3)

def main():
    parser = argparse.ArgumentParser(description="Nagios Redis Memory Monitor")
    parser.add_argument("-H", "--host", default="127.0.0.1", help="Redis host")
    parser.add_argument("-p", "--port", type=int, default=6379, help="Redis port")
    parser.add_argument("-a", "--auth", default=None, help="Password")
    parser.add_argument("-w", "--warn", type=float, default=80.0, help="Warning % threshold")
    parser.add_argument("-c", "--crit", type=float, default=90.0, help="Critical % threshold")
    args = parser.parse_args()

    info = query_redis_info(args.host, args.port, args.auth)
    
    used_bytes = int(info.get("used_memory", 0))
    max_bytes = int(info.get("maxmemory", 0))
    
    used_mb = used_bytes / (1024 * 1024)
    
    if max_bytes == 0:
        # No maxmemory configured
        print(f"OK - Redis memory: {used_mb:.2f}MB (No maxmemory limit set) | used_memory={used_mb:.2f}MB;;;0;")
        sys.exit(0)
        
    max_mb = max_bytes / (1024 * 1024)
    usage_pct = (used_bytes / max_bytes) * 100.0
    
    perfdata = f"| mem_used_pct={usage_pct:.1f}%;{args.warn};{args.crit};0;100 used_memory={used_mb:.2f}MB;;;0;{max_mb:.2f}"
    msg = f"Redis Memory at {usage_pct:.1f}% ({used_mb:.1f}MB / {max_mb:.1f}MB) {perfdata}"
    
    if usage_pct >= args.crit:
        print(f"CRITICAL - {msg}")
        sys.exit(2)
    elif usage_pct >= args.warn:
        print(f"WARNING - {msg}")
        sys.exit(1)
    else:
        print(f"OK - {msg}")
        sys.exit(0)

if __name__ == "__main__":
    main()
```

---

## 6. Complete Production Nagios Configuration Files

### 1. Host and Hostgroup Definition (`hosts.cfg`)

```cfg
define host {
    use                     linux-server
    host_name               web-prod-01
    alias                   Production NGINX Web Server 1
    address                 10.0.1.10
    check_command           check-host-alive
    max_check_attempts      3
    check_interval          5
    retry_interval          1
    check_period            24x7
    notification_interval   60
    notification_period     24x7
    notification_options    d,u,r        # Down, Unreachable, Recovery
    contact_groups          sre-team
}

define hostgroup {
    hostgroup_name          web-servers
    alias                   Production Web Fleet
    members                 web-prod-01
}
```

---

### 2. Service Definition with NRPE Execution (`services.cfg`)

```cfg
define service {
    use                     generic-service
    hostgroup_name          web-servers
    service_description     Root Partition Disk Space
    check_command           check_nrpe!check_disk_root
    max_check_attempts      3
    check_interval          5
    retry_interval          1
    notification_interval   30
    contact_groups          sre-team
}

define service {
    use                     generic-service
    hostgroup_name          web-servers
    service_description     NGINX Process Health
    check_command           check_nrpe!check_nginx_proc
    max_check_attempts      2
    check_interval          2
    retry_interval          1
    contact_groups          sre-team
}
```

---

### 3. Command Definition with Argument Passing (`commands.cfg`)

```cfg
# Host check command via ICMP ping
define command {
    command_name    check-host-alive
    command_line    $USER1$/check_ping -H $HOSTADDRESS$ -w 3000.0,80% -c 5000.0,100% -p 5
}

# Check NRPE without remote arguments (Secure standard)
define command {
    command_name    check_nrpe
    command_line    $USER1$/check_nrpe -H $HOSTADDRESS$ -c $ARG1$ -t 15
}
```

---

### 4. Remote Managed Host Configuration (`/etc/nagios/nrpe.cfg`)

```ini
server_port=5666
server_address=0.0.0.0
nrpe_user=nagios
nrpe_group=nagios

# Restrict execution strictly to the IP of the central Nagios server!
allowed_hosts=127.0.0.1,10.0.1.50

# Security: Never enable argument passing from the network in production!
dont_blame_nrpe=0

# Pre-defined immutable local checks
command[check_disk_root]=/usr/lib/nagios/plugins/check_disk -w 20% -c 10% -p /
command[check_nginx_proc]=/usr/lib/nagios/plugins/check_procs -c 1: -C nginx
command[check_memory]=/usr/lib/nagios/plugins/custom_check_mem.py -w 85 -c 95
```

---

## 7. Nagios vs Prometheus + Grafana Architecture Comparison

| Architectural Dimension | Nagios Core | Prometheus + Grafana |
|:---|:---|:---|
| **Monitoring Paradigm** | **State-based / Status-based** (OK, WARN, CRIT) | **Metric-based / Time-series** (Float values over time) |
| **Data Model** | Flat text output + basic perfdata string | **Multi-dimensional** with key-value labels |
| **Collection Model** | Active execution fork/exec per check | HTTP Pull model (`/metrics` endpoint scraping) |
| **Scalability & CPU** | Heavy OS process fork overhead per check | Ultra-efficient single HTTP scrapers (100k samples/sec) |
| **Service Discovery** | Static configuration files | Dynamic discovery (Kubernetes API, AWS EC2, Consul) |
| **Dashboarding** | Basic legacy CGI interface | Rich, dynamic dashboards via **Grafana** |
| **Query Engine** | None (Exit code comparison) | **PromQL** (Rate, Histogram quantiles, Math) |

---

## 8. 15 Senior DevOps Nagios & Observability Interview Questions

#### Q1: What is the exact difference between an Active Check and a Passive Check in Nagios?
- **Active Check**: Scheduled and executed directly by the Nagios server daemon. Nagios forks a process to run a plugin binary (`check_ping`, `check_http`, `check_nrpe`) and captures its exit code and stdout.
- **Passive Check**: Executed out-of-band by an external client or agent (e.g. backup cron job, SNMP trap listener). The external script pushes results across the network via **NSCA (Nagios Service Check Acceptor)** or writes directly to the local Nagios command pipe (`nagios.cmd`). Nagios simply ingests and displays the state without scheduling checks.

#### Q2: What is the purpose of `dont_blame_nrpe` and what security risk does it pose?
`dont_blame_nrpe` in `/etc/nagios/nrpe.cfg` controls whether the NRPE daemon accepts command-line arguments (`$ARG1$`, `$ARG2$`) sent from the Nagios server.
- If enabled (`dont_blame_nrpe=1`): Attackers on the network who spoof the Nagios IP or compromise the Nagios master can inject malicious shell commands (`check_disk -p /; rm -rf /;`), achieving remote code execution (RCE) on all monitored servers!
- **Best Practice**: Set `dont_blame_nrpe=0` and hardcode all plugin arguments locally inside `nrpe.cfg`.

#### Q3: How does Nagios Flap Detection work?
Flapping occurs when a service rapidly switches states (e.g. OK $\leftrightarrow$ CRITICAL) due to intermittent network latency.
- Nagios maintains a historical rolling buffer of the last 21 check states.
- It calculates the percentage of state transitions. If transitions exceed the **high flap threshold** (default 30%), Nagios marks the service as flapping and suppresses notifications.
- When state transitions fall below the **low flap threshold** (default 5%), flapping is cleared and normal alerting resumes.

#### Q4: What is the difference between `notification_interval` and `check_interval`?
- **`check_interval`**: How often (in minutes) Nagios executes the check when the service is in a normal OK state.
- **`notification_interval`**: How often (in minutes) Nagios re-sends notification alerts (emails, SMS) to contacts while the service remains in an unacknowledged HARD non-OK state. Setting it to `0` sends only a single notification.

#### Q5: What is the purpose of Nagios Host Dependencies?
Host dependencies prevent "alert storms". If a top-of-rack network switch or WAN router goes down, all 50 servers behind that switch will fail their ping checks.
By defining a host dependency where the 50 servers depend on the switch:
- When the switch goes DOWN, Nagios marks the downstream servers as **UNREACHABLE** instead of DOWN and suppresses notifications for them, sending only one alert for the switch.

#### Q6: How does Nagios macro substitution work?
Nagios provides built-in macros expanded at runtime before plugin execution:
- `$HOSTADDRESS$`: The IP or FQDN of the target host.
- `$SERVICESTATE$`: Current state (OK, WARNING, CRITICAL, UNKNOWN).
- `$USER1$`: Path to the standard plugin directory (defined in `resource.cfg`, e.g. `/usr/lib/nagios/plugins`).
- `$ARG1$`, `$ARG2$`: Arguments passed to the command in service definitions.

#### Q7: What are Service Escalations in Nagios?
Service escalations alter notification routing based on incident duration:
- Notifications 1–3 go to the Level 1 On-Call Engineer.
- If the service remains in CRITICAL state at notification 4, the escalation rule routes notifications to the Level 2 Senior SRE Team.
- At notification 6, notifications escalate to the Engineering VP or Director.

#### Q8: What does the file `status.dat` do in Nagios?
`status.dat` is a plain text file written periodically (every few seconds) by the Nagios daemon. It contains the current operational state, last check time, next check time, and performance data of every host and service in the cluster. The Nagios web CGI interface reads `status.dat` to render UI dashboards without querying the daemon directly.

#### Q9: What happens when an engineer "Acknowledges" a problem in the Nagios UI?
Acknowledging a problem:
1. Stops future recurring notification alerts from being dispatched for that problem.
2. Annotates the service with the engineer's username and comment explaining the investigation.
3. Automatically resets as soon as the service recovers to the OK state.

#### Q10: How do you configure Scheduled Downtime in Nagios?
Scheduled downtime allows engineers to perform maintenance (kernel upgrades, reboots) without triggering false alerts:
- Can be set via the web UI or scripted by writing an external command to the `nagios.cmd` FIFO pipe.
- Notifications are suspended during the downtime window. If the service is still down after the window expires, alerting resumes.

#### Q11: What is the difference between Check Period and Notification Period?
- **`check_period`**: The time window during which Nagios actively checks the service (e.g. 24x7).
- **`notification_period`**: The time window during which Nagios is allowed to page contacts (e.g. `workhours` for non-critical dev systems, `24x7` for production).

#### Q12: How do you optimize Nagios Core when running over 10,000 service checks?
1. Enable **Large Installation Tweaks** (`use_large_installation_tweaks=1` in `nagios.cfg`).
2. Mount the check result spool directory (`check_result_path`) as a RAM disk (`tmpfs`) to eliminate slow physical disk I/O bottlenecks.
3. Distribute checks across multiple remote satellite instances using **Mod-Gearman** or **Nagios XI Distributed Nodes**.

#### Q13: What does exit code 3 mean in a custom Nagios plugin?
Exit code 3 indicates **UNKNOWN**. It should be used when the plugin itself encounters an operational failure that prevents it from evaluating the target resource (e.g. incorrect command-line flags passed to plugin, network connection timed out, target server returned unparseable output).

#### Q14: How does Nagios handle Event Handlers?
Event Handlers are custom scripts executed by Nagios whenever a host or service state changes (e.g. transitions from OK to CRITICAL or enters a SOFT state).
- Use case: An automated self-healing script that restarts an NGINX daemon or flushes a redis cache when a check fails before alerting human engineers.

#### Q15: Why are modern SRE teams transitioning from Nagios to Prometheus?
- Nagios is fundamentally **boolean/state-based** (is it up or down?) and relies on resource-heavy process forking for every check.
- Prometheus captures **high-resolution time-series metrics**, allowing teams to predict failures before they occur (e.g. predicting disk exhaustion in 4 hours using `predict_linear()`), calculate SLIs/SLOs, and observe dynamic ephemeral container environments where hosts exist for only minutes.
