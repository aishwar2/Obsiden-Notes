---
title: "Python for DevOps, Cloud Automation & Site Reliability Engineering Master Guide"
tags:
  - devops
  - python
  - automation
  - cloud
  - boto3
  - sre
  - scripting
  - kubernetes
  - docker
date_created: 2026-11-02
status: complete
---

# Python for DevOps, Cloud Automation & SRE Master Guide

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **Linux & Scripting**: [[Linux]] | [[Bash]] | [[Harding Linux server]]
> - **Cloud & Containers**: [[AWS]] | [[AWS CLI]] | [[Docker]] | [[CKA]] | [[Terraform]] | [[Ansible]] | [[Ports]]

---

## 1. Visual Architecture & Python DevOps Ecosystem Mind Map

```mermaid
mindmap
  root((Python in DevOps))
    System & Process Engineering
      subprocess.run Check Timeout Text
      pathlib.Path Path Traversal and Mutations
      os and sys Environment Variables
      shutil Copying and Archiving Trees
    Networking & API Automation
      requests Session Connection Pooling
      urllib3 & Tenacity Exponential Backoff Retries
      socket Low-Level Socket Reachability
      paramiko Multi-host SSH & SFTP Execution
    Cloud SDKs & Orchestration
      boto3 AWS Cloud API
      kubernetes-client Pods Deployments CRDs
      docker-py Container Lifecycle & Stats
    Concurrency & Scalability
      GIL Global Interpreter Lock Internals
      ThreadPoolExecutor I/O Bound Cloud API Queries
      ProcessPoolExecutor CPU Bound Log Parsing
      asyncio High-Concurrency Event Loops
    Data Formats & Configs
      json Native Serialization
      pyyaml YAML Parsing & Dumps
      csv & pandas Metric Aggregation
    CLI & Observability
      argparse Subcommands & Type Validation
      logging Structured JSON Formatting
      Rich & Click Interactive CLI Dashboards
```

---

## 2. Python Environment Architecture, Packaging & Virtualenvs

In production automation, scripts should never execute using the system's global Python environment (`/usr/bin/python3`) without isolation. Polluting system Python can break Linux system packages (`apt`, `dnf`, `yum`).

```mermaid
graph TD
    SystemPython["Linux System Python (/usr/bin/python3)<br>Manages OS packages (cloud-init, firewall, systemd)"]
    
    subgraph Isolated_Environments ["Isolated Production Environments"]
        Venv1["/opt/devops-tools/venv<br>Dependencies: boto3, botocore, requests"]
        Venv2["/opt/k8s-operator/venv<br>Dependencies: kubernetes, pyyaml, pydantic"]
    end
    
    SystemPython -->|python3 -m venv /opt/devops-tools/venv| Venv1
    SystemPython -->|python3 -m venv /opt/k8s-operator/venv| Venv2
```

### Standardizing Production Virtual Environments

```bash
# 1. Create a reproducible virtual environment
python3 -m venv /opt/automation-venv

# 2. Upgrade core packaging tools
/opt/automation-venv/bin/pip install --upgrade pip setuptools wheel

# 3. Install pinned dependencies
/opt/automation-venv/bin/pip install -r requirements.txt

# 4. Standard Python Shebang in Automation Scripts
# Point directly to the virtual environment's Python interpreter:
#!/opt/automation-venv/bin/python3
```

---

## 3. Robust Process Execution with `subprocess.run`

Legacy patterns like `os.system()` or `commands.getoutput()` are vulnerable to shell injection attacks and lack proper error-checking. The standard for executing OS binaries in Python is `subprocess.run`:

```python
import subprocess
import logging
from typing import List

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def execute_command(cmd: List[str], timeout: int = 30) -> str:
    """
    Executes an OS command without spawning an unquoted shell.
    Prevents shell injection vulnerabilities and enforces timeouts.
    """
    try:
        logging.info(f"Executing: {' '.join(cmd)}")
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True,      # Raises CalledProcessError on non-zero exit
            timeout=timeout  # Prevents hung child processes
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as exc:
        logging.error(f"Command '{' '.join(cmd)}' failed with exit code {exc.returncode}!")
        logging.error(f"Stderr: {exc.stderr.strip()}")
        raise
    except subprocess.TimeoutExpired:
        logging.error(f"Command timed out after {timeout} seconds!")
        raise
```

