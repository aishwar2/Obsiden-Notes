---
title: "Ansible IT Automation, Configuration Management & Orchestration Master Guide"
tags:
  - devops
  - ansible
  - configuration-management
  - automation
  - jinja2
  - linux
  - sysadmin
  - infrastructure
date_created: 2026-11-02
status: complete
---

# Ansible IT Automation, Configuration Management & Orchestration Master Guide

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **Infrastructure as Code & Cloud**: [[Terraform]] | [[AWS]] | [[AWS CLI]] | [[VMware]]
> - **Systems & Scripting**: [[Linux]] | [[Harding Linux server]] | [[Bash]] | [[Python]] | [[Docker]] | [[CKA]]

---

## 1. Visual Architecture & Ansible Ecosystem Mind Map

```mermaid
mindmap
  root((Ansible Engine))
    Core Architecture
      Agentless Push Model
      SSH and WinRM Transports
      Control Node Linux macOS
      Managed Nodes Linux Windows Network
      Execution Lifecycle Facts Payload JSON
    Inventory Architecture
      Static INI and YAML
      Host and Group Variables host_vars group_vars
      Dynamic Inventory AWS GCP Azure VMware
      Inventory Groups & Nested Children
    Playbook Language & Execution
      Plays Tasks Modules Handlers
      Idempotency Module Contracts
      Variable Precedence Hierarchy 22 Levels
      Jinja2 Templating Filters Conditionals
      Loops loop with_items subelements
      Error Handling block rescue always failed_when
    Modular Architecture & Roles
      Standard Directory Structure
      defaults vs vars vs tasks
      Ansible Galaxy & Collections
    Security & Secrets
      Ansible Vault File & String Encryption
      Vault IDs and Multi-Key Management
    Performance & Enterprise Scale
      SSH Pipelining pipelining = True
      Forks Concurrency Tuning
      ControlPersist Socket Multiplexing
      Rolling Deployments serial Strategy
      AWX and Red Hat Automation Platform
```

---

## 2. Agentless Push Architecture & Execution Flow

Ansible does not require any background daemons or agents running on managed hosts. It communicates over standard **OpenSSH** (or WinRM for Windows), relying entirely on the target host's native Python interpreter.

```mermaid
sequenceDiagram
    autonumber
    participant Control as Control Node (ansible-playbook)
    participant Host as Managed Target Node (SSH: Port 22)

    Note over Control: 1. Compiles Playbook & Resolves Variables
    Control->>Host: 2. Connects via SSH (Key Authentication)
    Control->>Host: 3. Runs 'setup' module to gather system facts
    Host-->>Control: Returns JSON facts (OS, IP, Disks, CPU)
    
    loop For each Task in Play
        Note over Control: 4. Synthesizes standalone Python module zip
        Control->>Host: 5. Transfers module payload to ~/.ansible/tmp/
        Control->>Host: 6. Executes module via /usr/bin/python3
        Host-->>Control: Returns execution status (changed=true/false, msg, rc)
        Control->>Host: 7. Deletes temporary remote payload
    end
    
    opt If Task Notified Handlers
        Control->>Host: 8. Executes Handlers (e.g. systemctl restart)
    end
    Note over Control: 9. Outputs Play Recap summary
```

---

## 3. Inventory Architecture: Static & Dynamic

### Static Inventory (INI & YAML Formats)

```ini
# inventory.ini
[webservers]
web-01.corp.internal ansible_host=10.0.1.10 http_port=80
web-02.corp.internal ansible_host=10.0.1.11 http_port=80

[dbservers]
db-01.corp.internal  ansible_host=10.0.2.10 db_port=5432
db-02.corp.internal  ansible_host=10.0.2.11 db_port=5432

# Nested Groupings (Group of Groups)
[production:children]
webservers
dbservers

# Global Variables for Production Group
[production:vars]
ansible_user=deploy
ansible_ssh_private_key_file=~/.ssh/enterprise_rsa
ansible_python_interpreter=/usr/bin/python3
```

### Dynamic Inventory: AWS EC2 Plugin (`aws_ec2.yml`)
Replaces hardcoded IP addresses with dynamic cloud API discovery:

```yaml
# inventory/aws_ec2.yml
plugin: amazon.aws.aws_ec2
regions:
  - us-east-1
filters:
  tag:Environment: production
  instance-state-name: running

keyed_groups:
  # Creates groups based on EC2 Tags (e.g., tag_Role_web, tag_Role_database)
  - key: tags.Role
    prefix: role
  # Creates groups based on Availability Zones
  - key: placement.availability_zone
    prefix: az

hostnames:
  - private-ip-address

compose:
  ansible_host: private_ip_address
```

