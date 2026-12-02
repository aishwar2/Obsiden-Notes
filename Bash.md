---
title: "Enterprise Bash Scripting, Automation & Systems Engineering Master Guide"
tags:
  - devops
  - bash
  - scripting
  - linux
  - automation
  - shell
  - sysadmin
  - sre
date_created: 2026-11-02
status: complete
---

# Enterprise Bash Scripting, Automation & Systems Engineering Master Guide

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **Linux Engineering**: [[Linux]] | [[Harding Linux server]] | [[Linux Scenario Based Interview Questions and Answers]]
> - **Automation & Cloud**: [[Python]] | [[Ansible]] | [[Terraform]] | [[Docker]] | [[CKA]] | [[Jenkins]] | [[Ports]]

---

## 1. Visual Architecture & Bash Execution Mind Map

```mermaid
mindmap
  root((Enterprise Bash))
    Script Architecture & Robustness
      Strict Mode set -euo pipefail
      IFS Internal Field Separator
      Traps and Signal Handling EXIT ERR INT TERM
      Atomic File Locking flock
      Structured Logging Timestamp & Severity
    Expansion & Parameter Manipulation
      Default and Fallback Operators
      Substring Slicing and Length
      Prefix and Suffix Pattern Stripping
      Global Pattern Replacement
      Case Conversion Upper Lower
    Data Structures & Control Flow
      Indexed Arrays declare -a
      Associative Arrays Hash Maps declare -A
      for while until Loops
      getopts CLI Flag Parsing
      Functions Local Scope Return Codes
    Streams, I/O & Sockets
      Standard Streams 0 1 2
      Custom File Descriptors exec 3>&1
      Process Substitution <(cmd) and >(cmd)
      Heredocs and Herestrings
      Native TCP UDP Network Sockets /dev/tcp
    Text Processing Arsenal
      grep Extended PCRE and Context
      awk Records Fields Patterns and Math
      sed Stream Editing Address Ranges
      jq JSON Parsing and Mutation
      cut tr sort uniq xargs
    Production Automation Scenarios
      Log Archival and Rotation
      Database Backup with S3 Upload
      Healthcheck and Auto-Restart Daemon
      SSL TLS Certificate Expiration Monitor
      Docker Container Resource Pruning
      Slack and Teams Incident Webhooks
```

---

## 2. Shell Execution Internals & Subshell Mechanics

Understanding how Bash executes commands is essential for writing performant, bug-free automation.

```mermaid
graph TD
    Parent[Parent Bash Process: PID 1000] --> Fork{Execution Type}
    
    Fork -->|Built-in Command: cd, echo, read, export| Internal[Executed In-Process: Fast, Mutates Parent State]
    Fork -->|External Binary: /usr/bin/find, /usr/bin/curl| Execve[fork + execve: Spawns Child PID 1001]
    Fork -->|Pipeline: cmd1 | cmd2| SubshellPipe[Spawns Subshell for Each Element: Variables Lost on Exit]
    Fork -->|Process Substitution: <(cmd)| NamedPipe[Allocates Anonymous Pipe /dev/fd/63]
    Fork -->|Command Substitution: $(cmd)| SubshellCapture[Spawns Child Subshell: Captures Output Buffer]
```

### Subshell Pitfalls and Variable Persistence
A very common bug in Bash scripts is attempting to set a variable inside a `while` loop that reads from a pipeline:

```bash
# ❌ BUG: Variable count is modified inside a subshell spawned by the pipe!
count=0
cat /etc/passwd | while read -r line; do
    ((count++))
done
echo "Total users: $count" # Output is still 0!

# ✅ CORRECT: Use Process Substitution or Here-String (Runs loop in current shell)
count=0
while read -r line; do
    ((count++))
done < /etc/passwd
echo "Total users: $count" # Output reflects actual line count!
```

---

## 3. Production Script Boilerplate: "Strict Mode" & Signal Trapping

Never write enterprise automation without **Strict Mode**. By default, Bash continues executing even when commands fail, allows uninitialized variables (causing disastrous typos like `rm -rf /var/cache/${USER_DIR}/` when `USER_DIR` is empty), and ignores failures within pipelines.