---

## 4. Modern Path Operations with `pathlib`

Prefer `pathlib.Path` over `os.path`. `Path` objects provide intuitive, object-oriented filesystem operations:

```python
from pathlib import Path
import shutil

log_dir = Path("/var/log/application")

# Traverse and filter files recursively
for log_file in log_dir.glob("**/*.log"):
    if log_file.is_file() and log_file.stat().st_size > (100 * 1024 * 1024):  # > 100 MB
        print(f"Large log detected: {log_file} ({log_file.stat().st_size / (1024**2):.2f} MB)")
        
        # Read text or write text in one call
        # content = log_file.read_text(encoding="utf-8")
        
        # Archive file
        archive_path = log_file.with_suffix(".log.old")
        log_file.rename(archive_path)
```

---

## 5. Enterprise HTTP Automation with `requests` & Retries

In distributed cloud environments, transient network hiccups, rate limits (HTTP 429), and upstream 5xx errors occur constantly. A production HTTP client must implement connection pooling and exponential backoff:

```python
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import logging

logging.basicConfig(level=logging.INFO)

def create_resilient_session(
    retries: int = 5,
    backoff_factor: float = 1.0,
    status_forcelist: tuple = (429, 500, 502, 503, 504)
) -> requests.Session:
    """
    Creates a requests.Session equipped with connection pooling and
    exponential backoff retries.
    """
    session = requests.Session()
    retry_strategy = Retry(
        total=retries,
        backoff_factor=backoff_factor,  # Delays: 1s, 2s, 4s, 8s, 16s...
        status_forcelist=status_forcelist,
        allowed_methods=["GET", "POST", "PUT", "DELETE"],
        raise_on_status=False
    )
    adapter = HTTPAdapter(max_retries=retry_strategy, pool_connections=20, pool_maxsize=50)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session

# Usage:
session = create_resilient_session()
try:
    resp = session.get("https://api.github.com/status", timeout=5)
    resp.raise_for_status()
    print("API Response:", resp.json())
except requests.exceptions.RequestException as err:
    logging.error(f"HTTP request permanently failed: {err}")
```

---

## 6. High-Throughput Concurrency: `ThreadPoolExecutor` vs `ProcessPoolExecutor`

```mermaid
graph TD
    Task[DevOps Concurrency Need] --> Type{Task Nature}
    Type -->|I/O-Bound: API calls, SSH sessions, Ping sweep| Threads["ThreadPoolExecutor<br>(GIL is released during network wait)"]
    Type -->|CPU-Bound: Gzip decompression, Hash calculation, Big Data| Processes["ProcessPoolExecutor<br>(Spawns independent Python processes across CPU cores)"]
```

### Example: Concurrent Cloud Port Scanner using ThreadPoolExecutor

```python
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Tuple

def probe_port(host: str, port: int, timeout: float = 1.5) -> Tuple[int, bool]:
    """Tests if a single TCP port is open."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        return port, result == 0

def scan_target(host: str, ports: List[int], max_workers: int = 50) -> List[int]:
    open_ports = []
    print(f"Scanning {len(ports)} ports on {host} using {max_workers} worker threads...")
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(probe_port, host, port): port for port in ports}
        for future in as_completed(futures):
            port, is_open = future.result()
            if is_open:
                print(f"[OPEN] Port {port}")
                open_ports.append(port)
                
    return sorted(open_ports)

if __name__ == "__main__":
    common_ports = [21, 22, 25, 53, 80, 110, 143, 443, 465, 587, 993, 3306, 5432, 6379, 8080, 8443]
    scan_target("scanme.nmap.org", common_ports)
```

---

## 7. 8 Complete Production-Grade DevOps Python Scripts

### Script 1: AWS Boto3 Stale EBS Snapshot & Orphan Volume Cleaner