Validate dynamic inventory:
```bash
ansible-inventory -i inventory/aws_ec2.yml --graph
```

---

## 4. The 22 Levels of Variable Precedence Hierarchy

When the same variable name is defined in multiple locations, Ansible resolves conflicts using a strict 22-level precedence order (lowest to highest):

```mermaid
graph TD
    Lowest["1. Role Defaults (defaults/main.yml) - LOWEST"] --> V1["2. Inventory file or script group vars"]
    V1 --> V2["3. Inventory group_vars/all"]
    V2 --> V3["4. Playbook group_vars/all"]
    V3 --> V4["5. Inventory group_vars/*"]
    V4 --> V5["6. Playbook group_vars/*"]
    V5 --> V6["7. Inventory host_vars/*"]
    V6 --> V7["8. Playbook host_vars/*"]
    V7 --> V8["9. Host facts (ansible_facts)"]
    V8 --> V9["10. Play vars and vars_prompt"]
    V9 --> V10["11. Play vars_files"]
    V10 --> V11["12. Role vars (vars/main.yml)"]
    V11 --> V12["13. Block vars (only for tasks in block)"]
    V12 --> V13["14. Task vars (only for the task)"]
    V13 --> V14["15. include_vars"]
    V14 --> V15["16. set_facts / registered vars"]
    V15 --> Highest["22. Extra CLI Vars (-e / --extra-vars) - HIGHEST"]
```

> [!tip] Best Practice Rule
> Put base default values in `defaults/main.yml` (easily overridden). Put immutable role-specific constants in `vars/main.yml`. Use `-e var=value` strictly for emergency one-off overrides.

---

## 5. Handlers, Loops, Conditionals & Error Blocks

### 1. Handlers & Idempotency
Handlers only fire if a task reports `changed: true` and execute once at the end of the play:

```yaml
- name: Deploy custom NGINX configuration
  ansible.builtin.template:
    src: nginx.conf.j2
    dest: /etc/nginx/nginx.conf
    owner: root
    group: root
    mode: '0644'
  notify: 
    - Validate NGINX Configuration
    - Reload NGINX Service

handlers:
  - name: Validate NGINX Configuration
    ansible.builtin.command: nginx -t
    listen: "Reload NGINX Service"

  - name: Reload NGINX Service
    ansible.builtin.systemd:
      name: nginx
      state: reloaded
```

### 2. Loops and Complex Conditionals

```yaml
- name: Create enterprise system users
  ansible.builtin.user:
    name: "{{ item.username }}"
    uid: "{{ item.uid }}"
    groups: "{{ item.groups }}"
    shell: /bin/bash
    state: present
  loop:
    - { username: 'alice', uid: 2001, groups: 'wheel,docker' }
    - { username: 'bob',   uid: 2002, groups: 'docker' }
  when: ansible_os_family == "RedHat" and ansible_distribution_major_version == "9"
```

### 3. Defensive Error Handling with `block / rescue / always`

```yaml
- name: Mission-Critical Application Upgrade Block
  block:
    - name: Stop Application Service
      ansible.builtin.systemd:
        name: enterprise-app
        state: stopped

    - name: Unpack New Application Release
      ansible.builtin.unarchive:
        src: /opt/releases/app-v2.tar.gz
        dest: /opt/app/
        remote_src: true

    - name: Run Database Migrations
      ansible.builtin.command: /opt/app/bin/migrate.sh
      register: migration_result
      failed_when: "'MIGRATION_ERROR' in migration_result.stderr"

  rescue:
    - name: [RECOVERY] Rollback to Previous Version on Failure
      ansible.builtin.command: /opt/app/bin/rollback.sh
      notify: Send Slack Alert

    - name: Fail Playbook Execution
      ansible.builtin.fail:
        msg: "Application migration failed! Rollback script executed."

  always:
    - name: Ensure Application Service is Started
      ansible.builtin.systemd:
        name: enterprise-app
        state: started
```

---

## 6. Roles Architecture & Best Practices

An Ansible Role encapsulates tasks, variables, files, templates, and handlers into a standardized directory structure:

```text
roles/nginx_enterprise/
├── defaults/
│   └── main.yml        # Lowest priority default variables
├── files/
│   └── index.html      # Static files copied via copy module
├── handlers/
│   └── main.yml        # Service reload handlers
├── meta/
│   └── main.yml        # Role dependencies & author metadata
├── tasks/
│   └── main.yml        # Core execution tasks entry point
├── templates/
│   └── nginx.conf.j2   # Dynamic Jinja2 configuration templates
└── vars/
    └── main.yml        # High priority internal variables
```