```bash
#!/usr/bin/env bash
# ==============================================================================
# Script: enterprise_boilerplate.sh
# Purpose: Production-grade bash template with strict mode, logging, & traps
# ==============================================================================

# 1. Strict Mode
set -euo pipefail
IFS=$'\n\t'

# 2. Immutable Environment & Paths
readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly SCRIPT_NAME="$(basename "${BASH_SOURCE[0]}")"
readonly LOCK_FILE="/tmp/${SCRIPT_NAME}.lock"
readonly LOG_FILE="/var/log/${SCRIPT_NAME%.sh}.log"

# 3. Structured Logging Function (Logs to stdout and file with timestamp)
log() {
    local level="${1:-INFO}"
    shift
    local timestamp
    timestamp="$(date '+%Y-%m-%d %H:%M:%S')"
    local message="$*"
    printf "[%s] [%-7s] %s\n" "${timestamp}" "${level}" "${message}" | tee -a "${LOG_FILE}" >&2
}

# 4. Global Cleanup and Signal Handler
cleanup() {
    local exit_code=$?
    log "INFO" "Executing cleanup handler (Exit Code: ${exit_code})..."
    
    # Release file lock if held
    if [[ -n "${LOCK_FD:-}" ]]; then
        flock -u "${LOCK_FD}" 2>/dev/null || true
        eval "exec ${LOCK_FD}>&-"
    fi
    rm -f "${LOCK_FILE}"

    if [[ ${exit_code} -ne 0 ]]; then
        log "ERROR" "Script failed unexpectedly at line $(caller | awk '{print $1}')!"
    else
        log "INFO" "Script execution completed successfully."
    fi
    exit "${exit_code}"
}

# Trap unexpected errors, user interrupts, and normal termination
trap cleanup EXIT ERR INT TERM

# 5. Mutex Lock using File Descriptors (Prevents overlapping cron runs)
acquire_lock() {
    exec {LOCK_FD}>"${LOCK_FILE}"
    if ! flock -n "${LOCK_FD}"; then
        log "WARN" "Another instance of ${SCRIPT_NAME} is actively running. Exiting."
        exit 0
    fi
}

acquire_lock

# ==============================================================================
# Main Business Logic
# ==============================================================================
log "INFO" "Starting automation workflow..."
```

---

## 4. Parameter Expansion Deep Dive & Cheatsheet

Bash parameter expansions execute entirely in memory inside the shell process, avoiding expensive subshell forks:

| Syntax | Description | Example Input | Result |
|:---|:---|:---|:---|
| `${VAR:-default}` | If `VAR` is unset/null, return `default`. Does NOT assign. | `ENV=""`; `${ENV:-prod}` | `prod` |
| `${VAR:=default}` | If `VAR` is unset/null, assign and return `default`. | `unset PORT`; `${PORT:=8080}` | `PORT` is now `8080` |
| `${VAR:?error}` | If `VAR` is unset/null, print `error` and abort script immediately. | `${DB_PASS:?Password required}` | Script exits code 1 |
| `${VAR:+alternate}` | If `VAR` is set and not null, return `alternate`; else null. | `DEBUG=1`; `${DEBUG:+"--verbose"}` | `--verbose` |
| `${#VAR}` | Returns character length of `VAR`. | `PASS="secret123"`; `${#PASS}` | `9` |
| `${VAR:offset:len}`| Substring extraction starting at `offset` for `len` characters. | `STR="2026-11-03"`; `${STR:0:4}` | `2026` |
| `${VAR#pattern}` | Delete shortest match of `pattern` from the beginning. | `FILE="archive_2026.tar.gz"`; `${FILE#*_}` | `2026.tar.gz` |
| `${VAR##pattern}` | Delete longest match of `pattern` from the beginning. | `PATH="/var/log/nginx/access.log"`; `${PATH##*/}`| `access.log` (basename) |
| `${VAR%pattern}` | Delete shortest match of `pattern` from the end. | `FILE="backup.tar.gz"`; `${FILE%.*}` | `backup.tar` |
| `${VAR%%pattern}` | Delete longest match of `pattern` from the end. | `FILE="backup.tar.gz"`; `${FILE%%.*}` | `backup` |
| `${VAR/find/replace}`| Replace first occurrence of `find` with `replace`. | `URL="http://api"`; `${URL/http/https}` | `https://api` |
| `${VAR//find/replace}`| Replace all occurrences of `find` with `replace`. | `IPS="1.1,2.2,3.3"`; `${IPS//,/ }` | `1.1 2.2 3.3` |
| `${VAR^^}` / `${VAR,,}`| Convert entire string to UPPERCASE / lowercase. | `ENV="staging"`; `${ENV^^}` | `STAGING` |
| `${VAR^}` / `${VAR,}` | Capitalize / lowercase first letter only. | `USER="alice"`; `${USER^}` | `Alice` |

---

## 5. Advanced Data Structures: Arrays & Associative Maps

