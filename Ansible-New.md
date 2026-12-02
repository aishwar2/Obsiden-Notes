---
title: "Ansible Production Engineering, Architecture & Ad-Hoc Mastery Guide"
tags:
  - devops
  - ansible
  - configuration-management
  - automation
  - jinja2
  - linux
  - sysadmin
  - infrastructure
  - security
  - ssh
date_created: 2026-11-04
status: complete
---

# Ansible Production Engineering, Architecture & Ad-Hoc Mastery Guide

> [!info] Master Navigation & Obsidian Knowledge Hub
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **Related Guides**: [[Ansible]] | [[Linux]] | [[Harding Linux server]] | [[Bash]] | [[Docker]] | [[Terraform]] | [[AWS]] | [[AWS CLI]]
> - **Direct Links**:
>   - [[#1. Visual Architecture & Ansible Core Engine Maps|1. Architecture & Maps]]
>   - [[#2. Inventory Architecture, Grouping, Aliases & Validation|2. Inventory Architecture]]
>   - [[#3. Engine Configuration (ansible.cfg) Deep Dive|3. Configuration (ansible.cfg)]]
>   - [[#4. Ansible Connection Plugins & Transport Protocols|4. Connection Plugins]]
>   - [[#5. Targeting Specific Servers with Ansible Patterns|5. Host Patterns]]
>   - [[#6. Ansible Ecosystem CLI Utilities|6. CLI Ecosystem]]
>   - [[#7. Essential Ansible Ad Hoc Commands (1 to 100) — Exhaustive Reference|7. 100 Ad-Hoc Commands Reference]]
>   - [[#8. Production-Ready Playbook & Modular Role Framework|8. Production Roles & Playbooks]]
>   - [[#9. Multi-Environment Orchestration & Multi-Vault Architecture|9. Multi-Environment & Multi-Vault]]
>   - [[#10. Dynamic Secret Management (HashiCorp Vault & AWS SSM)|10. Dynamic Secrets Management]]
>   - [[#11. Headless CI/CD Pipelines with GitHub Actions & OIDC|11. CI/CD GitHub Actions & OIDC]]
>   - [[#12. Local Git Governance & Pre-Commit Security Guardrails|12. Pre-Commit Security Guardrails]]

---

## 1. Visual Architecture & Ansible Core Engine Maps

### 1.1 Ansible Core Philosophy & Automation Map

Ansible is an open-source, command-line **IT automation engine** written in **Python**. It simplifies complex infrastructure workflows by combining declarative configuration management, software deployment, multi-tier orchestration, and ad-hoc task automation without requiring remote background daemons.

```mermaid
mindmap
  root((Ansible Engine))
    Core Architecture
      Agentless Push Model
      SSH (OpenSSH) & WinRM Transports
      Control Node (Linux / macOS)
      Managed Nodes (RHEL, Ubuntu, Windows, Network)
      Execution Lifecycle (Facts -> Payload -> JSON Output)
    Inventory Architecture
      Static Formats (INI, YAML)
      Host & Group Variables (host_vars, group_vars)
      Metagroups & Nested Children (:children)
      Dynamic Inventory (AWS, GCP, Azure, VMware)
    Ad-Hoc Operations (CLI)
      100+ Built-in Modules
      Parallel Worker Forks (-f)
      Privilege Escalation (become / sudo)
      Dry-Run Check Mode (-C, --diff)
      Asynchronous Fire-and-Forget (-B, -P)
    Playbooks & Roles
      Declarative YAML Specs
      Play / Task / Handler Separation
      Jinja2 Dynamic Templating
      Modular Roles (tasks, handlers, defaults, vars)
      Idempotency Guarantees
    Enterprise Security
      Ansible Vault (Symmetric AES-256)
      Multi-Vault IDs
      HashiCorp Vault Integration
      AWS SSM Parameter Store Lookups
      Pre-Commit Scanners & Linters
```

### 1.2 Agentless Push Architecture & Execution Lifecycle Map

Unlike traditional configuration management tools (such as Puppet, Chef, or SaltStack) that require client agent daemons listening on TCP ports and periodic master polling, Ansible relies on an **Agentless Push Architecture**.

```mermaid
sequenceDiagram
    autonumber
    participant C as Control Node (Ansible CLI)
    participant SSH as OpenSSH Transport
    participant T as Target Host (Remote Linux/Unix)
    participant P as Target Python Interpreter

    Note over C: User executes ad-hoc command or playbook
    C->>C: Parse Inventory & Resolve Host Patterns
    C->>C: Compile Module & Arguments into Zipapp Payload
    C->>SSH: Establish SSH Multiplexed Connection (ControlMaster)
    SSH->>T: Connect via SSH (Port 22) as remote_user
    opt Privilege Escalation (become=true)
        T->>T: Elevate via sudo -u root
    end
    C->>T: SCP/SFTP Module payload to ~/.ansible/tmp/
    C->>T: Execute payload with remote python (/usr/bin/python3)
    T->>P: Run module logic (inspect state, apply idempotent diff)
    P-->>T: Format return data as JSON (stdout)
    T->>T: Cleanup temporary payload directory in ~/.ansible/tmp/
    T-->>SSH: Return JSON exit status & payload
    SSH-->>C: Stream JSON result back over ControlMaster socket
    C->>C: Format & display colored CLI output (SUCCESS, CHANGED, FAILED)
```

### 1.3 Key Strengths of Ansible

- **Agentless Simplicity**: Eliminates agent installation, bootstrapping, upgrading, and memory overhead on managed nodes.
- **Human-Readable Declarative Syntax**: Playbooks use YAML and natural language task definitions, enabling rapid team onboarding.
- **Strict Idempotency**: Running a task once or a thousand times results in the exact same target state without side effects.
- **OpenSSH Transport**: Leverages battle-tested OpenSSH daemon with native support for Kerberos, bastion jump hosts, and hardware keys.
- **Extensible Plugin Ecosystem**: Backed by thousands of Ansible Galaxy collections covering cloud, containers, network devices, and security tools.

### 1.4 Supported Control Nodes & Managed Target Hosts

| Node Role | Supported Operating Systems | Requirements |
|---|---|---|
| **Control Node** | Linux (Ubuntu, Debian, RHEL, Rocky, Fedora, Arch), macOS | Python 3.9+, OpenSSH client, `ansible-core` |
| **Managed Hosts (Linux/Unix)** | Red Hat Enterprise Linux (RHEL), Rocky Linux, AlmaLinux, CentOS, Ubuntu 12.04+, Debian, SUSE, FreeBSD, macOS | Python 3.6+, OpenSSH server, SFTP/SCP |
| **Managed Hosts (Windows)** | Windows Server 2008 R2, 2012, 2016, 2019, 2022, Windows 10/11 | PowerShell 3.0+, .NET 4.0+, WinRM or OpenSSH |
| **Managed Hosts (Network/Appliances)** | Cisco IOS/NX-OS, Arista EOS, Juniper Junos, VyOS, F5 BIG-IP | SSH CLI, NETCONF, or HTTPAPI |

---

## 2. Inventory Architecture, Grouping, Aliases & Validation

### 2.1 Introduction to Ansible Inventory

Ansible manages infrastructure through an **inventory** source that enumerates target hosts, assigns them to hierarchical groups, and defines host-specific variables (connection credentials, IP overrides, custom ports).

#### Inventory File Locations
Ansible searches for inventory files in several standard locations:
- System default: `/etc/ansible/hosts` or `/etc/ansible`
- User project directory: `~/ansible/inventory` or `./inventory.ini` / `./inventory/`
- Custom path specified via CLI `-i <path>` or in `ansible.cfg` under `inventory = <path>`

#### Visual Inventory Hierarchy Map

```mermaid
graph TD
    ALL["Group: all"] --> UNGROUPED["Group: ungrouped"]
    ALL --> WEBSERVERS["Group: webservers"]
    ALL --> DBSERVERS["Group: dbservers"]
    ALL --> DEVELOPMENT["Group: development (:children)"]
    ALL --> PRODUCTION["Group: production (:children)"]

    WEBSERVERS --> WEB_DEV["Group: web_dev"]
    WEBSERVERS --> WEB_PROD["Group: web_prod"]
    DBSERVERS --> DB_DEV["Group: db_dev"]
    DBSERVERS --> DB_PROD["Group: db_prod"]

    DEVELOPMENT --> WEB_DEV
    DEVELOPMENT --> DB_DEV
    PRODUCTION --> WEB_PROD
    PRODUCTION --> DB_PROD

    WEB_DEV --> H1["server1 (203.0.113.111)"]
    WEB_PROD --> H2["server2 (203.0.113.112)"]
    DB_DEV --> H3["server3 (203.0.113.113)"]
    DB_PROD --> H4["server4 (server_hostname)"]
```

#### Sample Basic Inventory (`inventory`)
```ini
203.0.113.111
203.0.113.112
203.0.113.113
server_hostname
```

#### Listing and Parsing Inventory via CLI

```bash
ansible-inventory -i inventory --list
```

**Command Parameter Breakdown:**
- `ansible-inventory`: Built-in CLI command used to inspect, debug, and transform static or dynamic inventory files.
- `-i inventory`: Specifies the path to the inventory file (overriding the default `ansible.cfg` setting).
- `--list`: Formats and outputs the complete parsed inventory data model in structured JSON.

**Simulated Terminal Screenshot:**
```bash
┌──(ansible@control-node)-[~/ansible-ops]
└─$ ansible-inventory -i inventory --list
{
    "_meta": {
        "hostvars": {}
    },
    "all": {
        "children": [
            "ungrouped"
        ]
    },
    "ungrouped": {
        "hosts": [
            "203.0.113.111",
            "203.0.113.112",
            "203.0.113.113",
            "server_hostname"
        ]
    }
}
```

---

### 2.2 Organizing Inventory into Functional Groups

Group hosts logically by application tier, operating system, physical rack, or geographical datacenter:

```ini
[webservers]
203.0.113.111
203.0.113.112

[dbservers]
203.0.113.113
server_hostname

[development]
203.0.113.111
203.0.113.113

[production]
203.0.113.112
server_hostname
```

### 2.3 Aggregating Groups with Metagroups (`:children`)

Metagroups enable hierarchical group inheritance. Any host that belongs to a child group automatically becomes a member of the parent group:

```ini
[web_dev]
203.0.113.111

[web_prod]
203.0.113.112

[db_dev]
203.0.113.113

[db_prod]
server_hostname

[webservers:children]
web_dev
web_prod

[dbservers:children]
db_dev
db_prod

[development:children]
web_dev
db_dev

[production:children]
web_prod
db_prod
```

---

### 2.4 Defining Remote Users, Host Aliases & Connection Parameters

To give servers human-readable identifiers and associate specific connection credentials:

```ini
server1 ansible_host=203.0.113.111
server2 ansible_host=203.0.113.112
server3 ansible_host=203.0.113.113
server4 ansible_host=server_hostname
```

#### Validating the Formatted Inventory

```bash
ansible-inventory -i inventory --list
```

**Explanation**: Re-running `ansible-inventory -i inventory --list` against your updated inventory file validates syntax errors, duplicate host aliases, and verifies that variable assignments are properly placed under the corresponding `hostvars` dictionary.

#### Using Specific Users and SSH Keys per Host

```ini
[webservers]
192.168.1.101 ansible_user=webuser ansible_ssh_private_key_file=/path/to/webuser_key
192.168.1.102 ansible_user=webuser ansible_ssh_private_key_file=/path/to/webuser_key

[dbservers]
192.168.1.201 ansible_user=dbuser ansible_ssh_private_key_file=/path/to/dbuser_key
192.168.1.202 ansible_user=dbuser ansible_ssh_private_key_file=/path/to/dbuser_key
```

**Key Inventory Connection Variables:**
- `ansible_host`: The actual target IP address or FQDN to connect to via network transport.
- `ansible_user`: The SSH/WinRM login username on the managed target machine.
- `ansible_ssh_private_key_file`: Path on the **control node** to the private SSH key used for authentication.
- `ansible_port`: Custom SSH port (if other than 22).

#### Target Hosts in a Playbook Example

```yaml
---
- name: Configure web servers
  hosts: webservers
  tasks:
    - name: Ensure Nginx is installed
      ansible.builtin.yum:
        name: nginx
        state: present
```

---

## 3. Engine Configuration (`ansible.cfg`) Deep Dive

The `ansible.cfg` file controls the runtime behavior of Ansible. Ansible searches for `ansible.cfg` in the following strict precedence order:
1. `ANSIBLE_CONFIG` (environment variable)
2. `./ansible.cfg` (in current working directory)
3. `~/.ansible.cfg` (in user's home directory)
4. `/etc/ansible/ansible.cfg` (system default)

### Step-by-Step Configuration Guide

1. **Locate or Create Configuration File (`ansible.cfg`)**: If you don't already have an `ansible.cfg` file, create one in your project root:
```ini
[defaults]
inventory = /path/to/your/inventory.ini
```

![[{7573B687-006D-4485-9BB8-40FB99C24930}.png]]

### Essential `ansible.cfg` Parameters by Section

#### 1. `[defaults]` Section
- **`inventory`**: Path to the default inventory file or directory.
  ```ini
  [defaults]
  inventory = ./inventory.ini
  ```
- **`remote_user`**: Default username used when opening SSH sessions if not specified in inventory.
  ```ini
  remote_user = ansible
  ```
- **`host_key_checking`**: Set to `False` to prevent SSH from prompting for known_hosts confirmation during automated unattended runs.
  ```ini
  host_key_checking = False
  ```
- **`timeout`**: Timeout in seconds for establishing SSH connections before failing.
  ```ini
  timeout = 30
  ```
- **`retry_files_enabled`**: Controls whether `.retry` files are created upon playbook failure.
  ```ini
  retry_files_enabled = False
  ```
- **`log_path`**: Destination file path where Ansible logs all command outputs and task executions.
  ```ini
  log_path = /var/log/ansible.log
  ```

#### 2. `[privilege_escalation]` Section
- **`become`**: Automatically activate privilege escalation (run tasks as root or administrative user).
  ```ini
  [privilege_escalation]
  become = True
  ```
- **`become_method`**: Escalation tool to invoke (options: `sudo`, `su`, `pbrun`, `doas`, `ksu`).
  ```ini
  become_method = sudo
  ```
- **`become_user`**: Target user account after escalation (defaults to `root`).
  ```ini
  become_user = root
  ```

#### 3. `[ssh_connection]` Section
- **`control_path`**: Defines the Unix socket path used for OpenSSH ControlMaster connection sharing.
  ```ini
  [ssh_connection]
  control_path = %(directory)s/%%h-%%r
  ```
- **`pipelining`**: Reduces SSH roundtrips by streaming Python code directly to the target Python interpreter stdin without copying temporary files over SFTP. Improves execution speed by 30-50%.
  ```ini
  pipelining = True
  ```

#### 4. `[paramiko_connection]` Section
- **`record_host_keys`**: When using the Python Paramiko SSH fallback client, controls whether unknown host keys are written to `known_hosts`.
  ```ini
  [paramiko_connection]
  record_host_keys = False
  ```

---

## 4. Ansible Connection Plugins & Transport Protocols (ansible connection type)

The `ansible_connection` setting specifies how Ansible communicates with target hosts.

```mermaid
graph LR
    subgraph Control_Node["Ansible Control Node"]
        ENGINE["Ansible Execution Engine"]
    end

    subgraph Targets["Target Environments"]
        SSH_HOST["Linux / Unix Fleet<br/>(OpenSSH Port 22)"]
        LOCAL_HOST["Control Machine Localhost<br/>(/bin/sh direct)"]
        PARAMIKO_HOST["Legacy Embedded / Unix<br/>(Paramiko Python SSH)"]
        DOCKER_HOST["Containers / Pods<br/>(docker exec)"]
        WIN_HOST["Windows Servers<br/>(WinRM 5985/5986 or OpenSSH)"]
        NET_HOST["Routers / Switches<br/>(SSH CLI / NETCONF)"]
        API_HOST["REST API Endpoints<br/>(HTTPS 443)"]
    end

    ENGINE -->|ansible_connection=ssh| SSH_HOST
    ENGINE -->|ansible_connection=local| LOCAL_HOST
    ENGINE -->|ansible_connection=paramiko| PARAMIKO_HOST
    ENGINE -->|ansible_connection=docker| DOCKER_HOST
    ENGINE -->|ansible_connection=winrm| WIN_HOST
    ENGINE -->|ansible_connection=network_cli| NET_HOST
    ENGINE -->|ansible_connection=httpapi| API_HOST
```

### Supported Connection Types:
1. **SSH (`ssh`)**: The default, highly optimized transport using local OpenSSH client binary with multiplexing.
   ```ini
   [defaults]
   ansible_connection = ssh
   ```
2. **Local (`local`)**: Runs tasks directly on the control machine without SSH overhead (ideal for Terraform/CloudFormation invocation).
   ```ini
   [defaults]
   ansible_connection = local
   ```
3. **Paramiko (`paramiko`)**: Pure Python SSH2 implementation used when OpenSSH binary is unavailable or on legacy platforms.
   ```ini
   [defaults]
   ansible_connection = paramiko
   ```
4. **Docker (`docker`)**: Executes commands directly inside Docker containers via `docker exec`.
   ```ini
   [defaults]
   ansible_connection = docker
   ```
5. **WinRM (`winrm`)**: Manages Microsoft Windows hosts over HTTP/HTTPS WinRM ports (5985/5986).
   ```ini
   [defaults]
   ansible_connection = winrm
   ```
6. **Network CLI (`network_cli`)**: Persistent CLI session transport tailored for network switches and routers (Cisco, Arista, Juniper).
   ```ini
   [defaults]
   ansible_connection = network_cli
   ```
7. **HTTPAPI (`httpapi`)**: Direct HTTP/RESTful communication plugin for API-driven devices and firewalls.
   ```ini
   [defaults]
   ansible_connection = httpapi
   ```

#### Inventory Example Setting Connection Types

```ini
[webservers]
192.168.1.101 ansible_connection=ssh
192.168.1.102 ansible_connection=ssh

[local]
localhost ansible_connection=local

[docker]
docker_container ansible_connection=docker

[windows]
windows_host ansible_connection=winrm

[network_devices]
router ansible_connection=network_cli
```

#### In-Playbook Connection Setting Example

```yaml
---
- name: Example Playbook
  hosts: all
  connection: ssh
  tasks:
    - name: Ensure Nginx is installed
      ansible.builtin.yum:
        name: nginx
        state: present
```

#### Rolling Package Upgrade & Reboot Playbook

```yaml
---
- name: Update and upgrade all packages, then reboot
  hosts: all
  serial: 1
  become: yes
  tasks:
    - name: Update apt cache
      apt:
        update_cache: yes

    - name: Install Python
      apt:
        name: python3
        state: present

    - name: Upgrade all packages
      apt:
        upgrade: dist
        state: latest

    - name: Reboot the server
      reboot:
        reboot_timeout: 600
```

---

## 5. Targeting Specific Servers with Ansible Patterns

Host patterns specify which inventory hosts and groups receive ad-hoc commands or playbook plays:

| Pattern Syntax | Matches | Example |
|---|---|---|
| `all` / `*` | Every managed node in inventory | `ansible all -m ping` |
| `host1` | Explicit singular hostname or IP | `ansible server1 -m ping` |
| `host1:host2` | Union of multiple explicit hosts | `ansible server1:server2 -m ping` |
| `group1` | All hosts inside a single group | `ansible webservers -m ping` |
| `group1:group2` | Union of hosts in either group | `ansible webservers:dbservers -m ping` |
| `group1:&group2` | **Intersection**: Hosts present in BOTH groups | `ansible dbservers:&production -m ping` |
| `group1:!group2` | **Exclusion**: Hosts in group1 EXCEPT those in group2 | `ansible dbservers:!production -m ping` |

#### Pattern Commands

Target database servers running in production:
```bash
ansible dbservers:&production -m ping
```

Target database servers excluding production (staging/dev only):
```bash
ansible dbservers:!production -m ping
```

> [!tip] Shell Escaping Special Characters
> In bash and zsh shells, characters like `&` and `!` are reserved for background jobs and history expansion. Always escape them with a backslash `\` or wrap the pattern in quotes:
> `ansible 'dbservers:&production' -m ping`

---

## 6. Ansible Ecosystem CLI Utilities

Ansible includes a comprehensive suite of command-line tools beyond `ansible` and `ansible-playbook`.

### 6.1 Ansible Galaxy Commands (`ansible-galaxy`)

Ansible Galaxy is the public and private repository hub for community roles and collections.

- **List Installed Roles**:
  ```bash
  ansible-galaxy list
  ```
  *Explanation*: Scans configured roles directories (`./roles`, `/etc/ansible/roles`) and outputs names and versions of installed roles.

- **Remove Role**:
  ```bash
  ansible-galaxy remove <role_name>
  ```
  *Explanation*: Deletes the specified role directory from local storage.

- **Role Information**:
  ```bash
  ansible-galaxy info <role_name>
  ```
  *Explanation*: Fetches metadata, author info, dependencies, and supported platforms from Galaxy API.

- **Initialize Role Template**:
  ```bash
  ansible-galaxy init <role_name>
  ```
  *Explanation*: Scaffolds standard Ansible role directory layout (`defaults`, `handlers`, `meta`, `tasks`, `templates`, `vars`, `tests`).

- **Import Role**:
  ```bash
  ansible-galaxy import
  ```
  *Explanation*: Submits a public Git repository into Ansible Galaxy index for community sharing.

---

### 6.2 Ansible Vault Commands (`ansible-vault`)

Ansible Vault encrypts sensitive configuration variables, passwords, SSH private keys, and SSL certificates using AES-256 encryption.

- **Create Encrypted File**:
  ```bash
  ansible-vault create <name>.yml
  ```
  *Explanation*: Prompts for a master password, creates a new file, and opens your default editor (`$EDITOR`) for secret input.

- **View Encrypted File**:
  ```bash
  ansible-vault view <name>.yml
  ```
  *Explanation*: Prompts for password and prints decrypted contents to stdout without writing unencrypted bytes to disk.

- **Encrypt Existing File**:
  ```bash
  ansible-vault encrypt <name>.yml
  ```
  *Explanation*: Converts an existing plaintext YAML file into an encrypted ciphertext file in place.

- **Decrypt Encrypted File**:
  ```bash
  ansible-vault decrypt <name>.yml
  ```
  *Explanation*: Restores encrypted ciphertext back to plaintext format.

- **Run Playbook with Interactive Vault Password Prompt**:
  ```bash
  ansible-playbook -i inventory.yml playbook.yml --ask-vault-pass
  ```
  *Explanation*: Halts execution before tasks start to interactively prompt the engineer for the vault decryption passphrase.

---

### 6.3 Miscellaneous Essential Operational Commands

- **Emergency Server Reboot**:
  ```bash
  ansible webserver -a "/sbin/reboot"
  ```
  *Explanation*: Uses default `command` module to directly invoke the system reboot binary across the `webserver` group.

- **Adjust Worker Process Count (Forks `-f`)**:
  ```bash
  ansible webserver -a "/sbin/reboot" -f 10
  ```
  *Explanation*: Overrides default limit of 5 parallel workers to execute reboot commands across 10 hosts simultaneously.

- **Ping Hosts with Custom Inventory and User**:
  ```bash
  ansible all -i inventory.yml -m ping -u user2
  ```
  *Explanation*: Overrides default SSH user with `user2` and reads targets from `inventory.yml`.

- **List All Configuration Options**:
  ```bash
  ansible-config list
  ```
  *Explanation*: Displays all available configuration parameters, environment variables, default values, and documentation.

- **Dump Active Configuration Settings**:
  ```bash
  ansible-config dump
  ```
  *Explanation*: Dumps current active configuration values, highlighting any settings overridden from defaults.

- **Export Parsed Inventory to Custom Output File**:
  ```bash
  ansible-inventory --list --output inventory
  ```
  *Explanation*: Generates serialized inventory snapshot and writes it directly to the designated file.

- **Playbook Syntax Verification**:
  ```bash
  ansible-playbook --syntax-check apache.yml
  ```
  *Explanation*: Parses YAML structure and verifies module parameter syntax without connecting to target nodes or executing tasks.

---

## 7. Essential Ansible Ad Hoc Commands (1 to 100) — Exhaustive Reference

> [!important] Ad Hoc Anatomy & Syntax
> An Ansible ad hoc command follows the standard structure:
> ```bash
> ansible <host-pattern> -m <module> -a "<module-arguments>" [options]
> ```
> - `<host-pattern>`: Inventory hosts or groups to target (e.g., `all`, `webservers`, `dbservers:&production`).
> - `-m <module>`: Ansible module to execute (defaults to `command` if omitted).
> - `-a "<module-arguments>"`: Key-value options passed into the module payload.
> - `-b` (`--become`): Elevate privileges using configured `become_method` (defaults to sudo).
> - `-f <forks>`: Number of parallel concurrent execution threads (defaults to 5).
> - `-C` (`--check`): Dry-run mode; simulates changes without mutating target state.

```mermaid
flowchart TD
    CMD["CLI Ad-Hoc Invocation"] --> PARSE["Parse Inventory & Group Flags"]
    PARSE --> CHECK_PRIV{"Privilege Escalation (-b)?"}
    CHECK_PRIV -- Yes --> ELEVATE["Prepare sudo / become wrapper"]
    CHECK_PRIV -- No --> DIRECT["Prepare direct user execution"]
    ELEVATE --> TRANSPORT["OpenSSH Transport (ControlMaster)"]
    DIRECT --> TRANSPORT
    TRANSPORT --> DISPATCH["Dispatch Python Module Payload to ~/.ansible/tmp/"]
    DISPATCH --> RUN["Execute Python Payload on Target"]
    RUN --> JSON["Capture stdout / stderr JSON Stream"]
    JSON --> FORMAT["Format Color Output: GREEN (OK), YELLOW (CHANGED), RED (FAILED)"]
```

---

### Category 1: Connectivity & Diagnostic Audits

#### 1. Ping all managed nodes
```bash
ansible all -m ping
```
- **Explanation**: Validates end-to-end SSH connectivity, verifies remote user credentials, confirms Python interpreter discovery, and validates target execution capability across the entire inventory.
- **Module Mechanics**: Unlike ICMP ping, the `ansible.builtin.ping` module connects over SSH, transfers a tiny Python script, executes it, and expects a JSON response of `{"ping": "pong"}`.
- **Real-World Scenario**: Initial sanity check executed during pre-deployment readiness to detect offline nodes or SSH key authorization drops.
- **Idempotency**: Strictly idempotent (`changed: false`).

```bash
# 🖥️ Terminal Screenshot: Host Fleet Ping Check
┌──(ansible@control-node)-[~/ansible-infra]
└─$ ansible all -m ping
web-01.infra.internal | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "changed": false,
    "ping": "pong"
}
db-01.infra.internal | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "changed": false,
    "ping": "pong"
}
```

#### 2. Verify host uptime and load average
```bash
ansible webservers -m command -a "uptime"
```
- **Explanation**: Executes the standard Linux `/usr/bin/uptime` binary using the default `command` module across all web nodes.
- **Command Breakdown**: `-m command` bypasses the shell environment and directly spawns the command executable.
- **Real-World Scenario**: Pinpointing uncoordinated reboot events or rogue load spikes across production web nodes during an incident triage.
- **Idempotency**: Non-idempotent read-only audit.

```bash
# 🖥️ Terminal Screenshot: Checking Node Uptime
┌──(ansible@control-node)-[~/ansible-infra]
└─$ ansible webservers -m command -a "uptime"
web-01.infra.internal | CHANGED | rc=0 >>
 12:15:02 up 45 days,  4:12,  2 users,  load average: 0.14, 0.08, 0.05
web-02.infra.internal | CHANGED | rc=0 >>
 12:15:02 up 45 days,  4:10,  1 user,   load average: 0.22, 0.15, 0.10
```

#### 3. Inspect free RAM capacity
```bash
ansible dbservers -m command -a "free -h"
```
- **Explanation**: Checks system memory utilization metrics (total, used, free, shared, buff/cache, available) in human-readable units.
- **Real-World Scenario**: Verifying whether database host memory pressure is due to OS page cache caching vs. true buffer pool leaks before restarting services.

#### 4. Check disk partition consumption
```bash
ansible all -m command -a "df -h /var/log"
```
- **Explanation**: Inspects storage usage, block consumption, and available disk space for specific critical mount points.
- **Real-World Scenario**: Rapidly identifying cluster nodes at risk of crashing due to unrotated log fills or runaway container stdout logs.

#### 5. Query kernel release details
```bash
ansible all -m command -a "uname -r"
```
- **Explanation**: Retrieves running Linux kernel version strings directly from sysfs/procfs.
- **Real-World Scenario**: Confirming kernel security patches (e.g., Dirty COW, zero-day CVEs) took effect across bare-metal instances post-reboot.

#### 6. Collect raw network listener sockets
```bash
ansible webservers -m shell -a "ss -tulpn | grep :443" -b
```
- **Explanation**: Runs socket statistics (`ss`) inside a shell environment to parse SSL port 443 listeners with root privilege (`-b`).
- **Command Breakdown**: `-m shell` enables the shell pipeline (`|`), and `-b` grants root privilege needed to view socket process names and PIDs.
- **Real-World Scenario**: Verifying HTTPS daemon binding and certificate reload across all ingress nodes after a TLS certificate renewal.

#### 7. Test external outbound egress
```bash
ansible all -m command -a "curl -sI https://example.com"
```
- **Explanation**: Executes a lightweight HTTP HEAD query (`-sI`) to validate external Internet routing and DNS egress.
- **Real-World Scenario**: Testing cloud NAT gateway migrations, security group egress rule updates, and enterprise firewall proxy modifications.

#### 8. Verify DNS resolution
```bash
ansible app -m command -a "getent hosts internal-api.corp"
```
- **Explanation**: Queries system Name Service Switch (NSS) libraries directly to resolve hostnames as seen by local system daemons.
- **Real-World Scenario**: Auditing split-horizon DNS routing failures or `/etc/resolv.conf` drift across regional clusters.

#### 9. Check current logged-in interactive sessions
```bash
ansible all -m command -a "who"
```
- **Explanation**: Returns active logged-in terminal sessions, TTY allocations, and remote login IP addresses.
- **Real-World Scenario**: Ensuring all engineers and operators have concluded their sessions prior to initiating an invasive maintenance reboot window.

#### 10. Track CPU core counts
```bash
ansible all -m shell -a "nproc"
```
- **Explanation**: Outputs number of active online processor cores available to the OS scheduler.
- **Real-World Scenario**: Hardware inventory auditing to dynamically tune worker thread configurations for Nginx, Gunicorn, or container runtimes.

---

### Category 2: File & Directory Management (`ansible.builtin.file`)

```mermaid
graph TD
    FILE_CMD["ansible ... -m file -a '...'"] --> CHECK_PATH{"Path exists?"}
    CHECK_PATH -- No & state=directory --> MKDIR["mkdir -p with specified mode/owner"]
    CHECK_PATH -- Yes & state=absent --> RM["rm -rf target"]
    CHECK_PATH -- Yes & state=directory --> CHMOD["Audit & idempotently chmod/chown"]
    CHECK_PATH -- No & state=touch --> TOUCH["Create 0-byte file"]
    CHECK_PATH -- Any & state=link --> LN["Create / update symbolic link"]
```

#### 11. Create a directory with permissions
```bash
ansible webservers -m file -a "path=/var/www/releases state=directory owner=nginx group=nginx mode=0755" -b
```
- **Explanation**: Ensures target directory path exists with defined octal POSIX permissions (`0755`) and ownership (`nginx:nginx`).
- **Command Breakdown**: `state=directory` ensures directory creation; `-b` escalates privileges to modify `/var/www/`.
- **Real-World Scenario**: Provisioning shared release directories for automated zero-downtime blue/green deployment pipelines.
- **Idempotency**: Strictly idempotent; returns `changed: false` if directory already matches mode and ownership.
```bash
# 🖥️ Terminal Screenshot: Creating Directory with Permissions
┌──(ansible@control-node)-[~/ansible-infra]
└─$ ansible webservers -m file -a "path=/var/www/releases state=directory owner=nginx group=nginx mode=0755" -b
web-01.infra.internal | CHANGED => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "changed": true,
    "gid": 1001,
    "group": "nginx",
    "mode": "0755",
    "owner": "nginx",
    "path": "/var/www/releases",
    "size": 4096,
    "state": "directory",
    "uid": 1001
}
```


#### 12. Delete stale directories recursively
```bash
ansible webservers -m file -a "path=/tmp/app_cache state=absent" -b
```
- **Explanation**: Idempotently removes a target file or entire directory tree. If path does not exist, returns `changed: false`.
- **Real-World Scenario**: Purging stuck or corrupted local application caches fleet-wide during an emergency release patch.

#### 13. Create a blank file (touch)
```bash
ansible webservers -m file -a "path=/var/www/maintenance.lock state=touch mode=0644" -b
```
- **Explanation**: Creates a 0-byte file if missing, or refreshes access and modification timestamps (`mtime`/`atime`).
- **Real-World Scenario**: Setting runtime maintenance flag files that instruct HAProxy or Nginx to serve an immediate 503 maintenance page.

#### 14. Delete a targeted lock file
```bash
ansible dbservers -m file -a "path=/var/run/mysqld/mysqld.pid state=absent" -b
```
- **Explanation**: Purges specific stale lock or PID files left behind following an abrupt server crash.
- **Real-World Scenario**: Clearing orphan PID locks preventing MySQL or MariaDB services from starting post-power-outage.

#### 15. Create a symbolic link
```bash
ansible webservers -m file -a "src=/var/www/build-v2.1 dest=/var/www/current state=link force=yes" -b
```
- **Explanation**: Atomically creates or flips a symbolic link pointing `dest` to `src`. With `force=yes`, existing destination symlinks are overwritten.
- **Real-World Scenario**: Executing instantaneous application rollouts or instant rollbacks across application nodes.

#### 16. Remove a symlink without deleting target directory
```bash
ansible webservers -m file -a "path=/var/www/current state=absent" -b
```
- **Explanation**: Safely unlinks the symbolic link without touching or deleting files in the target directory (`build-v2.1`).
- **Real-World Scenario**: Decoupling a deprecated deployment symlink prior to decommissioning an old release.

#### 17. Update file permissions and ownership in place
```bash
ansible all -m file -a "path=/etc/shadow mode=0000 owner=root group=root" -b
```
- **Explanation**: Enforces strict permission lockdowns (`0000`) and root ownership on sensitive OS password shadow files.
- **Real-World Scenario**: Hardening Linux server security to pass mandatory CIS Benchmark or SOC 2 compliance audits.

#### 18. Enforce directory mode recursively
```bash
ansible webservers -m file -a "path=/var/www/html recurse=yes owner=www-data group=www-data" -b
```
- **Explanation**: Walks the entire directory tree applying user and group ownership recursively across all files and subfolders.
- **Real-World Scenario**: Correcting file permission denial errors caused by rogue manual root uploads via SCP.

#### 19. Create hard link
```bash
ansible all -m file -a "src=/opt/scripts/backup.sh dest=/usr/local/bin/backup state=hard" -b
```
- **Explanation**: Generates a filesystem hard link sharing the identical underlying inode on disk.
- **Real-World Scenario**: Providing binary execution access across system PATH locations without exposing symlink resolution caveats in chroot jails.

#### 20. Touch file to trigger inotify triggers
```bash
ansible app -m file -a "path=/etc/app/reload.token state=touch"
```
- **Explanation**: Updates file timestamp headers without modifying file contents.
- **Real-World Scenario**: Signaling background file-watcher daemons (such as systemd `.path` units or inotify runners) to trigger a soft reload.

---

### Category 3: File Transfer & Distribution (`copy`, `fetch`)

```mermaid
graph LR
    subgraph Control_Node["Ansible Control Node"]
        SRC_FILE["Local File /src"]
        FETCH_DEST["Local Storage /tmp/diagnostics/"]
    end

    subgraph Managed_Node["Managed Target Node"]
        DEST_FILE["Remote Target /dest"]
        SRC_LOG["Remote Log /var/log/..."]
    end

    SRC_FILE -->|ansible -m copy (diff check + transfer)| DEST_FILE
    SRC_LOG -->|ansible -m fetch (pull to control node)| FETCH_DEST
```

#### 21. Copy a local configuration file to remote fleet
```bash
ansible webservers -m copy -a "src=/ops/nginx.conf dest=/etc/nginx/nginx.conf mode=0644 backup=yes" -b
```
- **Explanation**: Transfers file from control machine to remote hosts, applies permissions, and creates an automatic timestamped `.bak` if file differs.
- **Command Breakdown**: `backup=yes` prevents data loss by archiving existing remote file before replacement; `-b` escalates privilege.
- **Real-World Scenario**: Pushing critical hotfixes to reverse proxy configurations with automatic failback rollback files created on disk.

```bash
# 🖥️ Terminal Screenshot: Copying Configuration with Backup
┌──(ansible@control-node)-[~/ansible-infra]
└─$ ansible webservers -m copy -a "src=/ops/nginx.conf dest=/etc/nginx/nginx.conf mode=0644 backup=yes" -b
web-01.infra.internal | CHANGED => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "backup_file": "/etc/nginx/nginx.conf.2026-11-04@12:15:32~",
    "changed": true,
    "checksum": "d41d8cd98f00b204e9800998ecf8427e",
    "dest": "/etc/nginx/nginx.conf",
    "gid": 0,
    "group": "root",
    "mode": "0644",
    "owner": "root",
    "size": 2480,
    "state": "file",
    "uid": 0
}
```

#### 22. Inject text inline into a remote file
```bash
ansible all -m copy -a "content='Acquire::ForceIPv4 \"true\";\n' dest=/etc/apt/apt.conf.d/99force-ipv4 mode=0644" -b
```
- **Explanation**: Writes literal text content directly to a remote destination file without requiring a source file on the control machine.
- **Real-World Scenario**: Forcing IPv4 repo updates across the fleet when IPv6 routing is intermittently broken in upstream cloud datacenters.

#### 23. Fetch a remote diagnostic file back to the control machine
```bash
ansible dbservers -m fetch -a "src=/var/log/mysql/slow-query.log dest=/tmp/diagnostics/ flat=no" -b
```
- **Explanation**: Downloads files from remote targets to the control machine. With `flat=no`, files are organized neatly under `/tmp/diagnostics/<hostname>/`.
- **Real-World Scenario**: Collecting database slow-query logs from all database nodes into a centralized controller for indexing performance analysis.

#### 24. Fetch single flat file (rename directly)
```bash
ansible primary-db -m fetch -a "src=/etc/my.cnf dest=/tmp/primary-db-my.cnf flat=yes" -b
```
- **Explanation**: Downloads a single remote file and saves it directly to the exact destination file path without hostname subdirectories.
- **Real-World Scenario**: Pulling the primary database configuration file for local visual diffing against staging standards.

#### 25. Distribute a root CA certificate
```bash
ansible all -m copy -a "src=/certs/corp-root-ca.crt dest=/usr/local/share/ca-certificates/corp.crt mode=0644" -b
```
- **Explanation**: Distributes internal corporate root CA certificates to Linux system trusted certificate anchor directories.
- **Real-World Scenario**: Fleet-wide PKI root certificate rotation to prevent internal microservice and HTTPS proxy TLS handshake rejections.

#### 26. Deploy license keys
```bash
ansible app -m copy -a "src=/opt/licenses/license.jwt dest=/opt/app/license.jwt mode=0400 owner=app group=app" -b
```
- **Explanation**: Securely transfers application license tokens with restrictive read-only permissions (`0400`) restricted to the service account.
- **Real-World Scenario**: Emergency deployment of renewed enterprise software license files across all microservice instances prior to license expiry.

#### 27. Distribute static /etc/hosts mappings
```bash
ansible all -m copy -a "src=/opt/deploy/hosts dest=/etc/hosts mode=0644" -b
```
- **Explanation**: Overwrites `/etc/hosts` across all nodes with an authoritative mapping table.
- **Real-World Scenario**: Emergency mitigation during an upstream CoreDNS or Active Directory DNS outage by hardcoding critical database endpoints.

#### 28. Copy directories recursively
```bash
ansible webservers -m copy -a "src=/opt/dist/ dest=/var/www/dist/" -b
```
- **Explanation**: Recursively synchronizes all files, nested folders, and assets from the control node's `/opt/dist/` into `/var/www/dist/`.
- **Real-World Scenario**: Rapid distribution of pre-compiled front-end SPA artifacts (HTML, JS, CSS) to static web server pools.

#### 29. Render dynamic template-like strings directly with validation
```bash
ansible webservers -m copy -a "src=nginx.conf dest=/etc/nginx/nginx.conf validate='/usr/sbin/nginx -t -c %s'" -b
```
- **Explanation**: Copies file and executes the validation command (`nginx -t -c %s`) against the candidate file before committing it. If validation fails, changes are aborted.
- **Real-World Scenario**: Preventing broken Nginx syntax from taking down active production web servers during automated deployments.

#### 30. Validate sudoers file syntax before saving
```bash
ansible all -m copy -a "src=/ops/sudoers_devs dest=/etc/sudoers.d/devs validate='/usr/sbin/visudo -cf %s'" -b
```
- **Explanation**: Uses `visudo -cf %s` to validate syntax of sudoers rules before applying. Rejects corrupted configs that would lock administrators out.
- **Real-World Scenario**: Safeguarding against administrative lockout when automating privileged access delegation across a production fleet.

---

### Category 4: Package Management (`apt`, `yum`, `package`, `pip`)

#### 31. Install security packages via OS-agnostic package module
```bash
ansible all -m package -a "name=htop state=present" -b
```
- **Explanation**: Automatically discovers host package manager (APT on Debian/Ubuntu, DNF/YUM on RHEL/CentOS, Zypper on SUSE) and installs the package.
- **Real-World Scenario**: Installing standard diagnostic and troubleshooting utilities across a heterogeneous multi-cloud fleet.

#### 32. Update APT cache and install Nginx on Ubuntu/Debian
```bash
ansible webservers -m apt -a "name=nginx state=present update_cache=yes" -b
```
- **Explanation**: Executes the equivalent of `apt-get update && apt-get install nginx -y`. Ensures package is installed and cache is fresh.
- **Real-World Scenario**: Provisioning base web server software on freshly launched Ubuntu cloud compute instances.

#### 33. Upgrade all packages on Debian/Ubuntu systems
```bash
ansible webservers -m apt -a "upgrade=dist update_cache=yes" -b
```
- **Explanation**: Refreshes APT repository indices and executes full distribution upgrade (`apt-get dist-upgrade`), resolving dependency changes.
- **Real-World Scenario**: Performing monthly routine OS maintenance and patch baselining across staging clusters.

#### 34. Install packages via YUM/DNF on RHEL/Rocky/AlmaLinux
```bash
ansible dbservers -m yum -a "name=postgresql-server state=present" -b
```
- **Explanation**: Idempotently installs the designated RPM package using YUM/DNF.
- **Real-World Scenario**: Base database software provisioning on enterprise Red Hat Enterprise Linux servers.

#### 35. Pin and install a specific package version
```bash
ansible webservers -m yum -a "name=haproxy-2.4.17-1.el8 state=present" -b
```
- **Explanation**: Enforces exact version pinning, preventing unexpected breaking updates from bleeding-edge repository builds.
- **Real-World Scenario**: Guaranteeing software parity between staging and production load balancers.

#### 36. Ensure a package is completely removed
```bash
ansible all -m apt -a "name=apache2 state=absent purge=yes" -b
```
- **Explanation**: Uninstalls Apache package and purges all residual configuration files under `/etc/apache2`.
- **Real-World Scenario**: Decommissioning conflicting legacy web servers before migrating nodes to Nginx.

#### 37. Update only a specific package to the latest available
```bash
ansible all -m package -a "name=openssl state=latest" -b
```
- **Explanation**: Queries repositories and upgrades OpenSSL to the newest available release while leaving all other packages untouched.
- **Real-World Scenario**: Emergency fleet remediation in response to a critical OpenSSL zero-day vulnerability announcement.

#### 38. Clean package manager caches
```bash
ansible all -m apt -a "autoclean=yes autoremove=yes" -b
```
- **Explanation**: Executes `apt-get autoremove` to delete orphaned dependencies and `apt-get autoclean` to purge obsolete `.deb` archives.
- **Real-World Scenario**: Reclaiming disk space on small cloud virtual machines running low on root partition storage.

#### 39. Install Python modules via Pip
```bash
ansible app -m pip -a "name=requests version=2.31.0" -b
```
- **Explanation**: Invokes Python Pip package manager to install the specified version of the Requests library globally.
- **Real-World Scenario**: Provisioning Python library dependencies required by monitoring agents and maintenance scripts.

#### 40. Install Python module within a Virtual Environment
```bash
ansible app -m pip -a "name=flask virtualenv=/opt/app/venv" -b
```
- **Explanation**: Installs Flask inside an isolated virtual environment (`/opt/app/venv`), avoiding conflicts with OS system packages (PEP 668 compliance).
- **Real-World Scenario**: Updating application web frameworks safely without breaking operating system Python runtime tools.

---

### Category 5: Service & Process Management (`service`, `systemd`)

```mermaid
stateDiagram-v2
    [*] --> Stopped
    Stopped --> Started: state=started
    Started --> Stopped: state=stopped
    Started --> Started: state=restarted (PID cycles)
    Started --> Started: state=reloaded (SIGHUP / keep sockets)
    Started --> [*]
```

#### 41. Start a service
```bash
ansible webservers -m service -a "name=nginx state=started" -b
```
- **Explanation**: Checks systemd/SysV service state and issues start command if service is inactive. If already running, does nothing.
- **Real-World Scenario**: Restoring fallen web servers across the cluster following a hypervisor maintenance restart.

#### 42. Stop a service
```bash
ansible webservers -m service -a "name=apache2 state=stopped" -b
```
- **Explanation**: Idempotently halts service execution. If already inactive, returns `changed: false`.
- **Real-World Scenario**: Halting secondary web services before initiating a large database schema migration.

#### 43. Restart a service
```bash
ansible webservers -m service -a "name=nginx state=restarted" -b
```
- **Explanation**: Sends restart signal to systemd, cycling service PID. Always registers `changed: true`.
- **Real-World Scenario**: Applying major configuration updates or new binaries that require a clean process cycle.
```bash
# 🖥️ Terminal Screenshot: Service Restart Execution
┌──(ansible@control-node)-[~/ansible-infra]
└─$ ansible webservers -m service -a "name=nginx state=restarted" -b
web-01.infra.internal | CHANGED => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "changed": true,
    "name": "nginx",
    "state": "started",
    "status": {
        "ActiveEnterTimestampMonotonic": "29183921",
        "ActiveState": "active",
        "SubState": "running"
    }
}
```


#### 44. Reload a service gracefully without dropping connections
```bash
ansible webservers -m service -a "name=nginx state=reloaded" -b
```
- **Explanation**: Sends SIGHUP or invokes `systemctl reload` to reread configuration files without terminating worker processes or dropping client TCP sockets.
- **Real-World Scenario**: Hot-reloading TLS certificates or upstream balance blocks on live production reverse proxies.

#### 45. Enable service to start on boot
```bash
ansible all -m service -a "name=sshd enabled=yes" -b
```
- **Explanation**: Creates systemd target symlinks (`multi-user.target.wants/sshd.service`), ensuring daemon starts automatically upon system reboot.
- **Real-World Scenario**: Hardening server fleets to ensure SSH administrative access is guaranteed across power recovery events.

#### 46. Disable service from auto-starting on reboot
```bash
ansible all -m service -a "name=bluetooth enabled=no state=stopped" -b
```
- **Explanation**: Halts the service and deletes runlevel / systemd boot symlinks.
- **Real-World Scenario**: Disabling unneeded hardware daemons on cloud compute instances to minimize attack surface and reduce memory footprint.

#### 47. Reload systemd manager configuration (daemon-reload)
```bash
ansible all -m systemd -a "daemon_reload=yes" -b
```
- **Explanation**: Forces systemd init manager (PID 1) to scan and reload all unit files after `.service` unit additions or edits.
- **Real-World Scenario**: Registering newly deployed systemd service files before attempting to start them.

#### 48. Mask a service to prevent execution
```bash
ansible all -m systemd -a "name=cups masked=yes state=stopped" -b
```
- **Explanation**: Symlinks `/etc/systemd/system/cups.service` to `/dev/null`, rendering the service impossible to start manually or as a dependency.
- **Real-World Scenario**: Permanently disabling print services on production backend servers for security compliance.

#### 49. Kill runaway processes by name
```bash
ansible all -m shell -a "pkill -9 -f 'leaky_process.py'" -b
```
- **Explanation**: Uses shell module to execute `pkill -9`, dispatching SIGKILL to all processes matching the pattern.
- **Real-World Scenario**: Emergency termination of runaway data processing scripts causing CPU starvation across cluster worker nodes.

#### 50. Restart Docker service with a timeout
```bash
ansible docker_nodes -m systemd -a "name=docker state=restarted" -b -t 60
```
- **Explanation**: Issues systemd restart to Docker engine with an extended Ansible CLI socket timeout (`-t 60`) allowing containers to gracefully stop.
- **Real-World Scenario**: Recycling container runtimes during Docker daemon upgrade phases without premature connection timeouts.

---

### Category 6: User, Group & Security Administration (`user`, `group`, `authorized_key`)

```mermaid
graph TD
    USER_OP["ansible all -m user -a '...'"] --> CHECK_PASSWD{"User in /etc/passwd?"}
    CHECK_PASSWD -- No & state=present --> ADDUSER["useradd with UID, shell, groups"]
    CHECK_PASSWD -- Yes & state=absent --> DELUSER["userdel -r (purge home & mail)"]
    CHECK_PASSWD -- Yes & state=present --> MODUSER["usermod (append groups, lock password)"]
```

#### 51. Create a service account without shell access
```bash
ansible all -m user -a "name=deployer shell=/bin/false create_home=no system=yes" -b
```
- **Explanation**: Creates a system service account with login disabled (`/bin/false`) and no home directory creation.
- **Command Breakdown**: `system=yes` allocates a UID in the system UID range (< 1000).
- **Real-World Scenario**: Provisioning dedicated least-privilege daemon accounts for background runners and agents.

#### 52. Delete an offboarded user and remove home directory
```bash
ansible all -m user -a "name=jdoe state=absent remove=yes" -b
```
- **Explanation**: Removes the user account from `/etc/passwd` and `/etc/shadow`, and purges their `/home/jdoe` directory and mail spool (`remove=yes`).
- **Real-World Scenario**: Secure employee offboarding across the server fleet to revoke all residual file ownership.

#### 53. Add an existing user to supplementary groups
```bash
ansible all -m user -a "name=devops groups=docker,sudo append=yes" -b
```
- **Explanation**: Appends specified groups to user's secondary memberships. With `append=yes`, existing group memberships are safely preserved.
- **Real-World Scenario**: Granting Docker container deployment rights and sudo permissions to operations personnel.

#### 54. Create a POSIX system group
```bash
ansible all -m group -a "name=security_auditors gid=1500 state=present" -b
```
- **Explanation**: Creates a new group entry with an explicit GID (`1500`) across all nodes.
- **Real-World Scenario**: Enforcing deterministic GID alignment required for shared NFS mounts or cluster storage permissions.

#### 55. Remove a system group
```bash
ansible all -m group -a "name=contractors state=absent" -b
```
- **Explanation**: Idempotently deletes the group from `/etc/group`.
- **Real-World Scenario**: Decommissioning deprecated project permissions groups upon contract conclusion.

#### 56. Inject an engineer's SSH public key
```bash
ansible all -m authorized_key -a "user=ubuntu state=present key='ssh-ed25519 AAAAC3Nz... dev@corp'" -b
```
- **Explanation**: Appends the SSH public key into `~ubuntu/.ssh/authorized_keys`, ensuring correct directory and file permissions (`0700` and `0600`).
- **Real-World Scenario**: Emergency access provisioning for incident responders during an on-call security triage.

```bash
# 🖥️ Terminal Screenshot: Injecting SSH Authorized Key
┌──(ansible@control-node)-[~/ansible-infra]
└─$ ansible all -m authorized_key -a "user=ubuntu state=present key='ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIExampleKey dev@corp'" -b
web-01.infra.internal | CHANGED => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "changed": true,
    "exclusive": false,
    "key": "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIExampleKey dev@corp",
    "key_options": null,
    "manage_dir": true,
    "path": "/home/ubuntu/.ssh/authorized_keys",
    "state": "present",
    "user": "ubuntu",
    "validate_certs": true
}
```

#### 57. Revoke an engineer's SSH public key fleet-wide
```bash
ansible all -m authorized_key -a "user=ubuntu state=absent key='ssh-ed25519 AAAAC3Nz... dev@corp'" -b
```
- **Explanation**: Scans `authorized_keys` and removes the exact matching public key entry while preserving other authorized keys.
- **Real-World Scenario**: Instant credential revocation following a lost engineer laptop or compromised SSH private key.

#### 58. Expire a user account password
```bash
ansible all -m command -a "chage -d 0 tempuser" -b
```
- **Explanation**: Sets last password change timestamp to epoch 0, immediately forcing the user to change password on next interactive login.
- **Real-World Scenario**: Distributing temporary access credentials while ensuring users select their own secrets immediately.

#### 59. Lock user account password
```bash
ansible all -m user -a "name=baduser password_lock=yes" -b
```
- **Explanation**: Prepends a `!` character to the password hash in `/etc/shadow`, disabling password-based authentication while retaining the account on disk.
- **Real-World Scenario**: Rapid temporary suspension of accounts flagged for anomalous behavioral activity.

#### 60. Lock down sudoers for a specific group
```bash
ansible all -m copy -a "content='%devops ALL=(ALL) NOPASSWD: /usr/bin/systemctl restart nginx\n' dest=/etc/sudoers.d/nginx_sudo mode=0440 validate='/usr/sbin/visudo -cf %s'" -b
```
- **Explanation**: Deploys a least-privilege sudoers drop-in file allowing the `devops` group to restart Nginx without password prompts.
- **Real-World Scenario**: Granting targeted operational rights without exposing unrestricted full root access.

---

### Category 7: Storage, Filesystems & Line Modifications (`lineinfile`, `mount`, `sysctl`)

#### 61. Append or replace a line using lineinfile
```bash
ansible all -m lineinfile -a "path=/etc/environment line='ENVIRONMENT=production' state=present" -b
```
- **Explanation**: Ensures the line exists in `/etc/environment`. If present, leaves it untouched; if absent, appends it.
- **Real-World Scenario**: Setting global environment variables for application runtime profiling.

#### 62. Enforce regex line replacement
```bash
ansible all -m lineinfile -a "path=/etc/ssh/sshd_config regexp='^#?PermitRootLogin' line='PermitRootLogin no'" -b
```
- **Explanation**: Searches for lines matching the regex `^#?PermitRootLogin` and replaces them with `PermitRootLogin no`.
- **Real-World Scenario**: Enforcing SSH security baselines by forbidding direct root SSH logins across all servers.
```bash
# 🖥️ Terminal Screenshot: Enforcing Regex Line Replacement in SSH Config
┌──(ansible@control-node)-[~/ansible-infra]
└─$ ansible all -m lineinfile -a "path=/etc/ssh/sshd_config regexp='^#?PermitRootLogin' line='PermitRootLogin no'" -b
web-01.infra.internal | CHANGED => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "backup": "",
    "changed": true,
    "msg": "line replaced"
}
```


#### 63. Comment out a configuration line
```bash
ansible dbservers -m lineinfile -a "path=/etc/mongod.conf regexp='^bindIp:' line='#bindIp: 127.0.0.1'" -b
```
- **Explanation**: Searches for the active `bindIp` directive and comments it out.
- **Real-World Scenario**: Reconfiguring MongoDB to listen across multiple private network interfaces.

#### 64. Remove lines matching a regex pattern
```bash
ansible all -m lineinfile -a "path=/etc/sudoers regexp='^alice.*' state=absent" -b
```
- **Explanation**: Scans `/etc/sudoers` and deletes any lines beginning with `alice`.
- **Real-World Scenario**: Cleaning obsolete legacy individual sudo grants directly from core configuration files.

#### 65. Mount an NFS volume
```bash
ansible storage_clients -m mount -a "path=/mnt/shared src=10.0.0.50:/nfs/data fstype=nfs opts=rw,sync state=mounted" -b
```
- **Explanation**: Adds the NFS mount specification to `/etc/fstab` and immediately executes `mount /mnt/shared`.
- **Real-World Scenario**: Mounting shared storage volumes across application worker nodes.

#### 66. Unmount and remove filesystem mount from fstab
```bash
ansible storage_clients -m mount -a "path=/mnt/shared state=absent" -b
```
- **Explanation**: Unmounts `/mnt/shared` and strips the corresponding entry from `/etc/fstab`.
- **Real-World Scenario**: Decommissioning legacy NFS storage arrays cleanly without leaving dead mounts on reboot.

#### 67. Format a partition with ext4
```bash
ansible all -m filesystem -a "fstype=ext4 dev=/dev/nvme1n1" -b
```
- **Explanation**: Idempotently formats raw block device `/dev/nvme1n1` with ext4. Skips formatting if an existing filesystem is found.
- **Real-World Scenario**: Initializing newly attached secondary cloud EBS/block volumes before mounting.

#### 68. Expand an ext4 filesystem online
```bash
ansible all -m command -a "resize2fs /dev/sda1" -b
```
- **Explanation**: Expands the ext4 filesystem online to consume newly expanded underlying virtual disk capacity.
- **Real-World Scenario**: Completing volume size increases after cloud storage volume resizing.

#### 69. Increase Linux Swappiness dynamically
```bash
ansible dbservers -m sysctl -a "name=vm.swappiness value='10' state=present reload=yes" -b
```
- **Explanation**: Writes `vm.swappiness=10` into `/etc/sysctl.conf` and immediately executes `sysctl -p` live.
- **Real-World Scenario**: Optimizing database memory performance by discouraging active process memory from swapping to disk.

#### 70. Increase system file descriptor limits
```bash
ansible webservers -m sysctl -a "name=fs.file-max value='2097152' state=present reload=yes" -b
```
- **Explanation**: Sets Linux kernel-level system-wide file descriptor limit to ~2 million files.
- **Real-World Scenario**: High-concurrency performance tuning for reverse proxies handling hundreds of thousands of simultaneous connections.

---

### Category 8: Automation, Cron & Git Operations (`cron`, `git`)

#### 71. Create a recurring backup cron job
```bash
ansible dbservers -m cron -a "name='Nightly DB Backup' hour=2 minute=0 job='/usr/local/bin/pg_dumpall.sh > /dev/null 2>&1'" -b
```
- **Explanation**: Inserts a named cron entry into the crontab spool scheduled for 02:00 UTC daily.
- **Real-World Scenario**: Automating off-peak database backups across all database instances.
```bash
# 🖥️ Terminal Screenshot: Scheduling Recurring Cron Job
┌──(ansible@control-node)-[~/ansible-infra]
└─$ ansible dbservers -m cron -a "name='Nightly DB Backup' hour=2 minute=0 job='/usr/local/bin/pg_dumpall.sh > /dev/null 2>&1'" -b
db-01.infra.internal | CHANGED => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "changed": true,
    "envs": [],
    "jobs": [
        "Nightly DB Backup"
    ]
}
```


#### 72. Remove a cron job cleanly
```bash
ansible dbservers -m cron -a "name='Nightly DB Backup' state=absent" -b
```
- **Explanation**: Identifies the specific named cron block and purges it without disturbing other scheduled jobs.
- **Real-World Scenario**: Decommissioning obsolete cron jobs cleanly during infrastructure refactoring.

#### 73. Run a cron job at system reboot (@reboot)
```bash
ansible all -m cron -a "name='Start telemetry daemon' special_time=reboot job='/opt/telemetry/agent.sh'" -b
```
- **Explanation**: Uses special cron alias `@reboot` to trigger a script upon operating system startup.
- **Real-World Scenario**: Launching legacy telemetry or monitoring agents on non-systemd instances.

#### 74. Clone a Git repository
```bash
ansible webservers -m git -a "repo=https://github.com/example/site.git dest=/var/www/site version=main"
```
- **Explanation**: Clones the Git repository into `/var/www/site` and checks out the `main` branch.
- **Real-World Scenario**: Bootstrapping web nodes with application source code.

#### 75. Force checkout git working copy
```bash
ansible webservers -m git -a "repo=https://github.com/example/site.git dest=/var/www/site version=v1.4 force=yes"
```
- **Explanation**: Discards local untracked or modified files and forcibly checks out release tag `v1.4`.
- **Real-World Scenario**: Restoring clean Git repositories across production nodes after accidental manual edits.

#### 76. Pull specific commit hash for hotfixes
```bash
ansible app -m git -a "repo=git@gitlab.corp:app.git dest=/opt/app version=a1b2c3d key_file=/root/.ssh/id_rsa" -b
```
- **Explanation**: Uses an SSH deployment key to clone a private repository and pin the checkout to an immutable Git SHA.
- **Real-World Scenario**: Deploying audited, immutable hotfix commits during an active incident response.

#### 77. Pause an existing cron task without deleting it
```bash
ansible all -m cron -a "name='Nightly DB Backup' disabled=yes job='/usr/local/bin/pg_dumpall.sh'" -b
```
- **Explanation**: Comments out the cron entry in crontab with `#Ansible: Nightly DB Backup`.
- **Real-World Scenario**: Temporarily suspending automated jobs during scheduled maintenance windows.

#### 78. Execute cron job every 15 minutes
```bash
ansible all -m cron -a "name='Log cleaner' minute='*/15' job='/usr/local/bin/clean_tmp.sh'" -b
```
- **Explanation**: Configures cron to trigger the maintenance cleanup script every 15 minutes.
- **Real-World Scenario**: Preventing disk space exhaustion by routinely clearing transient `/tmp` files.

#### 79. Create an hourly sync cron
```bash
ansible app -m cron -a "name='S3 Sync' special_time=hourly job='/usr/bin/aws s3 sync /data s3://bucket-backup'"
```
- **Explanation**: Utilizes the `special_time=hourly` cron macro to execute S3 folder synchronization.
- **Real-World Scenario**: Syncing local user upload directories to AWS S3 storage buckets.

#### 80. Purge all cron jobs for a specific user
```bash
ansible all -m file -a "path=/var/spool/cron/crontabs/tempuser state=absent" -b
```
- **Explanation**: Deletes the crontab file belonging to `tempuser` from system spool.
- **Real-World Scenario**: Clearing residual cron tasks when deactivating temporary user accounts.

---

### Category 9: Networking, Firewall & Security Operations (`ufw`, `firewalld`, `iptables`)

```mermaid
graph TD
    NET_CMD["ansible ... -m ufw / firewalld / iptables"] --> DETECT_FW{"Firewall System"}
    DETECT_FW -- Debian/Ubuntu --> UFW["UFW Rule Adjustment (iptables backend)"]
    DETECT_FW -- RHEL/CentOS --> FIREWALLD["Firewalld D-Bus Interface (nftables backend)"]
    DETECT_FW -- Low-level Linux --> IPTABLES["Direct Kernel Netfilter Table Flush / Drop"]
```

#### 81. Open port 80 on Ubuntu/Debian via UFW
```bash
ansible webservers -m ufw -a "port=80 proto=tcp rule=allow" -b
```
- **Explanation**: Configures Ubuntu Uncomplicated Firewall (UFW) to permit inbound TCP connections on port 80.
- **Real-World Scenario**: Opening HTTP ingress traffic during web node provisioning.
```bash
# 🖥️ Terminal Screenshot: Allowing Inbound Port via UFW
┌──(ansible@control-node)-[~/ansible-infra]
└─$ ansible webservers -m ufw -a "port=80 proto=tcp rule=allow" -b
web-01.infra.internal | CHANGED => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "changed": true,
    "msg": "Rule added"
}
```


#### 82. Deny inbound access from specific CIDR via UFW
```bash
ansible webservers -m ufw -a "rule=deny from=203.0.113.0/24" -b
```
- **Explanation**: Inserts an immediate drop rule in UFW blocking all incoming packets originating from `203.0.113.0/24`.
- **Real-World Scenario**: Rapid mitigation of brute-force attacks or suspicious scanning activity.

#### 83. Enable UFW service and enforce default deny
```bash
ansible webservers -m ufw -a "state=enabled default=deny direction=incoming" -b
```
- **Explanation**: Enables UFW on boot and enforces zero-trust default-deny on all incoming network traffic.
- **Real-World Scenario**: Initial security hardening step when commissioning raw public cloud virtual machines.

#### 84. Open HTTPS permanently on RHEL via Firewalld
```bash
ansible webservers -m firewalld -a "service=https permanent=yes state=enabled immediate=yes" -b
```
- **Explanation**: Configures firewalld to allow HTTPS in the active zone and writes the rule permanently to disk.
- **Real-World Scenario**: Permitting SSL/TLS traffic across Red Hat Enterprise Linux nodes.

#### 85. Open custom application port on Firewalld
```bash
ansible app -m firewalld -a "port=8080/tcp permanent=yes state=enabled immediate=yes" -b
```
- **Explanation**: Opens TCP port 8080 in runtime and persistent firewalld tables.
- **Real-World Scenario**: Permitting traffic to internal microservice API listeners.

#### 86. Close exposed administrative port via Firewalld
```bash
ansible all -m firewalld -a "port=9090/tcp permanent=yes state=disabled immediate=yes" -b
```
- **Explanation**: Disables port 9090 across runtime and permanent firewalld configurations.
- **Real-World Scenario**: Shutting down Prometheus dashboard port accidentally exposed to external interfaces.

#### 87. Flush all iptables firewall rules
```bash
ansible all -m iptables -a "flush=yes" -b
```
- **Explanation**: Clears all active packet filtering chains across Linux netfilter tables.
- **Real-World Scenario**: Resetting corrupted or locked packet filtering rules during deep network connectivity troubleshooting.

#### 88. Drop incoming ICMP ping packets
```bash
ansible all -m iptables -a "chain=INPUT protocol=icmp jump=DROP" -b
```
- **Explanation**: Injects an iptables kernel rule dropping all external ICMP ping requests.
- **Real-World Scenario**: Obscuring server responsiveness from automated public Internet scanners.

#### 89. Verify active network listening sockets
```bash
ansible all -m command -a "netstat -tuln"
```
- **Explanation**: Displays active TCP/UDP sockets listening across all network interfaces.
- **Real-World Scenario**: Auditing for rogue or unexpected listening ports across newly provisioned base images.

#### 90. Test latency/jitter between servers and an internal gateway
```bash
ansible all -m command -a "ping -c 3 10.0.0.1"
```
- **Explanation**: Executes 3 ICMP ping packets from managed nodes to their internal default gateway.
- **Real-World Scenario**: Identifying network degradation, high latency, or packet drops across racks or availability zones.

---

### Category 10: System Power, Facts, Shell & Execution Control (`reboot`, `setup`, `async_status`)

```mermaid
sequenceDiagram
    autonumber
    participant C as Control Node
    participant T as Target Host

    Note over C,T: Asynchronous Job Execution (-B 3600 -P 0)
    C->>T: Dispatch long-running command (/usr/local/bin/heavy_backup.sh)
    T-->>C: Return Job ID (jid: 1234567890.12345) & disconnect immediately
    Note over C: Control node executes other tasks or frees pipeline
    C->>T: Query async_status (jid: 1234567890.12345)
    T-->>C: Return status: finished: 1, return code: 0, stdout
```

#### 91. Reboot all nodes safely with wait-for-reconnect
```bash
ansible all -m reboot -a "reboot_timeout=600 pre_reboot_delay=5" -b
```
- **Explanation**: Instructs the target OS to reboot, disconnects cleanly, and waits for SSH to return healthy before moving to the next node.
- **Real-World Scenario**: Safely cycling server nodes following quarterly security kernel patching.

#### 92. Asynchronous background execution (fire-and-forget)
```bash
ansible all -m command -a "/usr/local/bin/heavy_backup.sh" -B 3600 -P 0 -b
```
- **Explanation**: Launches a background job with a 1-hour timeout (`-B 3600`) and disconnects immediately (`-P 0`) without waiting for completion.
- **Real-World Scenario**: Triggering long-running storage compaction or database dumps without keeping an interactive SSH session open.

#### 93. Check status of an asynchronous background job
```bash
ansible all -m async_status -a "jid=1234567890.12345"
```
- **Explanation**: Queries the target host for job completion, exit status, and captured output using the returned Job ID (`jid`).
- **Real-World Scenario**: Checking whether background maintenance jobs launched earlier completed successfully.

```bash
# 🖥️ Terminal Screenshot: Checking Asynchronous Status
┌──(ansible@control-node)-[~/ansible-infra]
└─$ ansible all -m async_status -a "jid=1234567890.12345"
db-01.infra.internal | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "ansible_job_id": "1234567890.12345",
    "changed": false,
    "finished": 1,
    "rc": 0,
    "results_file": "/root/.ansible_async/1234567890.12345",
    "started": 1,
    "stderr": "",
    "stdout": "Database backup completed successfully in 842 seconds."
}
```

#### 94. Gather and view OS hardware facts
```bash
ansible webservers -m setup -a "filter=ansible_distribution*"
```
- **Explanation**: Uses the `setup` module to query Ansible's internal fact discovery engine, returning distribution, version, and release details.
- **Real-World Scenario**: Identifying legacy Ubuntu 20.04 instances in an environment undergoing migration to 24.04 LTS.

#### 95. Inspect memory facts directly from setup
```bash
ansible dbservers -m setup -a "filter=ansible_memtotal_mb"
```
- **Explanation**: Queries system facts directly for total RAM allocation without running external shell commands.
- **Real-World Scenario**: Capacity planning and license calculation based on exact RAM allocations.

#### 96. Gather IPv4 network address facts
```bash
ansible all -m setup -a "filter=ansible_default_ipv4"
```
- **Explanation**: Collects default gateway, primary network interface, and active IP address facts.
- **Real-World Scenario**: Exporting authoritative IP addressing schemes across AWS, Azure, and bare-metal environments.

#### 97. Execute multi-step shell pipeline
```bash
ansible webservers -m shell -a "grep '500' /var/log/nginx/access.log | awk '{print \$1}' | sort | uniq -c | sort -nr | head -n 10" -b
```
- **Explanation**: Uses the `shell` module to execute pipelines (`|`), awk parsing, sorting, and deduplication with root privileges.
- **Real-World Scenario**: Parsing production web logs during an outage to identify client IPs encountering the highest volume of 500 errors.

#### 98. Dry-run a configuration change (Check Mode)
```bash
ansible webservers -m service -a "name=nginx state=started" -C -b
```
- **Explanation**: Runs in Check Mode (`-C`), predicting whether changes would be made without altering target state.
- **Real-World Scenario**: Auditing servers to detect configuration drift from desired baseline without impacting running services.
```bash
# 🖥️ Terminal Screenshot: Dry-Run Check Mode Audit
┌──(ansible@control-node)-[~/ansible-infra]
└─$ ansible webservers -m service -a "name=nginx state=started" -C -b
web-01.infra.internal | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "changed": false,
    "name": "nginx",
    "state": "started"
}
```


#### 99. Throttle concurrent execution (Forks)
```bash
ansible all -m ping -f 50
```
- **Explanation**: Overrides the default 5-worker thread limit to run parallel operations across 50 nodes simultaneously.
- **Real-World Scenario**: Reducing execution time from minutes to seconds across large server inventories.

#### 100. Emergency system poweroff
```bash
ansible lab_hosts -m command -a "/sbin/poweroff" -b
```
- **Explanation**: Sends an immediate ACPI shutdown signal to managed machines.
- **Real-World Scenario**: Emergency server shutdown in response to datacenter cooling failures or UPS power loss.

---

## 8. Production-Ready Playbook & Modular Role Framework

```mermaid
graph TD
    SITE["site.yml (Master Playbook)"] --> COMMON["Role: common (tags: common, base)"]
    SITE --> WEBSERVER["Role: webserver (tags: web, app)"]

    COMMON --> T_MAIN["tasks/main.yml"]
    T_MAIN --> PKG["packages.yml"]
    T_MAIN --> USR["users.yml"]
    T_MAIN --> SEC["security.yml"]
    T_MAIN --> SYS["storage_sysctl.yml"]
    T_MAIN --> MNT["maintenance.yml"]

    SEC -.->|notify| H_SSHD["handlers: Restart sshd"]
    SEC -.->|notify| H_UFW["handlers: Reload ufw"]
    SYS -.->|notify| H_SYS["handlers: Reload sysctl"]

    WEBSERVER --> W_MAIN["tasks/main.yml (Nginx install, dirs, service)"]
    W_MAIN -.->|notify| W_H["handlers: Reload nginx"]
```

### 8.1 Directory Structure

```text
ansible-infra/  
├── ansible.cfg  
├── inventory/  
│   ├── hosts.ini  
│   └── group_vars/  
│       ├── all.yml  
│       └── webservers.yml  
├── site.yml  
└── roles/  
    ├── common/  
    │   ├── defaults/  
    │   │   └── main.yml  
    │   ├── handlers/  
    │   │   └── main.yml  
    │   └── tasks/  
    │       ├── main.yml  
    │       ├── packages.yml  
    │       ├── users.yml  
    │       ├── security.yml  
    │       ├── storage_sysctl.yml  
    │       └── maintenance.yml  
    └── webserver/  
        ├── handlers/  
        │   └── main.yml  
        └── tasks/  
            └── main.yml  
```

---

### 8.2 Base Configuration & Inventory

#### `ansible.cfg`
```ini
[defaults]  
inventory           = ./inventory/hosts.ini  
roles_path          = ./roles  
remote_user         = ubuntu  
host_key_checking   = False  
forks               = 25  
gathering           = smart  
fact_caching        = jsonfile  
fact_caching_connection = /tmp/ansible_fact_cache  
fact_caching_timeout     = 86400  
retry_files_enabled      = False  
stdout_callback     = yaml  
  
[privilege_escalation]  
become              = True  
become_method       = sudo  
become_user         = root  
become_ask_pass     = False  
  
[ssh_connection]  
pipelining          = True  
control_path        = /tmp/ansible-ssh-%%h-%%p-%%r  
ssh_args            = -o ControlMaster=auto -o ControlPersist=60s  
```

#### `inventory/hosts.ini`
```ini
[webservers]  
web-01.infra.internal ansible_host=10.0.1.10  
web-02.infra.internal ansible_host=10.0.1.11  
  
[dbservers]  
db-01.infra.internal  ansible_host=10.0.2.10  
  
[all:children]  
webservers  
dbservers  
```

---

### 8.3 Group Variables (`inventory/group_vars/all.yml`)

```yaml
---  
# Environment & Common Config  
app_environment: "production"  
  
# Essential baseline packages  
common_packages:  
  - htop  
  - curl  
  - git  
  - tar  
  - ufw  
  - ca-certificates  
  - fail2ban  
  
# Accounts to enforce  
manage_users:  
  - name: deployer  
    shell: /bin/bash  
    groups: "sudo"  
    ssh_key: "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIExampleKey1234567890 deployer@infra"  
    state: present  
  
# Sysctl parameters  
sysctl_settings:  
  vm.swappiness: "10"  
  fs.file-max: "2097152"  
  net.core.somaxconn: "65535"  
  
# Firewall ports (UFW)  
firewall_allowed_tcp_ports:  
  - "22"  
  - "80"  
  - "443"  
```

---

### 8.4 Master Playbook (`site.yml`)

```yaml
---  
- name: Apply Base System Hardening & Setup  
  hosts: all  
  become: true  
  roles:  
    - role: common  
      tags: [common, base]  
  
- name: Provision Application Web Nodes  
  hosts: webservers  
  become: true  
  roles:  
    - role: webserver  
      tags: [web, app]  
```

---

### 8.5 `common` Role Implementation

#### `roles/common/defaults/main.yml`
```yaml
---  
common_packages: []  
manage_users: []  
sysctl_settings: {}  
firewall_allowed_tcp_ports:  
  - "22"  
```

#### `roles/common/handlers/main.yml`
```yaml
---  
- name: Restart sshd  
  ansible.builtin.service:  
    name: sshd  
    state: restarted  
  
- name: Reload ufw  
  ansible.builtin.ufw:  
    state: reloaded  
  
- name: Reload sysctl  
  ansible.builtin.command:  
    cmd: sysctl --system  
```

#### `roles/common/tasks/main.yml`
```yaml
---  
- name: Include package tasks  
  ansible.builtin.import_tasks: packages.yml  
  tags: packages  
  
- name: Include user management tasks  
  ansible.builtin.import_tasks: users.yml  
  tags: users  
  
- name: Include security and SSH hardening  
  ansible.builtin.import_tasks: security.yml  
  tags: security  
  
- name: Include sysctl tuning  
  ansible.builtin.import_tasks: storage_sysctl.yml  
  tags: sysctl  
  
- name: Include system maintenance routines  
  ansible.builtin.import_tasks: maintenance.yml  
  tags: maintenance  
```

#### `roles/common/tasks/packages.yml`
```yaml
---  
- name: Update apt cache (Debian/Ubuntu)  
  ansible.builtin.apt:  
    update_cache: true  
    cache_valid_time: 3600  
  when: ansible_os_family == "Debian"  
  
- name: Install baseline system packages  
  ansible.builtin.package:  
    name: "{{ common_packages }}"  
    state: present  
```

#### `roles/common/tasks/users.yml`
```yaml
---  
- name: Ensure baseline deployment groups exist  
  ansible.builtin.group:  
    name: devops  
    gid: 1500  
    state: present  
  
- name: Provision standard system accounts  
  ansible.builtin.user:  
    name: "{{ item.name }}"  
    shell: "{{ item.shell }}"  
    groups: "{{ item.groups }}"  
    append: true  
    create_home: true  
    state: "{{ item.state }}"  
  loop: "{{ manage_users }}"  
  
- name: Authorize SSH keys for users  
  ansible.builtin.authorized_key:  
    user: "{{ item.name }}"  
    key: "{{ item.ssh_key }}"  
    state: present  
  loop: "{{ manage_users }}"  
  when: item.ssh_key is defined and item.state == 'present'  
```

#### `roles/common/tasks/security.yml`
```yaml
---  
- name: Harden SSH daemon configuration  
  ansible.builtin.lineinfile:  
    path: /etc/ssh/sshd_config  
    regexp: "{{ item.regexp }}"  
    line: "{{ item.line }}"  
    validate: "/usr/sbin/sshd -t -f %s"  
  loop:  
    - { regexp: '^#?PermitRootLogin', line: 'PermitRootLogin no' }  
    - { regexp: '^#?PasswordAuthentication', line: 'PasswordAuthentication no' }  
  notify: Restart sshd  
  
- name: Set global environment release banner  
  ansible.builtin.lineinfile:  
    path: /etc/environment  
    regexp: '^ENVIRONMENT='  
    line: "ENVIRONMENT={{ app_environment }}"  
  
- name: Configure UFW default policies  
  ansible.builtin.ufw:  
    direction: incoming  
    default: deny  
    state: enabled  
  when: ansible_os_family == "Debian"  
  
- name: Open designated ports in firewall  
  ansible.builtin.ufw:  
    rule: allow  
    port: "{{ item }}"  
    proto: tcp  
  loop: "{{ firewall_allowed_tcp_ports }}"  
  notify: Reload ufw  
  when: ansible_os_family == "Debian"  
```

#### `roles/common/tasks/storage_sysctl.yml`
```yaml
---  
- name: Apply kernel performance sysctl parameters  
  ansible.posix.sysctl:  
    name: "{{ item.key }}"  
    value: "{{ item.value }}"  
    sysctl_set: true  
    state: present  
    reload: true  
  loop: "{{ sysctl_settings | dict2items }}"  
```

#### `roles/common/tasks/maintenance.yml`
```yaml
---  
- name: Schedule weekly log and artifact cleanup cron  
  ansible.builtin.cron:  
    name: "Purge stale temporary files"  
    minute: "0"  
    hour: "3"  
    weekday: "0"  
    job: "find /tmp -type f -atime +10 -delete > /dev/null 2>&1"  
  
- name: Ensure systemd journal storage is capped  
  ansible.builtin.lineinfile:  
    path: /etc/systemd/journald.conf  
    regexp: '^#?SystemMaxUse='  
    line: 'SystemMaxUse=500M'  
```

---

### 8.6 `webserver` Role Implementation

#### `roles/webserver/handlers/main.yml`
```yaml
---  
- name: Reload nginx  
  ansible.builtin.service:  
    name: nginx  
    state: reloaded  
```

#### `roles/webserver/tasks/main.yml`
```yaml
---  
- name: Install Nginx server  
  ansible.builtin.package:  
    name: nginx  
    state: present  
  
- name: Ensure release root directories exist  
  ansible.builtin.file:  
    path: "{{ item }}"  
    state: directory  
    owner: www-data  
    group: www-data  
    mode: '0755'  
  loop:  
    - /var/www/releases  
    - /var/www/shared  
  
- name: Enable and ensure Nginx service is running  
  ansible.builtin.service:  
    name: nginx  
    enabled: true  
    state: started  
```

---

### 8.7 Execution & Verification Commands

```bash
# 1. Syntax check  
ansible-playbook -i inventory/hosts.ini site.yml --syntax-check  
  
# 2. Check mode (Dry run)  
ansible-playbook -i inventory/hosts.ini site.yml --check --diff  
  
# 3. Targeted execution using tags (e.g., only security & firewall updates)  
ansible-playbook -i inventory/hosts.ini site.yml --tags "security"  
  
# 4. Full deployment running 25 parallel workers  
ansible-playbook -i inventory/hosts.ini site.yml  
```

**Command Explanations:**
- `--syntax-check`: Parses all YAML files, jinja syntax, and task structures without opening network connections.
- `--check --diff`: Predicts mutations against target systems and prints unified diffs of file changes.
- `--tags "security"`: Executes only tasks annotated with the specified tag, skipping all other role tasks.
- `site.yml`: Master playbook orchestrating roles across host groups.

---

## 9. Multi-Environment Orchestration & Multi-Vault Architecture

```mermaid
graph TD
    CLI["ansible-playbook -i inventories/production site.yml"] --> CFG["ansible.cfg (vault_identity_list)"]
    CFG --> PASS_P[".vault_pass_production"]
    PASS_P --> DEC_P["Decrypt production/vault.yml"]
    DEC_P --> RUN_P["Inject runtime secrets into tasks"]
```

### 9.1 Multi-Environment Layout

```text
ansible-infra/  
├── .vault_pass_staging               # Local-only (gitignored)  
├── .vault_pass_production            # Local-only (gitignored)  
├── .gitignore  
├── ansible.cfg  
├── site.yml  
├── inventories/  
│   ├── staging/  
│   │   ├── hosts.ini  
│   │   └── group_vars/  
│   │       ├── all/  
│   │       │   ├── vars.yml          # Plaintext staging variables  
│   │       │   └── vault.yml         # Encrypted staging secrets  
│   │       └── webservers.yml  
│   └── production/  
│       ├── hosts.ini  
│       └── group_vars/  
│           ├── all/  
│           │   ├── vars.yml          # Plaintext prod variables  
│           │   └── vault.yml         # Encrypted prod secrets  
│           └── webservers.yml  
└── roles/  
    └── ...  
```

---

### 9.2 Multi-Vault Configuration (`ansible.cfg`)

```ini
[defaults]  
roles_path               = ./roles  
forks                    = 25  
stdout_callback          = yaml  
vault_identity_list      = staging@.vault_pass_staging, production@.vault_pass_production  
  
[privilege_escalation]  
become                   = True  
become_method            = sudo  
  
[ssh_connection]  
pipelining               = True  
```

#### `.gitignore`
```gitignore
.vault_pass*  
*.retry  
/tmp/ansible*  
```

---

### 9.3 Inventory Segmentation

#### `inventories/staging/hosts.ini`
```ini
[webservers]  
web-staging-01.infra.internal ansible_host=10.10.1.10  
  
[dbservers]  
db-staging-01.infra.internal  ansible_host=10.10.2.10  
```

#### `inventories/production/hosts.ini`
```ini
[webservers]  
web-prod-01.infra.internal ansible_host=10.20.1.10  
web-prod-02.infra.internal ansible_host=10.20.1.11  
  
[dbservers]  
db-prod-01.infra.internal  ansible_host=10.20.2.10  
```

---

### 9.4 Splitting Plaintext vs. Encrypted Variables

#### `inventories/staging/group_vars/all/vars.yml`
```yaml
---  
app_environment: "staging"  
log_level: "debug"  
app_port: 8080  
  
# Map plaintext names to encrypted variables from vault.yml  
db_username: "{{ vault_staging_db_username }}"  
db_password: "{{ vault_staging_db_password }}"  
api_secret:  "{{ vault_staging_api_secret }}"  
```

#### Creating & Encrypting Staging Secrets
```bash
ansible-vault create --encrypt-vault-id staging inventories/staging/group_vars/all/vault.yml
```

Decrypted content:
```yaml
---  
vault_staging_db_username: "staging_user"  
vault_staging_db_password: "stg_super_secret_db_pass_123"  
vault_staging_api_secret: "stg_jwt_secret_token_abc"  
```

#### `inventories/production/group_vars/all/vars.yml`
```yaml
---  
app_environment: "production"  
log_level: "warn"  
app_port: 8080  
  
# Map plaintext names to encrypted variables from vault.yml  
db_username: "{{ vault_prod_db_username }}"  
db_password: "{{ vault_prod_db_password }}"  
api_secret:  "{{ vault_prod_api_secret }}"  
```

#### Creating & Encrypting Production Secrets
```bash
ansible-vault create --encrypt-vault-id production inventories/production/group_vars/all/vault.yml
```

Decrypted content:
```yaml
---  
vault_prod_db_username: "prod_admin"  
vault_prod_db_password: "prod_very_secure_random_key_987!"  
vault_prod_api_secret: "prod_live_signing_key_xyz"  
```

---

### 9.5 Environment Execution & Secrets Management Commands

```bash
# Run staging dry-run (uses .vault_pass_staging automatically via vault-id)  
ansible-playbook -i inventories/staging site.yml --check --diff  
  
# Run staging execution  
ansible-playbook -i inventories/staging site.yml  
  
# Run production deployment  
ansible-playbook -i inventories/production site.yml  
  
# Edit production secrets in place  
ansible-vault edit --vault-id production inventories/production/group_vars/all/vault.yml  
```

#### Managing Headless CI/CD Secrets

```bash
# In CI runtime script  
echo "$ANSIBLE_VAULT_PROD_PASSWORD" > .vault_pass_production  
ansible-playbook -i inventories/production site.yml  
rm -f .vault_pass_production  
```

Alternatively, supply passwords via runtime process substitution:
```bash
ansible-playbook -i inventories/production site.yml \
  --vault-id production@<(echo "$ANSIBLE_VAULT_PROD_PASSWORD")
```

---

## 10. Dynamic Secret Management (HashiCorp Vault & AWS SSM)

```mermaid
graph LR
    subgraph Control_Node["Ansible Control Node"]
        LOOKUP["Lookup Plugin (community.hashi_vault / amazon.aws.ssm_parameter)"]
    end

    subgraph Secret_Stores["Centralized Secret Engines"]
        HV["HashiCorp Vault (KV v2 / Dynamic Engine)"]
        SSM["AWS SSM Parameter Store (KMS Encrypted)"]
    end

    subgraph Targets["Target Servers"]
        APP["Application Node (/etc/app/.env)"]
    end

    LOOKUP -->|Fetch secret into memory only| HV
    LOOKUP -->|Fetch decrypted secret into memory only| SSM
    LOOKUP -->|Render template (no_log: true)| APP
```

### Option 1: HashiCorp Vault Integration

#### 1. Prerequisites (Control Node)
```bash
ansible-galaxy collection install community.hashi_vault  
pip install hvac  
```

#### 2. Authentication Strategy
```bash
export VAULT_ADDR="https://vault.corp.internal:8200"  
export VAULT_ROLE_ID="11111111-2222-3333-4444-555555555555"  
export VAULT_SECRET_ID="aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"  
```

#### 3. Injecting Secrets into Variables (`inventories/production/group_vars/all.yml`)
```yaml
---  
# Fetch a specific key from a KV v2 engine: secret/data/production/database -> password  
db_password: "{{ lookup('community.hashi_vault.hashi_vault', 'secret=secret/data/production/database:password auth_method=approle role_id=' ~ lookup('env', 'VAULT_ROLE_ID') ~ ' secret_id=' ~ lookup('env', 'VAULT_SECRET_ID')) }}"  
  
# Fetch all key/values from a secret path as a dictionary  
app_secrets: "{{ lookup('community.hashi_vault.hashi_vault', 'secret=secret/data/production/app as_format=dict auth_method=approle role_id=' ~ lookup('env', 'VAULT_ROLE_ID') ~ ' secret_id=' ~ lookup('env', 'VAULT_SECRET_ID')) }}"  
```

#### 4. Usage in Tasks (`no_log: true`)
```yaml
---  
- name: Deploy application configuration with HashiCorp Vault secrets  
  hosts: webservers  
  vars:  
    db_user: "app_user"  
  tasks:  
    - name: Render production config file  
      ansible.builtin.template:  
        src: app_config.json.j2  
        dest: /opt/app/config.json  
        owner: www-data  
        mode: '0600'  
      no_log: true  
  
    - name: Generate short-lived dynamic PostgreSQL credentials  
      ansible.builtin.set_fact:  
        dynamic_db: "{{ lookup('community.hashi_vault.vault_read', 'database/creds/web-app-role') }}"  
      no_log: true  
```

---

### Option 2: AWS Systems Manager Parameter Store

#### 1. Prerequisites (Control Node)
```bash
ansible-galaxy collection install amazon.aws  
pip install boto3 botocore  
```

#### 2. Authentication Strategy
```bash
export AWS_REGION="us-east-1"  
# Or let an IAM instance profile authenticate the control node automatically  
```

#### 3. Dynamic SSM Lookups (`inventories/production/group_vars/all.yml`)
```yaml
---  
# Retrieve an individual SecureString parameter (decrypted automatically)  
db_password: "{{ lookup('amazon.aws.ssm_parameter', '/production/database/password', decrypt=true) }}"  
  
# Retrieve an entire tree of parameters as a nested key-value dictionary  
app_config_ssm: "{{ lookup('amazon.aws.ssm_parameter', '/production/app/', bypath=true, recursive=true, droppath=true, decrypt=true) }}"  
```

#### 4. Usage in Tasks (`no_log: true`)
```yaml
---  
- name: Configure Web Application with AWS SSM Parameters  
  hosts: webservers  
  tasks:  
    - name: Create environment envfile with decrypted secrets  
      ansible.builtin.copy:  
        content: |  
          DATABASE_URL="postgres://user:{{ db_password }}@db.infra.internal:5432/app"  
          API_KEY="{{ app_config_ssm['api_key'] }}"  
        dest: /etc/app/.env  
        owner: root  
        group: root  
        mode: '0600'  
      no_log: true  
```

---

### Best Practices: Ansible Vault vs. External Secret Managers

| Feature | Ansible Vault (Local) | HashiCorp Vault / AWS SSM (Remote) |
|---|---|---|
| **Storage** | Encrypted in Git repo | External centralized service |
| **Rotation** | Requires re-encrypting & committing files | Automatic rotation & dynamic TTLs |
| **Audit Trails** | Git commit logs only | API-level read audit logs |
| **Dependencies** | None (native to Ansible) | Requires network connectivity, SDKs (`hvac`/`boto3`), and IAM/AppRole setup |
| **Recommended Use** | Static bootstrap keys, local dev, small teams | Dynamic database creds, enterprise compliance, CI/CD pipelines |

---

## 11. Headless CI/CD Pipelines with GitHub Actions & OIDC

```mermaid
sequenceDiagram
    autonumber
    participant GH as GitHub Actions Runner
    participant OIDC as GitHub OIDC Token Provider
    participant AWS_V as AWS STS / HashiCorp Vault
    participant ANS as Ansible Engine
    participant TARGET as Target Fleet

    GH->>OIDC: Request Short-Lived JWT Token (id-token: write)
    OIDC-->>GH: Return Signed OIDC JWT Token
    GH->>AWS_V: Authenticate via OIDC JWT (AssumeRole / jwt-login)
    AWS_V-->>GH: Issue Temporary Scoped Credentials (1 hour TTL)
    GH->>ANS: Launch ansible-playbook with dynamic lookups
    ANS->>AWS_V: Fetch secrets on-demand into memory
    ANS->>TARGET: Apply configurations over SSH
    Note over ANS,TARGET: no_log: true prevents secrets logging
```

Both workflows below utilize **OpenID Connect (OIDC)** to obtain short-lived, credential-less authentication tokens from GitHub Actions, completely eliminating static access keys or long-lived passwords stored in repository settings.

---

### Option A: AWS SSM Parameter Store via OIDC

This workflow uses GitHub's OIDC provider to assume an AWS IAM role via `aws-actions/configure-aws-credentials`. Once assumed, the runner exports standard AWS environment variables that Ansible's `amazon.aws.ssm_parameter` lookup plugin consumes natively.

#### 1. AWS IAM Trust Policy
Attach this trust relationship to your deployment IAM role (e.g., `arn:aws:iam::123456789012:role/github-actions-ansible`):

```json
{  
  "Version": "2012-10-17",  
  "Statement": [  
    {  
      "Effect": "Allow",  
      "Principal": {  
        "Federated": "arn:aws:iam::123456789012:oidc-provider/token.actions.githubusercontent.com"  
      },  
      "Action": "sts:AssumeRoleWithWebIdentity",  
      "Condition": {  
        "StringEquals": {  
          "token.actions.githubusercontent.com:aud": "sts.amazonaws.com"  
        },  
        "StringLike": {  
          "token.actions.githubusercontent.com:sub": "repo:your-org/your-repo:ref:refs/heads/main"  
        }  
      }  
    }  
  ]  
}  
```

#### 2. Workflow File: `.github/workflows/deploy-aws-ssm.yml`

```yaml
name: Deploy Infrastructure (AWS SSM)  
  
on:  
  push:  
    branches: [main]  
  
permissions:  
  id-token: write    # Required for requesting the GitHub OIDC JWT token  
  contents: read  
  
jobs:  
  ansible-deploy:  
    name: Run Ansible with AWS SSM  
    runs-on: ubuntu-latest  
  
    steps:  
      - name: Check out repository  
        uses: actions/checkout@v4  
  
      - name: Set up Python  
        uses: actions/setup-python@v5  
        with:  
          python-version: "3.11"  
          cache: "pip"  
  
      - name: Install Ansible, Boto3, and Collections  
        run: |  
          python -m pip install --upgrade pip  
          pip install ansible boto3 botocore  
          ansible-galaxy collection install amazon.aws  
  
      - name: Configure AWS Credentials via OIDC  
        uses: aws-actions/configure-aws-credentials@v4  
        with:  
          role-to-assume: arn:aws:iam::123456789012:role/github-actions-ansible  
          aws-region: us-east-1  
          role-session-name: GitHubActions-Ansible-Deploy  
  
      - name: Setup SSH Key  
        uses: webfactory/ssh-agent@v0.9.0  
        with:  
          ssh-private-key: ${{ secrets.ANSIBLE_SSH_PRIVATE_KEY }}  
  
      - name: Run Playbook (Pulls SSM Parameters at Runtime)  
        env:  
          ANSIBLE_HOST_KEY_CHECKING: "False"  
        run: |  
          ansible-playbook -i inventories/production site.yml  
```

---

### Option B: HashiCorp Vault via JWT/OIDC

Rather than managing AppRole secret IDs, HashiCorp Vault can validate GitHub Actions' OIDC JWT directly. The workflow acquires a temporary Vault token, which Ansible reads through the `community.hashi_vault` collection or via environment lookups.

#### 1. Vault JWT Auth Configuration

Enable and configure the JWT auth engine on your Vault server:

```bash
# Enable JWT engine  
vault auth enable jwt  
  
# Configure Vault to trust GitHub Actions OIDC provider  
vault write auth/jwt/config \
  oidc_discovery_url="https://token.actions.githubusercontent.com" \
  bound_issuer="https://token.actions.githubusercontent.com"  
  
# Create a role bound to your repository  
vault write auth/jwt/role/github-actions-ansible \
  role_type="jwt" \
  bound_audiences="https://github.com/your-org" \
  user_claim="sub" \
  bound_claims="{\"repository\": \"your-org/your-repo\", \"ref\": \"refs/heads/main\"}" \
  policies="ansible-production-policy" \
  ttl="1h"  
```

#### 2. Workflow File: `.github/workflows/deploy-hashi-vault.yml`

```yaml
name: Deploy Infrastructure (HashiCorp Vault)  
  
on:  
  push:  
    branches: [main]  
  
permissions:  
  id-token: write    # Required to sign the OIDC token sent to Vault  
  contents: read  
  
jobs:  
  ansible-deploy:  
    name: Run Ansible with HashiCorp Vault  
    runs-on: ubuntu-latest  
  
    steps:  
      - name: Check out repository  
        uses: actions/checkout@v4  
  
      - name: Set up Python  
        uses: actions/setup-python@v5  
        with:  
          python-version: "3.11"  
          cache: "pip"  
  
      - name: Install Ansible, HVAC, and Collections  
        run: |  
          python -m pip install --upgrade pip  
          pip install ansible hvac  
          ansible-galaxy collection install community.hashi_vault  
  
      # Authenticate to Vault using GitHub OIDC and fetch a scoped token  
      - name: Retrieve Vault Token  
        uses: hashicorp/vault-action@v3  
        with:  
          url: https://vault.corp.internal:8200  
          method: jwt  
          role: github-actions-ansible  
          jwtGithubAudience: "https://github.com/your-org"  
          exportToken: true    # Sets VAULT_TOKEN environment variable  
  
      - name: Setup SSH Key  
        uses: webfactory/ssh-agent@v0.9.0  
        with:  
          ssh-private-key: ${{ secrets.ANSIBLE_SSH_PRIVATE_KEY }}  
  
      - name: Run Playbook (Pulls Vault Secrets at Runtime)  
        env:  
          VAULT_ADDR: "https://vault.corp.internal:8200"  
          ANSIBLE_HOST_KEY_CHECKING: "False"  
        run: |  
          ansible-playbook -i inventories/production site.yml  
```

---

### Verification and Safe Execution Notes

1. **`no_log: true` Enforcement**: In your Ansible tasks where these secrets land (templates, copy modules, connection strings), always set `no_log: true` so the fetched credentials are suppressed from GitHub Actions console output.
2. **Ephemeral Credentials**: Neither workflow stores long-lived cloud credentials; both generate temporary access tokens (IAM STS credentials or Vault tokens) valid only for the duration of the job run.
3. **Runner Connectivity**: If Vault or AWS SSM endpoints are inside a private VPC, host these runs on self-hosted GitHub Actions runners inside the target VPC or use an AWS Site-to-Site / WireGuard tunnel.

---

## 12. Local Git Governance & Pre-Commit Security Guardrails

```mermaid
flowchart LR
    GIT_ADD["git add ."] --> GIT_COMMIT["git commit -m '...'"]
    GIT_COMMIT --> HOOKS["Run .pre-commit-config.yaml"]

    HOOKS --> CHECK_YAML["check-yaml (Format check)"]
    HOOKS --> SECRETS["detect-secrets (Scan for API keys/tokens)"]
    HOOKS --> LINT["ansible-lint (Syntax & Best practices)"]

    SECRETS -- Secret Detected! --> ABORT["❌ Commit Aborted! (Protect repo)"]
    LINT -- Syntax/Style Error --> ABORT
    CHECK_YAML -- Malformed YAML --> ABORT

    SECRETS -- Clean --> PASS["✅ Commit Approved & Signed"]
    LINT -- Clean --> PASS
    CHECK_YAML -- Clean --> PASS
```

Using `pre-commit` alongside `ansible-lint` and `detect-secrets` catches plaintext tokens, AWS keys, passwords, and invalid syntax locally on `git commit` before changes can ever reach your remote repository.

### 12.1 Installation on the Control Machine

Install the tools using pip:

```bash
pip install pre-commit ansible-lint detect-secrets  
```

---

### 12.2 Configure the Hooks (`.pre-commit-config.yaml`)

Create `.pre-commit-config.yaml` in the root of your Ansible repository:

```yaml
repos:  
  # Base hygiene hooks  
  - repo: https://github.com/pre-commit/pre-commit-hooks  
    rev: v4.6.0  
    hooks:  
      - id: trailing-whitespace  
      - id: end-of-file-fixer  
      - id: check-yaml  
        args: [--allow-multiple-documents]  
      - id: check-added-large-files  
      - id: check-merge-conflict  
  
  # Scan for hardcoded credentials & high-entropy strings  
  - repo: https://github.com/Yelp/detect-secrets  
    rev: v1.5.0  
    hooks:  
      - id: detect-secrets  
        args: ['--baseline', '.secrets.baseline']  
        exclude: >  
          (?x)(  
            \.vault_pass.*|  
            .*\.vault\.ya?ml|  
            .*/vault\.ya?ml  
          )  
  
  # Ansible linting, style compliance, and syntax verification  
  - repo: https://github.com/ansible/ansible-lint  
    rev: v24.7.0  
    hooks:  
      - id: ansible-lint  
        additional_dependencies:  
          - ansible-core  
```

---

### 12.3 Initialize the Baseline File

detect-secrets uses a baseline file (.secrets.baseline) to track existing, accepted secrets or false positives so it only blocks newly added credentials.

Generate the baseline file:

```bash
detect-secrets scan --all-files > .secrets.baseline  
```

If the baseline contains false positives (e.g., sample hashes or dummy test keys), audit and approve them interactively:

```bash
detect-secrets audit .secrets.baseline  
```

---

### 12.4 Configure `ansible-lint` (`.ansible-lint`)

Add `.ansible-lint` to the root directory to define linting rules, ignore encrypted files, and enforce specific standards:

```yaml
---  
# Exclude Ansible Vault files and third-party dependencies from linting  
exclude_paths:  
  - .cache/  
  - .github/  
  - .secrets.baseline  
  - "**/vault.yml"  
  - "**/vault.yaml"  
  
# Rules to enforce  
enable_list:  
  - no-log-password  
  - yaml  
  - syntax-check  
  
# Warn instead of fail for non-blocking checks if needed  
warn_list:  
  - experimental  
```

---

### 12.5 Install and Test the Hooks

Install the Git hook script into `.git/hooks/`:

```bash
pre-commit install  
```

Run an initial test against every file in the repository to ensure your current codebase passes:

```bash
pre-commit run --all-files  
```

---

### 12.6 Verification: What Happens on a Git Commit

If a developer accidentally pastes a live token or AWS key into an unencrypted file:

```yaml
# inventories/production/group_vars/all/vars.yml  
aws_secret_key: "AKIAIOSFODNN7EXAMPLE"  
```

Running `git commit -m "Add production keys"` results in:

```text
check-yaml...............................................................Passed  
detect-secrets...........................................................Failed  
- hook id: detect-secrets  
- exit code: 1  
  
ERROR: Potential secrets detected in:  
    inventories/production/group_vars/all/vars.yml: line 2 - AWSKeyDetector  
  
ansible-lint.............................................................Passed  
```

The commit is aborted immediately, preventing accidental disclosure.

If a detected secret is genuinely a false positive, update the baseline to allow it:

```bash
detect-secrets scan --baseline .secrets.baseline  
```

---

## 13. Authoritative References & Community Sources

1. [Ansible Official Documentation](https://docs.ansible.com/)
2. [Introduction to Ad-Hoc Commands — Ansible Documentation](https://docs.ansible.com/projects/ansible/latest/command_guide/intro_adhoc.html)
3. [Ansible Vault Guide & Best Practices](https://docs.ansible.com/ansible/latest/vault_guide/index.html)
4. [HashiCorp Vault Integration with Ansible](https://galaxy.ansible.com/ui/repo/published/community/hashi_vault/)
5. [AWS SSM Parameter Store Collection for Ansible](https://galaxy.ansible.com/ui/repo/published/amazon/aws/content/lookup/ssm_parameter/)
6. [Pre-Commit Framework & detect-secrets Integration](https://github.com/Yelp/detect-secrets)
