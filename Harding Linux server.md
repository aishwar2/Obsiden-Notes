---
title: "Enterprise Linux Server Hardening & CIS Benchmarks Security Guide"
tags:
  - devops
  - linux
  - security
  - hardening
  - cis-benchmarks
  - ssh
  - ufw
  - fail2ban
  - auditd
date_created: 2026-11-02
status: complete
---

# Enterprise Linux Server Hardening & CIS Benchmarks Security Guide

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **Linux Master Guide**: [[Linux]]
> - **250 Linux Scenario Questions**: [[Linux Scenario Based Interview Questions and Answers]]
> - **LFCS Certification Blueprint**: [[LFCS Exam]]
> - **Related Guides**: [[Bash]] | [[shellfirm_deep_dive]] | [[Ports]] | [[Ansible]]

---

## 1. Visual Defense-in-Depth Architecture Mind Map

```mermaid
mindmap
  root((Linux Server Hardening))
    Perimeter and Network
      UFW iptables Firewalls
      Fail2ban Intrusion Prevention
      Disabling Unused Protocols IPv6 ICMP redirect
    Host Access and Identity
      SSH Protocol 2 Key-Only Auth
      Non-Standard SSH Port
      Disabling Direct Root Login
      PAM Password Complexity and Lockout
      Sudo Privilege Delegation
    Kernel and Memory Security
      sysctl Hardening ASLR SYN Cookies
      Disabling Core Dumps
      Disabling Legacy Filesystems cramfs squashfs
      USB Storage Blacklisting
    Filesystem Protection
      Mount Options noexec nosuid nodev
      File Permissions and SUID SGID Auditing
      Sticky Bit on /tmp and /var/tmp
    Audit and Detection
      auditd System Call Monitoring
      Lynis CIS Benchmark Auditing
      AIDE Advanced Intrusion Detection
      Unattended Security Upgrades
```

---

## 2. Automated Production Linux Hardening Script

This script automates comprehensive system hardening conforming to CIS Level 1 and Level 2 benchmarks. It performs package updates, firewall enforcement, SSH tightening, service elimination, fail2ban configuration, USB storage blacklisting, and kernel sysctl hardening.