### Indexed Arrays
```bash
# Declaration
declare -a SERVERS=("web-01" "web-02" "db-01" "db-02")

# Append element
SERVERS+=("cache-01")

# Accessing elements
echo "First: ${SERVERS[0]}"
echo "All elements: ${SERVERS[@]}"
echo "Total count: ${#SERVERS[@]}"
echo "All indices: ${!SERVERS[@]}"

# Slicing array (${ARRAY[@]:offset:length})
echo "Web tier only: ${SERVERS[@]:0:2}"

# Iterating over elements
for host in "${SERVERS[@]}"; do
    echo "Deploying update to: ${host}"
done
```

### Associative Arrays (Hash Maps / Dictionaries)
Requires `declare -A` in Bash 4+:

```bash
declare -A PORT_MAP=(
    ["http"]="80"
    ["https"]="443"
    ["ssh"]="22"
    ["postgres"]="5432"
    ["redis"]="6379"
)

# Insert/Update entry
PORT_MAP["mysql"]="3306"

# Check if key exists
if [[ -v PORT_MAP["postgres"] ]]; then
    echo "PostgreSQL port is defined: ${PORT_MAP["postgres"]}"
fi

# Iterate over Keys and Values
for service in "${!PORT_MAP[@]}"; do
    printf "Service: %-10s Port: %s\n" "${service}" "${PORT_MAP[${service}]}"
done
```

---

## 6. CLI Argument Parsing with `getopts`

Never parse script flags manually with shifts unless necessary. `getopts` handles short flags, arguments, and validation cleanly:

```bash
#!/usr/bin/env bash
set -euo pipefail

usage() {
    cat <<EOF
Usage: $(basename "$0") [OPTIONS]

Options:
  -e <env>      Target environment (dev, staging, prod) [Required]
  -r <region>   AWS Region (default: us-east-1)
  -t <tag>      Image build tag [Required]
  -v            Enable verbose output
  -h            Display this help message
EOF
    exit 1
}

ENVIRONMENT=""
AWS_REGION="us-east-1"
IMAGE_TAG=""
VERBOSE=false

while getopts ":e:r:t:vh" opt; do
    case "${opt}" in
        e) ENVIRONMENT="${OPTARG}" ;;
        r) AWS_REGION="${OPTARG}" ;;
        t) IMAGE_TAG="${OPTARG}" ;;
        v) VERBOSE=true ;;
        h) usage ;;
        :) echo "Error: Option -${OPTARG} requires an argument." >&2; usage ;;
        \?) echo "Error: Invalid option -${OPTARG}." >&2; usage ;;
    esac
done
shift $((OPTIND - 1))

# Validation
[[ -z "${ENVIRONMENT}" || -z "${IMAGE_TAG}" ]] && { echo "Error: Missing required flags." >&2; usage; }

echo "Deploying image tag '${IMAGE_TAG}' to '${ENVIRONMENT}' in region '${AWS_REGION}' (Verbose=${VERBOSE})"
```

---

## 7. Enterprise Text Processing: `awk`, `sed`, `grep`, and `jq`

### 1. `awk` Command Power Recipes
`awk` processes records (lines) divided into fields (`$1`, `$2`, etc.) separated by `FS`:

```bash
# 1. Print Client IP ($1) and HTTP Status ($9) from NGINX access log
awk '{print $1, $9}' /var/log/nginx/access.log

# 2. Count HTTP status codes frequency
awk '{status[$9]++} END {for (c in status) print c, status[c]}' /var/log/nginx/access.log | sort -k2 -nr

# 3. Calculate total RAM consumed by all processes matching 'java' (in MB)
ps aux | awk '/[j]ava/ {sum += $6} END {printf "Total Java Resident RAM: %.2f MB\n", sum/1024}'

# 4. Print lines where column 5 (disk % used) exceeds 80% from df -h
df -h | awk 'NR>1 {gsub("%","",$5); if ($5 > 80) print $6, $5"%"}'

# 5. Extract lines between two boundary patterns
awk '/BEGIN CERTIFICATE/,/END CERTIFICATE/' /etc/ssl/certs/bundle.crt
```