---

## 7. Ansible Vault Secrets Management

Ansible Vault allows encrypting sensitive passwords, SSL keys, and API tokens directly in source control:

```bash
# 1. Create an encrypted YAML file
ansible-vault create vars/vault.yml

# 2. Encrypt an existing plaintext variable file
ansible-vault encrypt vars/secrets.yml

# 3. Edit encrypted file without decrypting to disk
ansible-vault edit vars/secrets.yml

# 4. View encrypted contents
ansible-vault view vars/secrets.yml

# 5. Encrypt a single string for inline insertion into a playbook
ansible-vault encrypt_string 'SuperSecretDBPassword2026' --name 'db_password'

# 6. Execute playbook using a Vault password file
ansible-playbook -i inventory.ini site.yml --vault-password-file ~/.vault_pass.txt
```

---

## 8. High-Performance Enterprise Tuning (`ansible.cfg`)

By default, Ansible opens new SSH connections sequentially for every task. In an enterprise with 500 servers, tuning `ansible.cfg` reduces execution time by **80%**:

```ini
# /etc/ansible/ansible.cfg or ./ansible.cfg
[defaults]
inventory           = ./inventory/
roles_path          = ./roles/
remote_user         = deploy
host_key_checking   = False
forks               = 30                # Concurrently manages 30 hosts (default: 5)
gathering           = smart             # Only gathers facts if not cached
fact_caching        = jsonfile          # Persists gathered facts to disk
fact_caching_connection = /tmp/ansible_fact_cache
fact_caching_timeout    = 86400         # Cache valid for 24 hours
callbacks_enabled   = profile_tasks, timer # Profiles slow-running tasks

[ssh_connection]
# Pipelining transmits Python execution payloads directly over the SSH stdin pipe
# WITHOUT copying files back and forth via SFTP! (Massive speed improvement)
pipelining          = True

# OpenSSH ControlMaster keeps persistent multiplexed sockets open
ssh_args            = -o ControlMaster=auto -o ControlPersist=60m -o PreferredAuthentications=publickey
```

---

## 9. 5 Complete Production Ansible Playbooks

### Playbook 1: Enterprise Linux Security Hardening (CIS Benchmark Aligned)

```yaml
# ==============================================================================
# Playbook: hardening.yml
# Purpose: Applies kernel sysctl parameters, SSH hardening & login banners
# ==============================================================================
- name: Enterprise Linux OS Hardening
  hosts: all
  become: true
  tasks:
    - name: Enforce Strict SSH Configuration
      ansible.builtin.lineinfile:
        path: /etc/ssh/sshd_config
        regexp: "{{ item.regexp }}"
        line: "{{ item.line }}"
        state: present
        validate: 'sshd -t -f %s'
      loop:
        - { regexp: '^#?PermitRootLogin', line: 'PermitRootLogin no' }
        - { regexp: '^#?PasswordAuthentication', line: 'PasswordAuthentication no' }
        - { regexp: '^#?X11Forwarding', line: 'X11Forwarding no' }
        - { regexp: '^#?MaxAuthTries', line: 'MaxAuthTries 3' }
      notify: Restart SSHD

    - name: Deploy Secure Sysctl Kernel Parameters
      ansible.posix.sysctl:
        name: "{{ item.name }}"
        value: "{{ item.value }}"
        state: present
        reload: true
        sysctl_set: true
      loop:
        # Disable IP Forwarding (unless router/gateway)
        - { name: 'net.ipv4.ip_forward', value: '0' }
        # Ignore ICMP Broadcast Echoes (Smurf Attack protection)
        - { name: 'net.ipv4.icmp_echo_ignore_broadcasts', value: '1' }
        # Enable TCP SYN Cookies (SYN Flood protection)
        - { name: 'net.ipv4.tcp_syncookies', value: '1' }
        # Disable ICMP Redirects
        - { name: 'net.ipv4.conf.all.accept_redirects', value: '0' }

    - name: Configure Authorized Legal Security Banner
      ansible.builtin.copy:
        content: |
          **********************************************************************
          * WARNING: Authorized Access Only! All actions are actively audited. *
          **********************************************************************
        dest: /etc/issue.net
        owner: root
        group: root
        mode: '0644'

  handlers:
    - name: Restart SSHD
      ansible.builtin.systemd:
        name: sshd
        state: restarted
```