```bash
#!/usr/bin/env bash
# /usr/local/sbin/harden_linux_server.sh
set -euo pipefail

if [ "$EUID" -ne 0 ]; then
  echo "[FATAL] Please run as root (sudo)."
  exit 1
fi

echo "=========================================================="
echo " Starting Enterprise Linux Hardening Protocol"
echo " Date: $(date '+%Y-%m-%d %H:%M:%S')"
echo "=========================================================="

# 1. System Update & Security Packages
echo "[*] Step 1: Updating packages & installing security tooling..."
export DEBIAN_FRONTEND=noninteractive
apt-get update -y && apt-get upgrade -y
apt-get install -y ufw fail2ban apparmor apparmor-profiles apparmor-utils \
                   auditd libpam-pwquality unattended-upgrades lynis debsums aide

# 2. Automated Unattended Security Upgrades
echo "[*] Step 2: Configuring automated security patching..."
dpkg-reconfigure --priority=low unattended-upgrades

# 3. UFW Firewall Strict Enforcement
echo "[*] Step 3: Enforcing strict ingress firewall rules..."
ufw --force reset
ufw default deny incoming
ufw default allow outgoing
ufw allow 2222/tcp comment 'Hardened SSH Port'
ufw allow 80/tcp comment 'HTTP'
ufw allow 443/tcp comment 'HTTPS'
ufw --force enable

# 4. SSH Daemon Hardening
echo "[*] Step 4: Tightening OpenSSH configuration..."
cp /etc/ssh/sshd_config /etc/ssh/sshd_config.bak_$(date +%F)

cat << 'EOF' > /etc/ssh/sshd_config.d/99-hardened.conf
Port 2222
Protocol 2
PermitRootLogin no
PasswordAuthentication no
PermitEmptyPasswords no
PubkeyAuthentication yes
X11Forwarding no
MaxAuthTries 3
ClientAliveInterval 300
ClientAliveCountMax 2
AllowTcpForwarding no
AllowAgentForwarding no
Banner /etc/issue.net
KexAlgorithms curve25519-sha256@libssh.org,diffie-hellman-group16-sha512
Ciphers chacha20-poly1305@openssh.com,aes256-gcm@openssh.com
MACs hmac-sha2-512-etm@openssh.com
EOF

sshd -t # Verify SSH syntax
systemctl restart sshd || systemctl restart ssh

# 5. Fail2ban Intrusion Prevention Configuration
echo "[*] Step 5: Configuring Fail2ban..."
cat << 'EOF' > /etc/fail2ban/jail.local
[DEFAULT]
bantime  = 7200
findtime = 600
maxretry = 3
banaction = ufw

[sshd]
enabled  = true
port     = 2222
mode     = aggressive
EOF

systemctl enable --now fail2ban
systemctl restart fail2ban

# 6. Kernel Sysctl Hardening Parameters
echo "[*] Step 6: Deploying kernel sysctl security parameters..."
cat << 'EOF' > /etc/sysctl.d/99-security.conf
# Enable IP Spoofing protection (Reverse Path Filtering)
net.ipv4.conf.all.rp_filter = 1
net.ipv4.conf.default.rp_filter = 1

# Ignore ICMP Broadcast Requests (Smurf attack prevention)
net.ipv4.icmp_echo_ignore_broadcasts = 1

# Ignore bogus ICMP errors
net.ipv4.icmp_ignore_bogus_error_responses = 1

# Disable ICMP Redirect Acceptance (Prevents MITM)
net.ipv4.conf.all.accept_redirects = 0
net.ipv4.conf.default.accept_redirects = 0
net.ipv4.conf.all.send_redirects = 0
net.ipv4.conf.default.send_redirects = 0

# Enable TCP SYN Cookies (SYN Flood protection)
net.ipv4.tcp_syncookies = 1

# Log Martians (Packets with impossible addresses)
net.ipv4.conf.all.log_martians = 1

# Disable IPv6 if unused
net.ipv6.conf.all.disable_ipv6 = 1
net.ipv6.conf.default.disable_ipv6 = 1

# Protect against ASLR bypass and memory inspection
kernel.randomize_va_space = 2
fs.protected_hardlinks = 1
fs.protected_symlinks = 1
fs.protected_fifos = 2
fs.protected_regular = 2
EOF

sysctl --system

# 7. Disable Unneeded Services & Blacklist USB Storage
echo "[*] Step 7: Eliminating legacy protocols & USB storage..."
systemctl disable --now telnet ftp rsh rsync xinetd 2>/dev/null || true

echo "blacklist usb-storage" > /etc/modprobe.d/usb-storage.conf
echo "blacklist firewire-core" >> /etc/modprobe.d/firewire.conf
echo "install cramfs /bin/true" > /etc/modprobe.d/cramfs.conf
echo "install freevxfs /bin/true" >> /etc/modprobe.d/freevxfs.conf
echo "install jffs2 /bin/true" >> /etc/modprobe.d/jffs2.conf
echo "install hfs /bin/true" >> /etc/modprobe.d/hfs.conf
echo "install hfsplus /bin/true" >> /etc/modprobe.d/hfsplus.conf

# 8. Auditd Configuration & Logging
echo "[*] Step 8: Enabling system call auditing (auditd)..."
systemctl enable --now auditd

echo "=========================================================="
echo " System Hardening Successfully Applied!"
echo " Remember: SSH is now listening on Port 2222 with Key-Only Auth!"
echo "=========================================================="
```

---

## 3. CIS Benchmarks Audit & Intrusion Detection (AIDE & Lynis)

### Real-Time System Call Auditing with `auditd`