### 2. `sed` Stream Editing Recipes
```bash
# 1. In-place regex substitution with backup
sed -i.bak 's/SELINUX=enforcing/SELINUX=permissive/g' /etc/selinux/config

# 2. Delete empty lines and comment lines (starting with # or ;)
sed -i '/^[[:space:]]*[#;]/d; /^[[:space:]]*$/d' /etc/nginx/nginx.conf

# 3. Insert a line before a matching pattern
sed -i '/server_name example.com;/i \    # Managed by DevOps Automation' /etc/nginx/conf.d/app.conf

# 4. Append a line after a matching pattern
sed -i '/proxy_pass http:\/\/backend;/a \        proxy_set_header X-Forwarded-Proto https;' /etc/nginx/conf.d/app.conf

# 5. Replace text only within a specific line range (lines 10 to 25)
sed -i '10,25s/DEBUG = False/DEBUG = True/' settings.py
```

### 3. `jq` JSON Parsing Arsenal
DevOps scripts frequently interact with REST APIs (AWS, GitHub, Kubernetes, Docker):

```bash
# 1. Pretty print and filter keys
curl -s https://api.github.com/repos/kubernetes/kubernetes | jq '{name: .name, stars: .stargazers_count, forks: .forks_count}'

# 2. Extract values from an array of objects
curl -s http://consul.internal:8500/v1/catalog/nodes | jq -r '.[].Node'

# 3. Filter JSON objects based on condition (e.g. instances in 'running' state)
aws ec2 describe-instances | jq -r '.Reservations[].Instances[] | select(.State.Name=="running") | [.InstanceId, .PrivateIpAddress, (.Tags[]? | select(.Key=="Name").Value)] | @tsv'

# 4. Mutate JSON payload on the fly
cat config.json | jq '.database.port = 5432 | .database.ssl = true' > config.updated.json
```

---

## 8. 10 Production DevOps Automation Scripts

### Script 1: Native TCP Socket Reachability & Port Scanner (Zero Dependencies)
Tests network connectivity without needing `nc`, `nmap`, or `telnet` installed:

```bash
#!/usr/bin/env bash
# Usage: ./check_port.sh <host> <port> [timeout_seconds]
set -euo pipefail

TARGET_HOST="${1:?Target host argument required}"
TARGET_PORT="${2:?Target port argument required}"
TIMEOUT="${3:-3}"

if timeout "${TIMEOUT}" bash -c "</dev/tcp/${TARGET_HOST}/${TARGET_PORT}" 2>/dev/null; then
    printf "[✓] TCP Port %s on %s is OPEN and accepting connections.\n" "${TARGET_PORT}" "${TARGET_HOST}"
    exit 0
else
    printf "[✗] TCP Port %s on %s is CLOSED or UNREACHABLE (Timeout: %ss).\n" "${TARGET_PORT}" "${TARGET_HOST}" "${TIMEOUT}"
    exit 1
fi
```

---

### Script 2: Automated Production MySQL/PostgreSQL Backup to S3 with Retention

```bash
#!/usr/bin/env bash
# ==============================================================================
# Script: automated_db_backup.sh
# Purpose: Dumps PostgreSQL/MySQL databases, compresses, encrypts, and pushes to S3
# ==============================================================================
set -euo pipefail

readonly TIMESTAMP="$(date +'%Y%m%d_%H%M%S')"
readonly BACKUP_DIR="/var/backups/databases"
readonly S3_BUCKET="s3://enterprise-db-backups-vault/postgresql"
readonly RETENTION_DAYS=7
readonly DB_NAME="${DB_NAME:-production_app}"
readonly DB_USER="${DB_USER:-postgres}"
readonly DB_HOST="${DB_HOST:-127.0.0.1}"
readonly DB_PORT="${DB_PORT:-5432}"
readonly DUMP_FILE="${BACKUP_DIR}/${DB_NAME}_${TIMESTAMP}.sql.gz"

mkdir -p "${BACKUP_DIR}"

log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*"; }

log "Starting database dump for: ${DB_NAME} on ${DB_HOST}:${DB_PORT}..."

# Export PGPASSWORD securely or use ~/.pgpass
export PGPASSWORD="${DB_PASSWORD:?DB_PASSWORD variable not set}"

# Stream dump directly into gzip compression
pg_dump -h "${DB_HOST}" -p "${DB_PORT}" -U "${DB_USER}" -d "${DB_NAME}" -F p | gzip -9 > "${DUMP_FILE}"

log "Database dumped successfully. File size: $(du -h "${DUMP_FILE}" | cut -f1)"

# Upload to S3 with AES256 Server-Side Encryption
log "Uploading ${DUMP_FILE} to ${S3_BUCKET}..."
aws s3 cp "${DUMP_FILE}" "${S3_BUCKET}/$(basename "${DUMP_FILE}")" --sse AES256

log "Purging local backups older than ${RETENTION_DAYS} days..."
find "${BACKUP_DIR}" -name "${DB_NAME}_*.sql.gz" -type f -mtime +"${RETENTION_DAYS}" -delete

log "Database backup process completed."
```