```python
#!/usr/bin/env python3
"""
AWS Orphan Storage Cleaner:
1. Purges unattached EBS volumes older than 14 days.
2. Purges stale automated EBS snapshots older than 30 days.
"""
import boto3
from datetime import datetime, timezone, timedelta
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("aws_storage_cleaner")

def cleanup_storage(retention_days: int = 30, dry_run: bool = True):
    ec2 = boto3.client("ec2")
    sts = boto3.client("sts")
    account_id = sts.get_caller_identity()["Account"]
    cutoff_date = datetime.now(timezone.utc) - timedelta(days=retention_days)
    
    logger.info(f"Starting Storage Audit in AWS Account: {account_id} (Dry Run = {dry_run})")

    # 1. Inspect Available (Unattached) Volumes
    volumes = ec2.describe_volumes(Filters=[{"Name": "status", "Values": ["available"]}])["Volumes"]
    logger.info(f"Found {len(volumes)} unattached EBS volumes.")
    for vol in volumes:
        vol_id = vol["VolumeId"]
        size = vol["Size"]
        create_time = vol["CreateTime"]
        
        if create_time < cutoff_date:
            if dry_run:
                logger.info(f"[DRY-RUN] Would delete idle volume {vol_id} ({size}GB, Created: {create_time})")
            else:
                ec2.delete_volume(VolumeId=vol_id)
                logger.info(f"[DELETED] Idle volume {vol_id}")

    # 2. Inspect Automated Snapshots
    paginator = ec2.get_paginator("describe_snapshots")
    for page in paginator.paginate(OwnerIds=[account_id]):
        for snap in page["Snapshots"]:
            snap_id = snap["SnapshotId"]
            start_time = snap["StartTime"]
            desc = snap.get("Description", "")

            # Safeguard: do not delete AMI images
            if "Created by CreateImage" in desc:
                continue

            if start_time < cutoff_date:
                if dry_run:
                    logger.info(f"[DRY-RUN] Would delete snapshot {snap_id} (Created: {start_time})")
                else:
                    try:
                        ec2.delete_snapshot(SnapshotId=snap_id)
                        logger.info(f"[DELETED] Snapshot {snap_id}")
                    except Exception as err:
                        logger.warning(f"Could not delete {snap_id}: {err}")

if __name__ == "__main__":
    cleanup_storage(retention_days=30, dry_run=True)
```

---

### Script 2: AWS IAM Access Key Age Sentinel & Rotator

```python
#!/usr/bin/env python3
"""
Audits all IAM user access keys. Flags keys older than 90 days.
Optionally deactivates keys older than 120 days.
"""
import boto3
from datetime import datetime, timezone, timedelta
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def audit_iam_keys(max_age_days: int = 90, deactivate_age_days: int = 120):
    iam = boto3.client("iam")
    users = iam.list_users()["Users"]
    now = datetime.now(timezone.utc)
    
    stale_keys = []
    
    for user in users:
        username = user["UserName"]
        keys = iam.list_access_keys(UserName=username)["AccessKeyMetadata"]
        
        for key in keys:
            key_id = key["AccessKeyId"]
            status = key["Status"]
            create_date = key["CreateDate"]
            age_days = (now - create_date).days
            
            if age_days >= max_age_days:
                stale_keys.append((username, key_id, age_days, status))
                logging.warning(f"User '{username}' has key '{key_id}' aged {age_days} days (Status: {status})")
                
                # Auto-deactivate dangerously old active keys
                if age_days >= deactivate_age_days and status == "Active":
                    logging.critical(f"Deactivating stale key {key_id} for user {username}!")
                    # iam.update_access_key(UserName=username, AccessKeyId=key_id, Status="Inactive")

    logging.info(f"Audit Complete. Total Stale Keys Detected: {len(stale_keys)}")

if __name__ == "__main__":
    audit_iam_keys()
```

---

### Script 3: Kubernetes Python Client Pod CrashLoop Anomaly Monitor