```bash
# Add audit rules to monitor modification of critical authentication files
cat << 'EOF' >> /etc/audit/rules.d/audit.rules
# Watch critical identity and auth databases
-w /etc/passwd -p wa -k identity
-w /etc/shadow -p wa -k identity
-w /etc/group -p wa -k identity
-w /etc/sudoers -p wa -k identity
-w /etc/sudoers.d/ -p wa -k identity

# Watch system time changes
-a always,exit -F arch=b64 -S adjtimex -S settimeofday -k time-change

# Watch network environment modifications
-a always,exit -F arch=b64 -S sethostname -S setdomainname -k system-locale
-w /etc/issue -p wa -k system-locale
-w /etc/issue.net -p wa -k system-locale
-w /etc/hosts -p wa -k system-locale
-w /etc/network/ -p wa -k system-locale
EOF

# Reload audit rules and search for suspicious file access
augenrules --load
ausearch -k identity --format text
```

### File Integrity Monitoring with AIDE (Advanced Intrusion Detection)

```bash
# Initialize AIDE baseline cryptographic database
aideinit
cp /var/lib/aide/aide.db.new /var/lib/aide/aide.db

# Run automated integrity check against baseline (detects modified binaries like /bin/ls)
aide --check
```

### Running a Complete Lynis Security Audit

```bash
# Run non-interactive full system audit against CIS standards
lynis audit system --quick
# View Lynis Hardening Index (Target: >= 80/100) and suggestions
grep -E "Hardening index|Suggestion" /var/log/lynis-report.dat
```

---

## 4. Production Security Incident Playbooks

### Incident 1: SSH Brute-Force & Account Lockout Investigation

> [!danger] Security Alert
> Multiple users report inability to SSH into a production server; fail2ban alerts are firing repeatedly.

- **Diagnostic Commands**:
  ```bash
  # Check fail2ban banned IP list
  fail2ban-client status sshd

  # Unban a legitimate developer IP if accidentally blocked
  fail2ban-client set sshd unbanip 203.0.113.45

  # Inspect failed SSH attempts in auth log
  journalctl -u sshd -g "Failed password" -n 50 --no-pager
  grep "Failed password" /var/log/auth.log | awk '{print $(NF-3)}' | sort | uniq -c | sort -nr | head -n 10
  ```

---

### Incident 2: Auditing Suspicious SUID/SGID Binaries

> [!caution] Privilege Escalation Vector
> Malicious actors or misconfigured software often leave SUID binaries (`chmod 4755`) that allow unprivileged users to escalate to root.

```bash
# Scan entire filesystem for SUID binaries owned by root
find / -perm -4000 -user root -type f -exec ls -ld {} \; 2>/dev/null

# Strip dangerous SUID bit from non-essential utilities
chmod u-s /usr/bin/pkexec /usr/bin/chfn /usr/bin/chsh
```

---

## 5. Linux Security & Hardening Interview Questions

#### Q1: What is the security advantage of mounting `/tmp` and `/var/tmp` with `noexec,nosuid,nodev`?
**Answer**:
- `noexec`: Prevents execution of any binary or script located on the partition. Attackers frequently download malicious compilation scripts or malware into `/tmp` because it is world-writable. `noexec` blocks them from executing `./malware`.
- `nosuid`: Ignores the SUID (SetUID) and SGID bits. Even if an attacker creates a root-owned SUID shell in `/tmp`, the kernel will execute it with the unprivileged user's UID.
- `nodev`: Prevents character or block device nodes from being created on the filesystem, mitigating direct memory or raw disk bypass attacks.

#### Q2: How does PAM (Pluggable Authentication Modules) protect against brute-force password guessing?
**Answer**:
Linux utilizes `pam_faillock` (modern replacement for `pam_tally2`). Configured in `/etc/pam.d/system-auth` and `/etc/pam.d/password-auth`, it tracks consecutive failed authentication attempts per user. If the count reaches the threshold (e.g., `deny=5`), the account is automatically locked for an unlock interval (`unlock_time=900` seconds). Administrators can inspect and unlock accounts manually using `faillock --user <username> --reset`.