---

### Script 3: Intelligent Filesystem Disk Space Monitor & Cleanup Handler

```bash
#!/usr/bin/env bash
# ==============================================================================
# Script: disk_monitor_cleanup.sh
# Purpose: Alerts when disk threshold is breached and executes safe cleanup
# ==============================================================================
set -euo pipefail

THRESHOLD_PERCENT=85
ALERT_EMAIL="devops-oncall@enterprise.com"

# Check root and data partitions
df -Ph | awk 'NR>1 {print $1, $5, $6}' | while read -r partition percent mountpoint; do
    usage="${percent%\%}"
    if [[ "${usage}" -ge "${THRESHOLD_PERCENT}" ]]; then
        echo "[ALERT] Partition ${partition} mounted on ${mountpoint} is at ${usage}% capacity!"
        
        # Action 1: Vacuum systemd journal logs older than 3 days
        if [[ "${mountpoint}" == "/" || "${mountpoint}" == "/var" ]]; then
            echo "[CLEANUP] Vacuuming journalctl logs..."
            journalctl --vacuum-time=3d || true
        fi
        
        # Action 2: Purge rotated logs older than 14 days in /var/log
        echo "[CLEANUP] Deleting compressed logs older than 14 days..."
        find /var/log -type f \( -name "*.gz" -o -name "*.1" -o -name "*.old" \) -mtime +14 -delete || true
        
        # Action 3: Purge apt/yum package caches
        if command -v apt-get &>/dev/null; then
            apt-get clean || true
        elif command -v yum &>/dev/null; then
            yum clean all || true
        fi
    fi
done
```

---

### Script 4: SSL/TLS Certificate Expiration Sentinel

```bash
#!/usr/bin/env bash
# ==============================================================================
# Script: check_ssl_expiry.sh
# Purpose: Scans domains or endpoints and warns if certificate expires in < 30 days
# ==============================================================================
set -euo pipefail

DOMAINS=("api.enterprise.com" "auth.enterprise.com" "app.enterprise.com")
WARNING_DAYS=30

for domain in "${DOMAINS[@]}"; do
    # Fetch certificate expiration date via OpenSSL s_client
    expiry_date_str=$(echo | openssl s_client -servername "${domain}" -connect "${domain}:443" 2>/dev/null | openssl x509 -noout -enddate | cut -d= -f2)
    
    if [[ -z "${expiry_date_str}" ]]; then
        echo "[CRITICAL] Unable to fetch certificate for ${domain}!"
        continue
    fi
    
    # Calculate days remaining
    expiry_epoch=$(date -d "${expiry_date_str}" +%s)
    current_epoch=$(date +%s)
    days_left=$(( (expiry_epoch - current_epoch) / 86400 ))
    
    if [[ "${days_left}" -le "${WARNING_DAYS}" ]]; then
        printf "[WARNING] Certificate for %-25s EXPIRES in %2d days! (Expiry: %s)\n" "${domain}" "${days_left}" "${expiry_date_str}"
    else
        printf "[OK]      Certificate for %-25s is valid for %2d days.\n" "${domain}" "${days_left}"
    fi
done
```

---

### Script 5: Process Healthcheck & Auto-Healer Daemon

```bash
#!/usr/bin/env bash
# ==============================================================================
# Script: process_watchdog.sh
# Purpose: Monitors critical system service; restarts and logs if unhealhy
# ==============================================================================
set -euo pipefail

SERVICE_NAME="${1:-nginx}"
CHECK_URL="${2:-http://127.0.0.1/healthz}"
MAX_RETRY=3

is_service_active() {
    systemctl is-active --quiet "${SERVICE_NAME}"
}

is_endpoint_responding() {
    curl -s --max-time 5 -o /dev/null -w "%{http_code}" "${CHECK_URL}" | grep -q "^2"
}

if ! is_service_active || ! is_endpoint_responding; then
    echo "[$(date)] ${SERVICE_NAME} failed health checks! Attempting remediation..."
    
    systemctl restart "${SERVICE_NAME}"
    sleep 3
    
    if is_service_active && is_endpoint_responding; then
        echo "[$(date)] Successfully recovered ${SERVICE_NAME}."
    else
        echo "[$(date)] CRITICAL: Restart failed to recover ${SERVICE_NAME}. Alerting on-call!"
        # Insert Slack/PagerDuty notification webhook call here
        exit 1
    fi
fi
```

---