```python
#!/usr/bin/env python3
"""
Queries Kubernetes API across all namespaces to detect Pods experiencing
CrashLoopBackOff, high restart counts, or container crashes.
"""
from kubernetes import client, config
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def scan_cluster_anomalies(restart_threshold: int = 5):
    try:
        config.load_kube_config()
    except config.ConfigException:
        config.load_incluster_config()

    v1 = client.CoreV1Api()
    pods = v1.list_pod_for_all_namespaces(watch=False)
    
    flagged_pods = []
    
    for pod in pods.items:
        ns = pod.metadata.namespace
        name = pod.metadata.name
        
        if not pod.status.container_statuses:
            continue
            
        for cs in pod.status.container_statuses:
            # Check restart threshold
            if cs.restart_count >= restart_threshold or cs.state.waiting is not None:
                reason = "Unknown"
                if cs.state.waiting:
                    reason = cs.state.waiting.reason
                elif cs.state.terminated:
                    reason = cs.state.terminated.reason

                flagged_pods.append({
                    "namespace": ns,
                    "pod": name,
                    "container": cs.name,
                    "restarts": cs.restart_count,
                    "ready": cs.ready,
                    "reason": reason
                })

    if flagged_pods:
        logging.warning(f"Detected {len(flagged_pods)} pods requiring SRE investigation:")
        for item in flagged_pods:
            logging.warning(
                f" - [{item['namespace']}] {item['pod']} ({item['container']}): "
                f"Restarts={item['restarts']}, Ready={item['ready']}, Reason={item['reason']}"
            )
    else:
        logging.info("All cluster pods are running cleanly.")

if __name__ == "__main__":
    scan_cluster_anomalies(restart_threshold=3)
```

---

### Script 4: Docker Engine Python SDK Container Health & Memory Monitor

```python
#!/usr/bin/env python3
"""
Inspects all active Docker containers, extracts real-time memory usage,
and alerts if containers exceed 85% of their allocated memory limit.
"""
import docker
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def monitor_docker_containers(mem_threshold_percent: float = 85.0):
    client = docker.from_env()
    containers = client.containers.list()
    
    for container in containers:
        stats = container.stats(stream=False)
        memory_stats = stats.get("memory_stats", {})
        
        usage = memory_stats.get("usage", 0)
        limit = memory_stats.get("limit", 1)
        
        usage_mb = usage / (1024 * 1024)
        limit_mb = limit / (1024 * 1024)
        percent = (usage / limit) * 100
        
        logging.info(f"Container '{container.name}': {usage_mb:.1f} MB / {limit_mb:.1f} MB ({percent:.1f}%)")
        
        if percent >= mem_threshold_percent:
            logging.warning(f"ALERT: Container '{container.name}' breached memory threshold: {percent:.1f}%!")

if __name__ == "__main__":
    monitor_docker_containers()
```

---

### Script 5: Multi-Host Remote SSH Cluster Orchestrator with `paramiko`

```python
#!/usr/bin/env python3
"""
Executes shell commands concurrently across multiple cluster nodes via SSH
using Paramiko and ThreadPoolExecutor.
"""
import paramiko
from concurrent.futures import ThreadPoolExecutor
from typing import Tuple

NODES = ["10.0.1.10", "10.0.1.11", "10.0.1.12"]
SSH_USER = "ubuntu"
SSH_KEY_PATH = "/home/ubuntu/.ssh/id_rsa"
COMMAND = "uptime && free -m"

def execute_remote_ssh(host: str, cmd: str) -> Tuple[str, int, str, str]:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        ssh.connect(host, username=SSH_USER, key_filename=SSH_KEY_PATH, timeout=10)
        stdin, stdout, stderr = ssh.exec_command(cmd)
        exit_code = stdout.channel.recv_exit_status()
        out = stdout.read().decode("utf-8").strip()
        err = stderr.read().decode("utf-8").strip()
        return host, exit_code, out, err
    finally:
        ssh.close()

def run_cluster_command(cmd: str):
    with ThreadPoolExecutor(max_workers=len(NODES)) as executor:
        futures = [executor.submit(execute_remote_ssh, host, cmd) for host in NODES]
        for f in futures:
            host, exit_code, out, err = f.result()
            print(f"=== Host: {host} (Exit Code: {exit_code}) ===")
            if exit_code == 0:
                print(out)
            else:
                print(f"ERROR: {err}")

if __name__ == "__main__":
    run_cluster_command(COMMAND)
```