---

### Playbook 2: Automated Docker Engine & Compose Fleet Deployment

```yaml
- name: Deploy Production Docker Engine Fleet
  hosts: docker_nodes
  become: true
  tasks:
    - name: Install Prerequisite System Packages
      ansible.builtin.apt:
        name: [apt-transport-https, ca-certificates, curl, gnupg, lsb-release]
        state: present
        update_cache: true

    - name: Add Docker Official GPG Key
      ansible.builtin.apt_key:
        url: https://download.docker.com/linux/ubuntu/gpg
        state: present

    - name: Add Docker APT Repository
      ansible.builtin.apt_repository:
        repo: "deb [arch=amd64] https://download.docker.com/linux/ubuntu {{ ansible_distribution_release }} stable"
        state: present

    - name: Install Docker CE and Plugins
      ansible.builtin.apt:
        name: [docker-ce, docker-ce-cli, containerd.io, docker-compose-plugin]
        state: latest

    - name: Configure Production Docker Daemon Settings (JSON Logging & Limits)
      ansible.builtin.copy:
        content: |
          {
            "log-driver": "json-file",
            "log-opts": {
              "max-size": "100m",
              "max-file": "5"
            },
            "storage-driver": "overlay2",
            "live-restore": true
          }
        dest: /etc/docker/daemon.json
        owner: root
        group: root
        mode: '0644'
      notify: Restart Docker

    - name: Ensure Docker Service is Started and Enabled
      ansible.builtin.systemd:
        name: docker
        state: started
        enabled: true

  handlers:
    - name: Restart Docker
      ansible.builtin.systemd:
        name: docker
        state: restarted
```

---

### Playbook 3: Zero-Downtime Rolling Web Cluster Deployment (`serial`)

```yaml
- name: Rolling Zero-Downtime Cluster Application Update
  hosts: webservers
  become: true
  # Update 1 server at a time (or 25% of cluster capacity)
  serial: 1
  max_fail_percentage: 0

  tasks:
    - name: Deregister Server from Load Balancer Target Group
      ansible.builtin.command:
        cmd: /opt/scripts/lb_deregister.sh {{ ansible_host }}
      delegate_to: localhost
      become: false

    - name: Allow Connection Draining
      ansible.builtin.pause:
        seconds: 15

    - name: Deploy New Application Binary
      ansible.builtin.get_url:
        url: "https://artifacts.corp/releases/app-{{ app_version }}.tar.gz"
        dest: /opt/app/app.tar.gz
        mode: '0644'

    - name: Restart Application Daemon
      ansible.builtin.systemd:
        name: microservice
        state: restarted

    - name: Health Check Verification (Wait for HTTP 200 OK)
      ansible.builtin.uri:
        url: "http://{{ ansible_host }}:8080/health"
        status_code: 200
      register: result
      until: result.status == 200
      retries: 10
      delay: 3

    - name: Re-register Server into Load Balancer
      ansible.builtin.command:
        cmd: /opt/scripts/lb_register.sh {{ ansible_host }}
      delegate_to: localhost
      become: false
```

---

## 10. 15 Senior DevOps Ansible Interview Questions & Deep Answers

#### Q1: What makes Ansible "idempotent" and what happens if you run a playbook twice?
Idempotency means that executing an operation once produces the desired state, and executing it multiple times produces the exact same result without unintended side effects.
Ansible modules verify the current state of the target system before making changes. For example, if `state: present` is specified for a user or package that already exists with the matching attributes, Ansible reports `ok` (skips modification) rather than executing an update. Running the playbook a second time results in all tasks returning `ok` and `changed=0`.

#### Q2: What is the difference between the `command`, `shell`, and `raw` modules?
- **`command`**: Executes an OS binary directly without passing it through a shell. It is the safest module (prevents shell injection), but does NOT support shell features like pipes (`|`), redirections (`>`), or environment variables (`$HOME`).
- **`shell`**: Spawns `/bin/sh` on the remote host and passes the command string. Supports pipes, wildcards, and redirections.
- **`raw`**: Bypasses the Ansible module subsystem completely. It executes raw commands over the SSH transport without requiring Python to be installed on the managed host. Used primarily to bootstrap Python (`apt-get install -y python3`) on bare-metal systems.