### Script 6: Multi-Core Parallel Task Runner with `xargs` & Background Workers

```bash
#!/usr/bin/env bash
# ==============================================================================
# Script: parallel_worker.sh
# Purpose: Processes 1,000 files across 8 parallel worker threads using xargs
# ==============================================================================
set -euo pipefail

WORK_DIR="/data/unprocessed_logs"
PARALLEL_JOBS=8

process_file() {
    local file="$1"
    echo "Processing ${file} on PID $$..."
    gzip -9 "${file}"
}

export -f process_file

# Find files and pipe through xargs with concurrency control
find "${WORK_DIR}" -type f -name "*.log" -print0 | xargs -0 -n 1 -P "${PARALLEL_JOBS}" -I {} bash -c 'process_file "$@"' _ {}

echo "All files compressed successfully."
```

---

### Script 7: Automated Docker Hygiene & Cleanup Script

```bash
#!/usr/bin/env bash
# ==============================================================================
# Script: docker_prune.sh
# Purpose: Cleans dangling images, stopped containers, and orphan volumes safely
# ==============================================================================
set -euo pipefail

log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*"; }

log "Inspecting Docker disk usage before cleanup..."
docker system df

log "Removing exited containers older than 24 hours..."
docker container prune -f --filter "until=24h"

log "Removing dangling images without tags..."
docker image prune -f

log "Removing orphan volumes not connected to active containers..."
docker volume prune -f

log "Removing unused build cache older than 7 days..."
docker builder prune -f --filter "until=168h"

log "Docker disk usage after cleanup:"
docker system df
```

---

### Script 8: Slack / Microsoft Teams Webhook Incident Dispatcher

```bash
#!/usr/bin/env bash
# Usage: ./notify_slack.sh "Production DB Memory High" "CRITICAL"
set -euo pipefail

WEBHOOK_URL="${SLACK_WEBHOOK_URL:-https://hooks.slack.com/services/<TEAM_ID>/<BOT_ID>/<TOKEN>}"
MESSAGE="${1:?Message parameter required}"
SEVERITY="${2:-INFO}"
HOSTNAME="$(hostname -f)"
IP_ADDR="$(hostname -I | awk '{print $1}')"

COLOR="#36A64F" # Green for INFO
[[ "${SEVERITY}" == "WARNING" ]] && COLOR="#ECB22E" # Yellow
[[ "${SEVERITY}" == "CRITICAL" ]] && COLOR="#E01E5A" # Red

PAYLOAD=$(cat <<EOF
{
  "attachments": [
    {
      "color": "${COLOR}",
      "title": "${SEVERITY}: Alert from ${HOSTNAME} (${IP_ADDR})",
      "text": "${MESSAGE}",
      "fields": [
        { "title": "Environment", "value": "Production", "short": true },
        { "title": "Timestamp", "value": "$(date -u '+%Y-%m-%d %H:%M:%S UTC')", "short": true }
      ],
      "footer": "DevOps SRE Watchdog"
    }
  ]
}
EOF
)

curl -s -X POST -H 'Content-type: application/json' --data "${PAYLOAD}" "${WEBHOOK_URL}" > /dev/null
echo "Alert successfully delivered to incident channel."
```

---

### Script 9: Real-time Host Performance & Metrics Snapshot Reporter

```bash
#!/usr/bin/env bash
# Generates structured diagnostic snapshot for incident investigations
set -euo pipefail

OUT_FILE="/tmp/system_diagnostics_$(date +%Y%m%d_%H%M%S).txt"

{
    echo "========================================================================"
    echo "SYSTEM DIAGNOSTIC REPORT: $(hostname) - $(date)"
    echo "========================================================================"
    echo "--- 1. UPTIME & LOAD AVERAGE ---"
    uptime
    echo ""
    echo "--- 2. CPU UTILIZATION (% idle / % iowait) ---"
    mpstat 1 3 | tail -n 4
    echo ""
    echo "--- 3. MEMORY UTILIZATION ---"
    free -h
    echo ""
    echo "--- 4. TOP 5 CPU CONSUMING PROCESSES ---"
    ps -eo pid,user,%cpu,%mem,comm --sort=-%cpu | head -n 6
    echo ""
    echo "--- 5. TOP 5 MEMORY CONSUMING PROCESSES ---"
    ps -eo pid,user,%cpu,%mem,comm --sort=-%mem | head -n 6
    echo ""
    echo "--- 6. DISK I/O SATURATION ---"
    iostat -xz 1 2 | tail -n 10
    echo ""
    echo "--- 7. NETWORK SOCKET STATES ---"
    ss -s
    echo ""
    echo "--- 8. RECENT KERNEL ERRORS ---"
    dmesg -T --level=err,crit,alert,emerg | tail -n 15
} > "${OUT_FILE}"

echo "Diagnostic report generated at: ${OUT_FILE}"
```