---

### Script 6: Prometheus Metric Exporter / Health Endpoint Daemon

```python
#!/usr/bin/env python3
"""
Lightweight custom HTTP server exposing Prometheus-formatted metrics
for custom application and database telemetry.
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
import psutil
import time

PORT = 9101

class MetricsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/metrics":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; version=0.0.4")
            self.end_headers()
            
            # Collect host telemetry via psutil
            cpu_percent = psutil.cpu_percent(interval=None)
            mem = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            metrics = [
                "# HELP node_custom_cpu_utilization Current CPU utilization percentage.",
                "# TYPE node_custom_cpu_utilization gauge",
                f"node_custom_cpu_utilization {cpu_percent}",
                "# HELP node_custom_memory_used_bytes Virtual memory used in bytes.",
                "# TYPE node_custom_memory_used_bytes gauge",
                f"node_custom_memory_used_bytes {mem.used}",
                "# HELP node_custom_disk_used_percent Root partition disk used percent.",
                "# TYPE node_custom_disk_used_percent gauge",
                f"node_custom_disk_used_percent {disk.percent}"
            ]
            self.wfile.write("\n".join(metrics).encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    print(f"Serving Prometheus metrics on port {PORT}...")
    server = HTTPServer(("0.0.0.0", PORT), MetricsHandler)
    server.serve_forever()
```

---

### Script 7: Enterprise CLI Tooling with `argparse`

```python
#!/usr/bin/env python3
"""
Enterprise SRE CLI tool providing subcommands for operational tasks.
"""
import argparse
import sys

def handle_deploy(args):
    print(f"Deploying application '{args.app}' with tag '{args.tag}' to '{args.env}'...")

def handle_rollback(args):
    print(f"Rolling back application '{args.app}' in '{args.env}' to previous release...")

def main():
    parser = argparse.ArgumentParser(description="Enterprise DevOps CLI Operations Engine")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Subcommand: deploy
    deploy_parser = subparsers.add_parser("deploy", help="Deploy new application release")
    deploy_parser.add_argument("--app", required=True, help="Application name")
    deploy_parser.add_argument("--tag", required=True, help="Container image tag")
    deploy_parser.add_argument("--env", choices=["dev", "staging", "prod"], default="dev")
    deploy_parser.set_defaults(func=handle_deploy)

    # Subcommand: rollback
    rollback_parser = subparsers.add_parser("rollback", help="Rollback application release")
    rollback_parser.add_argument("--app", required=True, help="Application name")
    rollback_parser.add_argument("--env", choices=["dev", "staging", "prod"], required=True)
    rollback_parser.set_defaults(func=handle_rollback)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
```

---

### Script 8: S3 Multipart Resumable Uploader with Progress Callback

```python
#!/usr/bin/env python3
"""
Transfers large multi-gigabyte ISOs and database archives to S3
with multipart parallel chunking and real-time progress callbacks.
"""
import os
import sys
import boto3
from boto3.s3.transfer import TransferConfig

class ProgressPercentage:
    def __init__(self, filename):
        self._filename = filename
        self._size = float(os.path.getsize(filename))
        self._seen_so_far = 0

    def __call__(self, bytes_amount):
        self._seen_so_far += bytes_amount
        percentage = (self._seen_so_far / self._size) * 100
        sys.stdout.write(
            f"\rUploading {self._filename}: {self._seen_so_far / (1024*1024):.2f}MB / "
            f"{self._size / (1024*1024):.2f}MB ({percentage:.2f}%)"
        )
        sys.stdout.flush()

def upload_large_file(file_path: str, bucket: str, s3_key: str):
    s3 = boto3.client("s3")
    
    # Configure multipart chunking: 25MB parts, 10 concurrent threads
    config = TransferConfig(
        multipart_threshold=1024 * 25 * 1024,
        max_concurrency=10,
        multipart_chunksize=1024 * 25 * 1024,
        use_threads=True
    )
    
    print(f"Starting multipart transfer of {file_path} to s3://{bucket}/{s3_key}")
    s3.upload_file(
        file_path,
        bucket,
        s3_key,
        Config=config,
        Callback=ProgressPercentage(file_path)
    )
    print("\nUpload completed successfully.")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: upload_s3.py <local_path> <bucket_name> <s3_key>")
        sys.exit(1)
    upload_large_file(sys.argv[1], sys.argv[2], sys.argv[3])
```