#### Q3: What is SSH Pipelining in Ansible and why is it disabled by default?
Normally, Ansible copies Python module files to a temporary directory on the target host (`~/.ansible/tmp/`) via SFTP/SCP, executes the script, and deletes the file.
With **Pipelining enabled** (`pipelining = True`), Ansible pipes the Python script directly to the remote Python interpreter's `stdin` over the existing SSH connection, executing it completely in RAM without disk I/O.
It is disabled by default because it requires `requiretty` to be disabled in `/etc/sudoers` on the managed hosts.

#### Q4: What is the purpose of `delegate_to` in a task?
`delegate_to` forces a specific task within a play to execute on a different host (often `localhost` or an external API gateway) rather than the current host being evaluated in the play. Common use cases include:
- Removing the current host from a central load balancer pool.
- Sending a Slack notification.
- Querying a central database.

#### Q5: How do you handle rolling updates without taking down the entire service?
Use the `serial` keyword in the play definition:
```yaml
- hosts: webservers
  serial: "20%" # Updates 20% of hosts at a time
```
Combined with `max_fail_percentage: 0`, if any server in a batch fails its health check, Ansible aborts the rollout immediately, preserving the remaining healthy servers.

#### Q6: What is the difference between `include_tasks` and `import_tasks`?
- **`import_tasks` (Static)**: Parsed and pre-processed when the playbook is initially loaded before execution begins. Variables inside tags or loop statements cannot dynamically alter which tasks are imported.
- **`include_tasks` (Dynamic)**: Evaluated at runtime when the execution reaches that specific step. Can be combined with loops (`loop`) and dynamically constructed file paths (`include_tasks: "{{ ansible_os_family }}.yml"`).

#### Q7: What is the difference between `vars/main.yml` and `defaults/main.yml` in a Role?
- `defaults/main.yml`: Sets lowest-precedence default variables (Level 1). Easily overridden by group variables, playbook variables, or extra vars.
- `vars/main.yml`: Sets high-precedence variables (Level 12). Intended for internal role constants that should NOT be overridden by external users of the role.

#### Q8: How do you force a task to report `changed: false` when running a query command?
Use `changed_when: false`:
```yaml
- name: Query existing database users
  ansible.builtin.command: psql -c "SELECT usename FROM pg_user;"
  register: db_users
  changed_when: false
```

#### Q9: What are Dynamic Inventories and when should you use them instead of static files?
Static inventories quickly become stale in autoscaling cloud environments (AWS, GCP, Kubernetes) where instances are spun up and terminated dynamically. Dynamic inventory plugins query the cloud provider API in real-time, grouping instances automatically by tags, regions, and instance types.

#### Q10: How do you test and validate Ansible roles before promoting to production?
Use **Molecule** with test drivers like Docker, Podman, or Vagrant. Molecule automates:
1. Linting (`ansible-lint`, `yamllint`).
2. Provisioning clean test containers.
3. Converging the role.
4. Testing idempotency (running twice to verify 0 changes).
5. Running verification tests with **Testinfra** (verifying open ports, installed packages, file permissions).

#### Q11: What is the difference between `ansible_facts` and custom variables?
`ansible_facts` are automatically discovered metadata gathered from the managed host's hardware and operating system kernel by the `setup` module (e.g. `ansible_distribution`, `ansible_memtotal_mb`, `ansible_default_ipv4.address`). Custom variables are explicitly defined by the engineer in playbooks, roles, or inventory.

#### Q12: How do you run an Ad-Hoc command to check disk space across all production servers?
```bash
ansible production -m command -a "df -h /" -i inventory.ini -u deploy
```

#### Q13: How does Ansible handle secrets in task execution logs?
If a task uses sensitive variables, mark it with `no_log: true`:
```yaml
- name: Set database password
  ansible.builtin.user:
    name: dbuser
    password: "{{ vault_db_password }}"
  no_log: true
```
This prevents the plaintext password from being printed to the console, CI/CD logs, or syslog.

#### Q14: What is the `gather_facts: false` optimization?
By default, every play begins by gathering system facts, which adds 2-5 seconds of SSH overhead per host. If a playbook only executes tasks that do not depend on system variables (e.g., pulling a Git repo, restarting a Docker container), setting `gather_facts: false` eliminates this overhead.

#### Q15: What is the difference between Ansible Core, AWX, and Red Hat Ansible Automation Platform (AAP)?
- **Ansible Core**: The open-source CLI execution engine (`ansible`, `ansible-playbook`).
- **AWX**: The open-source, web-based UI, REST API, and role-based access control (RBAC) engine for managing Ansible playbooks and inventories across teams.
- **Red Hat AAP**: The enterprise-supported commercial distribution of AWX, featuring Automation Controller, Automation Hub, private execution environments, and 24x7 SLA support.