---

### Script 10: Dynamic Rolling Configuration Rollout via SSH

```bash
#!/usr/bin/env bash
# Deploys configuration updates across cluster hosts with pause and rollback
set -euo pipefail

TARGET_NODES=("node-01.corp" "node-02.corp" "node-03.corp")
CONFIG_SRC="/opt/configs/app.conf"
REMOTE_DEST="/etc/app/app.conf"
SSH_USER="deploy"

deploy_node() {
    local host="$1"
    echo ">>> Deploying to host: ${host}..."
    
    # 1. Backup existing config
    ssh "${SSH_USER}@${host}" "sudo cp ${REMOTE_DEST} ${REMOTE_DEST}.bak"
    
    # 2. Copy new config
    scp "${CONFIG_SRC}" "${SSH_USER}@${host}:/tmp/app.conf.tmp"
    ssh "${SSH_USER}@${host}" "sudo mv /tmp/app.conf.tmp ${REMOTE_DEST} && sudo systemctl reload app"
    
    # 3. Health check
    if ! ssh "${SSH_USER}@${host}" "curl -s -f http://localhost:8080/health > /dev/null"; then
        echo "[CRITICAL] Healthcheck failed on ${host}! Rolling back immediately..."
        ssh "${SSH_USER}@${host}" "sudo cp ${REMOTE_DEST}.bak ${REMOTE_DEST} && sudo systemctl reload app"
        exit 1
    fi
    echo "[OK] Host ${host} updated and verified healthy."
}

for node in "${TARGET_NODES[@]}"; do
    deploy_node "${node}"
    echo "Waiting 10 seconds before proceeding to next cluster node..."
    sleep 10
done

echo "Cluster rolling update completed successfully."
```

---

## 9. 15 Senior DevOps Bash Interview Questions & Deep Answers

#### Q1: What is the exact difference between `set -e`, `set -u`, `set -o pipefail`, and `set -x`?
- `set -e` (`errexit`): Causes Bash to exit immediately if any simple command fails (returns non-zero), unless the command is part of an `if`, `while`, or `until` test, or followed by `||`.
- `set -u` (`nounset`): Treats unset variables and parameters as errors when performing parameter expansion. If an unset variable is evaluated, Bash prints an error to stderr and terminates immediately.
- `set -o pipefail`: By default, the return code of a pipeline (`cmd1 | cmd2 | cmd3`) is strictly the exit status of the *last* command (`cmd3`). With `pipefail` enabled, the pipeline return code is the exit code of the rightmost command that exited with a non-zero status, ensuring pipeline errors are caught.
- `set -x` (`xtrace`): Prints each command and its expanded arguments to stderr preceded by `+` before executing it. Used for debugging.

#### Q2: What is the difference between `[[ ... ]]` and `[ ... ]`?
- `[`: An alias for the POSIX standard `test` external command (or shell built-in). It requires quoting variables to prevent word splitting and globbing errors (e.g. `[ -z "$VAR" ]`), does not support modern logical operators `&&` and `||` (requires `-a` and `-o`), and cannot perform regex matching.
- `[[`: A native **Bash keyword**. It treats the contents inside as an expression where word splitting and pathname expansion are disabled (so `[[ $VAR == "test" ]]` is safe unquoted), natively supports `=~` for Perl/POSIX regex matching, and supports `&&` and `||`.

#### Q3: How do you read a file line-by-line safely in Bash without dropping the last line or trimming whitespace?
```bash
while IFS= read -r line || [[ -n "$line" ]]; do
    echo "Processing line: $line"
done < file.txt
```
- `IFS=`: Clears the Internal Field Separator so leading/trailing spaces and tabs are preserved.
- `-r`: Prevents backslash escapes from being interpreted.
- `|| [[ -n "$line" ]]`: Ensures the last line of the file is processed even if it does not terminate with a newline (`\n`).

#### Q4: What is process substitution `<(command)` and how does it differ from a standard pipe `|`?
A pipeline `cmd1 | cmd2` connects stdout of `cmd1` to stdin of `cmd2` via an anonymous pipe, running both in subshells.
Process substitution `<(cmd1)` runs `cmd1` asynchronously, connects its output to a named pipe (FIFO) or `/dev/fd/XX`, and passes that file descriptor path as a filename argument to the command. It enables passing multiple command outputs to a single command that expects files:
```bash
diff -u <(sort list1.txt) <(sort list2.txt)
```