---

## 8. 15 Senior Python for DevOps & SRE Interview Questions

#### Q1: What is the Python Global Interpreter Lock (GIL) and how does it impact multi-threading in DevOps tools?
The GIL is a mutual exclusion lock in CPython that prevents multiple native OS threads from executing Python bytecodes simultaneously on different CPU cores.
- **I/O-Bound Operations**: When a Python thread initiates network I/O (e.g. querying AWS APIs via Boto3, downloading HTTP payloads, waiting on database responses), CPython releases the GIL during the system call. Therefore, `threading` or `ThreadPoolExecutor` achieves true concurrency for network operations.
- **CPU-Bound Operations**: When parsing gigabytes of log lines, calculating checksums, or compressing files, threads compete for the single GIL on one core. To leverage multiple CPU cores, you must use `multiprocessing` or `ProcessPoolExecutor`, which spawns separate operating system processes with separate memory spaces and individual GILs.

#### Q2: How does Python manage memory, and what causes memory leaks in long-running worker daemons?
CPython uses two primary memory management mechanisms:
1. **Reference Counting**: Every Python object tracks how many variables reference it. When reference count reaches 0, memory is immediately deallocated.
2. **Generational Garbage Collection**: Detects reference cycles (e.g., Object A references B, and B references A) across 3 generations (Gen 0, 1, 2).
In long-running worker daemons (Celery, custom socket listeners), memory leaks commonly occur when:
- Global variables or module-level lists/dicts accumulate state without eviction.
- Unclosed database connections or file descriptors remain bound.
- C-extension libraries allocate non-Python heap memory without freeing it.

#### Q3: What is the difference between `__init__.py` and modern namespace packages in Python 3.3+?
Traditionally, Python required an `__init__.py` file inside a directory to treat it as a package. In Python 3.3+ (PEP 420), **Implicit Namespace Packages** were introduced, allowing a package to be split across different directories on `sys.path` without requiring `__init__.py`. However, for application code and modules, having `__init__.py` remains best practice to define `__all__`, package initialization logic, and ensure compatibility with legacy static analyzers.

#### Q4: What is the difference between `yield` (Generators) and returning a List? Why are generators critical for log processing?
A function returning a list computes all elements upfront in RAM before returning. If parsing a 10 GB access log, loading the lines into a list will trigger the Linux OOM Killer.
A generator function uses `yield` to return an iterator that lazily produces one value at a time on demand. Memory consumption remains $O(1)$ constant regardless of file size:
```python
def stream_large_log(file_path):
    with open(file_path, "r") as f:
        for line in f:
            if "CRITICAL" in line:
                yield line.strip()
```

#### Q5: How do Python Decorators work? How would you implement an automated retry decorator?
A decorator is a callable that takes a function as an argument and returns a modified function (closure):
```python
import time
from functools import wraps

def retry(attempts=3, delay=2):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if i == attempts:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator
```

#### Q6: What is the difference between `deepcopy` and `copy` (shallow copy)?
- `copy.copy()`: Creates a new compound object, but populates it with references to the objects contained within the original. Modifying nested mutable objects affects both.
- `copy.deepcopy()`: Recursively duplicates every nested object. Changes to the copied structure are completely isolated.

#### Q7: How do Context Managers (`with` statement) work under the hood?
Context managers implement the `__enter__()` and `__exit__(exc_type, exc_val, exc_tb)` dunder methods. When entering the `with` block, `__enter__` acquires resources (opens socket, locks mutex, opens file). When exiting—even if an unhandled exception is raised—`__exit__` is guaranteed to execute, releasing the resource cleanly.

#### Q8: How do you profile CPU and memory consumption in a Python automation script?
- **CPU Profiling**: Use the built-in `cProfile` module:
  ```bash
  python3 -m cProfile -s tottime my_script.py
  ```
- **Memory Profiling**: Use `memory_profiler` or `tracemalloc`:
  ```python
  import tracemalloc
  tracemalloc.start()
  # ... execute code ...
  snapshot = tracemalloc.take_snapshot()
  top_stats = snapshot.statistics('lineno')
  for stat in top_stats[:5]:
      print(stat)
  ```

#### Q9: What is the difference between `*args` and `**kwargs`?
- `*args`: Collects extra positional arguments into a `tuple`.
- `**kwargs`: Collects extra keyword arguments into a `dict`.

#### Q10: How do you mock AWS API calls when writing unit tests for Boto3 scripts?
Use the `moto` library or `botocore.stub.Stubber`. `moto` intercepts HTTP requests at the socket level and simulates AWS services in memory:
```python
import boto3
from moto import mock_aws

@mock_aws
def test_s3_bucket_creation():
    s3 = boto3.client("s3", region_name="us-east-1")
    s3.create_bucket(Bucket="test-bucket")
    res = s3.list_buckets()
    assert res["Buckets"][0]["Name"] == "test-bucket"
```

#### Q11: Explain the difference between Python's `asyncio` and `threading`.
- `threading`: Preemptive multitasking managed by the operating system kernel. The OS can switch threads at any instruction. Subject to race conditions and requires synchronization locks (`threading.Lock`).
- `asyncio`: Cooperative multitasking running on a single thread and single event loop. The developer explicitly yields control via `await`. Eliminates race conditions caused by arbitrary thread preemption, allowing tens of thousands of concurrent connections with minimal RAM overhead.

#### Q12: How does Boto3 handle AWS credentials resolution?
Boto3 looks for credentials in the following strict order (the AWS credential provider chain):
1. Parameters passed directly to `boto3.client(..., aws_access_key_id=...)`.
2. Environment variables: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`.
3. AWS configuration file: `~/.aws/credentials` and `~/.aws/config`.
4. Web Identity Token / IAM Roles for Service Accounts (IRSA in Kubernetes).
5. ECS task role credentials (via container metadata endpoint).
6. EC2 instance profile credentials (via Instance Metadata Service IMDSv2 at `http://169.254.169.254/`).

#### Q13: What is the difference between `is` and `==` in Python?
- `==`: Checks for equality of **values** (calls `__eq__`).
- `is`: Checks for equality of **identity** in memory (i.e. `id(a) == id(b)`). Always use `is` when comparing against singleton objects like `None`, `True`, or `False`.

#### Q14: How do you structure a production-grade Python package with `pyproject.toml`?
Modern Python projects adhere to PEP 517/621:
```toml
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "devops-sre-toolkit"
version = "1.0.0"
authors = [{ name="Enterprise SRE Team", email="sre@enterprise.com" }]
dependencies = [
    "boto3>=1.34.0",
    "kubernetes>=29.0.0",
    "requests>=2.31.0",
    "click>=8.1.0"
]

[project.scripts]
sre-cli = "devops_sre.cli:main"
```

#### Q15: How do you optimize Python script startup time in serverless environments (AWS Lambda)?
1. **Initialize Cloud Clients Outside the Handler**: Place `boto3.client()` and database connection pools in global scope so they are reused across warm Lambda container invocations.
2. **Minimize Heavy Imports**: Import heavy packages (`pandas`, `boto3`) inside handler functions if they are only needed conditionally.
3. **Use Arm64 Architecture**: AWS Graviton2 processors deliver faster execution and lower cost for Python runtimes.
4. **Provisioned Concurrency**: Eliminates cold starts for mission-critical latency-sensitive webhooks.