#### Q5: How do file descriptors work in Bash? How do you redirect both stdout and stderr?
Bash uses file descriptors: `0` (stdin), `1` (stdout), `2` (stderr).
- Redirect stdout to file: `cmd > file.log` (implicit `1>`)
- Redirect stderr to file: `cmd 2> err.log`
- Redirect stderr to stdout: `cmd > file.log 2>&1`
- Modern Bash shorthand for both: `cmd &> file.log`
- Custom file descriptor: `exec 3> custom.log; echo "data" >&3; exec 3>&-`

#### Q6: Explain the difference between `$*` and `$@` when quoted.
- `"$*"`: Expands all positional parameters into a single string separated by the first character of `IFS` (default space): `"$1 $2 $3"`.
- `"$@"`: Expands all positional parameters into separate quoted arguments: `"$1" "$2" "$3"`. This preserves argument boundaries when arguments contain whitespace. Always use `"$@"` when passing arguments to sub-commands.

#### Q7: How does `trap` work and why is `trap cleanup EXIT` preferred over trapping individual signals?
The `EXIT` pseudo-signal fires whenever the shell script exits for *any* reason—whether it finishes normally, aborts due to `set -e`, calls `exit`, or receives a terminating signal that is also caught. By defining `trap cleanup EXIT`, you guarantee cleanup logic runs in all scenarios without writing duplicate handlers for `SIGINT` (Ctrl+C) and `SIGTERM`.

#### Q8: What is `flock` and how does it prevent race conditions in cron jobs?
`flock` manages Linux advisory file locks using the `flock(2)` system call. When integrated with file descriptors (`exec 200>/var/lock/myjob.lock; flock -n 200 || exit 0`), it atomically checks and acquires an exclusive lock. If a previous cron invocation is still processing, subsequent executions immediately exit rather than creating concurrent resource contention or database corruption.

#### Q9: How can you write a Bash script that interacts directly with a network socket without installing `netcat`?
Bash includes built-in support for `/dev/tcp/HOST/PORT` and `/dev/udp/HOST/PORT`.
```bash
# Send HTTP GET request via native bash socket
exec 3<>/dev/tcp/httpbin.org/80
echo -e "GET /ip HTTP/1.1\r\nHost: httpbin.org\r\nConnection: close\r\n\r\n" >&3
cat <&3
exec 3>&-
```

#### Q10: How do you debug a specific section of a Bash script without enabling debugging globally?
Wrap the specific section with `set -x` and `set +x`:
```bash
set -x # Enable command execution trace
risky_calculation_or_expansion
set +x # Disable trace
```

#### Q11: What is the difference between `export VAR=val` and `VAR=val cmd`?
- `export VAR=val`: Sets `VAR` in the current shell environment, making it available to all subsequent child processes spawned by that shell.
- `VAR=val cmd`: Temporarily sets `VAR` only in the environment of the single command `cmd`. The variable does not persist in the parent shell or affect subsequent commands.

#### Q12: How do you handle arithmetic in Bash? Does it support floating-point numbers?
Bash supports integer arithmetic via `$(( expression ))`:
```bash
result=$(( (val1 * 10) + val2 ))
```
Bash does NOT natively support floating-point arithmetic. For floating-point operations, pipe to `bc` or `awk`:
```bash
ratio=$(echo "scale=2; 355 / 113" | bc)
```

#### Q13: How do you prevent a script from hanging forever when executing an external network call?
Wrap the command in Linux `timeout`:
```bash
timeout 15s curl -fSs https://remote-api.internal/data || {
    echo "API request timed out after 15 seconds!" >&2
}
```

#### Q14: What is the difference between `exec cmd` and running `cmd` directly?
Running `cmd` directly causes Bash to `fork()` a child process and wait for it.
Running `exec cmd` replaces the current Bash process in memory with `cmd` (retaining the same PID). No child process is created, and the shell never returns; once `cmd` terminates, the process terminates. This is standard in Docker entrypoint scripts to ensure PID 1 receives OS signals directly.

#### Q15: How do you benchmark execution time of commands inside a script?
Use `$SECONDS` (an internal Bash counter that increments once per second) or nanosecond timestamps via `date +%s%N`:
```bash
start=$(date +%s%N)
# ... long running task ...
end=$(date +%s%N)
elapsed_ms=$(( (end - start) / 1000000 ))
echo "Execution time: ${elapsed_ms} ms"
```
