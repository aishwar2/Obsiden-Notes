---
title: "Linux Foundation Certified System Administrator (LFCS) Master Exam Blueprint & Hands-On Lab Handbook"
tags:
  - lfcs
  - linux
  - certification
  - sysadmin
  - storage
  - networking
  - systemd
  - lvm
  - security
date_created: 2026-11-02
status: complete
---

# Linux Foundation Certified System Administrator (LFCS) Master Blueprint & Hands-On Lab Handbook

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **Linux Master Guide**: [[Linux]]
> - **Linux Hardening Guide**: [[Harding Linux server]]
> - **250 Linux Scenario Questions**: [[Linux Scenario Based Interview Questions and Answers]]
> - **Related Guides**: [[Bash]] | [[Ports]] | [[Docker]] | [[Ansible]]

---

## 1. Visual LFCS Competency Domains Mind Map

```mermaid
mindmap
  root((LFCS Certification))
    Essential Commands 25%
      File Manipulation find tar cpio
      Pipes Redirections grep sed awk
      Shell Scripting bash variables exit codes
      Archiving gzip bzip2 xz zstd
    System Operation 20%
      Systemd Units service timer mount
      Journalctl Logging and Persistent Logs
      GRUB2 Bootloader and Rescue Mode
      Kernel Modules modprobe lsmod modinfo
      Process Signals kill pkill top htop
    Storage & Filesystems 20%
      LVM pvcreate vgcreate lvcreate lvextend
      Filesystems mkfs.ext4 mkfs.xfs xfs_growfs
      UUID Mounts and fstab Options
      Software RAID mdadm create monitor
      Disk Partitioning gdisk fdisk parted
      Swap Creation mkswap swapon
    Users & Groups 15%
      User Account Lifecycle useradd usermod
      Password Aging chage /etc/shadow
      POSIX ACLs setfacl getfacl default ACLs
      Sudoers visudo NOPASSWD /etc/sudoers.d
      Special Permissions SUID SGID Sticky
    Networking & Firewalls 20%
      NetworkManager nmcli nmtui connection
      Routing and Addressing ip route ip addr
      Firewalls nftables firewalld-cmd iptables
      SSH Hardening sshd_config Key Auth
      Time Synchronization chronyd NTP
```

---

## 2. LFCS Speed Tactics & Exam Environment Best Practices

> [!tip] 5 Vital LFCS Exam Speed Rules
> 1. **Vim Configuration**: Immediately add the following to `~/.vimrc` to speed up editing YAML, configs, and shell scripts:
>    ```vim
>    set tabstop=2 shiftwidth=2 expandtab autoindent number
>    ```
> 2. **Never Edit `/etc/fstab` Without Testing**: Always run `sudo mount -a` after modifying `/etc/fstab`. If there is a syntax error or non-existent UUID, your server will fail to reboot into multi-user target during automated exam grading!
> 3. **Use Tab Completion for `nmcli`**: Never memorize long network parameters. Run `nmcli connection modify <conn-name> [TAB][TAB]` to auto-complete options like `ipv4.addresses`, `ipv4.gateway`, and `ipv4.method manual`.
> 4. **Locate Documentation Fast**: Use `man 5 <filename>` for file formats (e.g., `man 5 fstab`, `man 5 sudoers`, `man 5 systemd.service`).
> 5. **Verify with Command Exit Codes**: After executing any administrative task, immediately verify using `echo $?` (must return `0`) or verify service states with `systemctl is-active <service>`.

---

## 3. Storage Engineering: LVM, RAID & Filesystem Master Recipes

### Recipe 1: End-to-End LVM Creation & Online Dynamic Extension

```mermaid
flowchart TD
    D1[Raw Physical Disks: /dev/sdb, /dev/sdc] -->|pvcreate| PV[Physical Volumes: PV]
    PV -->|vgcreate data_vg| VG[Volume Group: VG data_vg]
    VG -->|lvcreate -L 10G -n app_lv| LV[Logical Volume: LV app_lv]
    LV -->|mkfs.xfs /dev/data_vg/app_lv| FS[XFS Filesystem]
    FS -->|mount to /opt/app| MNT[Mounted Directory: /opt/app]
    
    subgraph Online_Resize ["Live Online Growth (Zero Downtime)"]
        NewDisk[/dev/sdd] -->|pvcreate| NewPV[New PV]
        NewPV -->|vgextend data_vg| VG
        VG -->|lvextend -L +5G -r| ResizedLV[Resized LV + Filesystem Expanded Automatically]
    end
```

```bash
# Task: Create a 5GB Logical Volume named 'production_lv' in volume group 'storage_vg'
# Formatted with XFS and persistently mounted at '/var/data'

# 1. Initialize physical volume
pvcreate /dev/sdb

# 2. Create the volume group with 4MB extent size
vgcreate storage_vg /dev/sdb

# 3. Create the logical volume with 5GB capacity
lvcreate -L 5G -n production_lv storage_vg

# 4. Format with XFS filesystem
mkfs.xfs /dev/storage_vg/production_lv

# 5. Create mount point and retrieve filesystem UUID
mkdir -p /var/data
UUID=$(blkid -s UUID -o value /dev/storage_vg/production_lv)

# 6. Add persistent mount entry in /etc/fstab
echo "UUID=${UUID}  /var/data  xfs  defaults,nofail  0  2" >> /etc/fstab

# 7. Test mount without rebooting
mount -a
df -hT /var/data

# 8. Dynamic Online Extension: Expand volume by +2GB and grow XFS live
lvextend -L +2G -r /dev/storage_vg/production_lv
```

> [!important] Note on Filesystem Resizing
> - The `-r` (`--resizefs`) flag on `lvextend` automatically detects whether the underlying filesystem is **ext4** (calls `resize2fs`) or **xfs** (calls `xfs_growfs`)!
> - Remember: **XFS can only grow, it can never be shrunk!** Ext4 can be shrunk, but must be unmounted first (`umount`, `e2fsck -f`, `resize2fs`, `lvreduce`).

---

### Recipe 2: Software RAID 1 Setup with `mdadm`

```bash
# Task: Create a software RAID 1 mirror array '/dev/md0' using partitions /dev/sdc1 and /dev/sdd1

# 1. Create the RAID 1 array with 2 active disks
mdadm --create /dev/md0 --level=1 --raid-devices=2 /dev/sdc1 /dev/sdd1

# 2. Monitor synchronization progress
cat /proc/mdstat

# 3. Save RAID configuration to persist across reboots
mdadm --detail --scan >> /etc/mdadm/mdadm.conf  # Debian/Ubuntu
# OR: mdadm --detail --scan >> /etc/mdadm.conf   # RHEL/CentOS

# 4. Update initramfs so RAID is assembled during kernel boot
update-initramfs -u  # Debian/Ubuntu
# OR: dracut --force  # RHEL/CentOS
```

---

## 4. Systemd Units, Custom Daemons & Timers

### Recipe 3: Create a Production Custom Systemd Service

```ini
# /etc/systemd/system/data-sync.service
[Unit]
Description=Enterprise Data Synchronization Daemon
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=sysadmin
Group=sysadmin
WorkingDirectory=/opt/sync-tool
ExecStart=/usr/bin/python3 /opt/sync-tool/sync_engine.py --mode=prod
ExecReload=/bin/kill -HUP $MAINPID
Restart=on-failure
RestartSec=5s
LimitNOFILE=65536
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

```bash
# Reload systemd manager configuration
systemctl daemon-reload

# Enable service to start on boot and launch immediately
systemctl enable --now data-sync.service

# Verify service state and inspect runtime logs
systemctl status data-sync.service
journalctl -u data-sync.service -n 50 --no-pager
```

---

### Recipe 4: Replace Cron with Systemd Timers (Modern Standard)

```ini
# /etc/systemd/system/backup.service
[Unit]
Description=Database Daily Backup Task

[Service]
Type=oneshot
ExecStart=/usr/local/bin/backup_database.sh
```

```ini
# /etc/systemd/system/backup.timer
[Unit]
Description=Trigger Database Backup Every Day at 2:30 AM
Requires=backup.service

[Timer]
OnCalendar=*-*-* 02:30:00
Persistent=true

[Install]
WantedBy=timers.target
```

```bash
systemctl daemon-reload
systemctl enable --now backup.timer
systemctl list-timers --all
```

---

## 5. Networking with `nmcli` & Firewall Security

### Recipe 5: Static IP Configuration with `nmcli`

```bash
# 1. Identify active interface names
nmcli device status

# 2. Modify connection 'eth0' with static IPv4, Gateway, and DNS
nmcli connection modify eth0 \
  ipv4.method manual \
  ipv4.addresses 192.168.1.150/24 \
  ipv4.gateway 192.168.1.1 \
  ipv4.dns "8.8.8.8,1.1.1.1"

# 3. Apply changes by reactivating the connection profile
nmcli connection down eth0 && nmcli connection up eth0

# 4. Verify routing table and IP assignment
ip addr show dev eth0
ip route show
```

### Recipe 6: Firewalld Zone Lockdown & Port Forwarding

```bash
# Task: Allow SSH only from admin subnet 10.10.50.0/24, allow HTTP/HTTPS globally, and forward port 8080 to 80

# 1. Verify active zone
firewall-cmd --get-active-zones

# 2. Allow HTTP and HTTPS permanently in public zone
firewall-cmd --zone=public --add-service=http --permanent
firewall-cmd --zone=public --add-service=https --permanent

# 3. Add rich rule to restrict SSH (port 22) to admin management subnet only
firewall-cmd --zone=public --add-rich-rule='rule family="ipv4" source address="10.10.50.0/24" service name="ssh" accept' --permanent
firewall-cmd --zone=public --remove-service=ssh --permanent

# 4. Port forward 8080 TCP to internal port 80
firewall-cmd --zone=public --add-forward-port=port=8080:proto=tcp:toport=80 --permanent

# 5. Reload rules without dropping active connections
firewall-cmd --reload

# 6. Verify active ruleset
firewall-cmd --zone=public --list-all
```

---

## 6. Access Control: SUID, SGID, Sticky Bit & POSIX ACLs

```mermaid
graph TD
    Perms[Special Linux Permission Bits]
    
    Perms --> SUID["SUID: 4000 (u+s)<br>Executes with file owner permissions<br>Example: /usr/bin/passwd"]
    Perms --> SGID["SGID: 2000 (g+s)<br>On directories: new files inherit directory group<br>Example: Shared team folders"]
    Perms --> Sticky["Sticky Bit: 1000 (o+t)<br>Only file owner or root can delete files<br>Example: /tmp"]
```

### Recipe 7: Collaborative Group Folder with SGID and ACLs

```bash
# Task: Create shared directory '/opt/finance_share'
# Group 'finance' has full rwx access; new files must inherit group 'finance'
# User 'auditor' must have read-only access to all current and future files

# 1. Create group and directory
groupadd finance
useradd -m -G finance alice
useradd -m -G finance bob
useradd -m auditor
mkdir -p /opt/finance_share

# 2. Set group ownership and SGID bit
chown root:finance /opt/finance_share
chmod 2770 /opt/finance_share

# 3. Set Default POSIX ACLs for user 'auditor' (applies to future files automatically)
setfacl -m u:auditor:rx /opt/finance_share
setfacl -d -m u:auditor:rx /opt/finance_share

# 4. Set Default POSIX ACLs for group 'finance' (ensures rwx on future files)
setfacl -d -m g:finance:rwx /opt/finance_share

# 5. Verify effective permissions
getfacl /opt/finance_share
```

---

## 7. 50 Rapid-Fire LFCS Exam Terminal Tasks Cheatsheet

| Task Number | Exam Requirement | Copy-Paste Solution | Key Flag Explanation |
|:---:|:---|:---|:---|
| **1** | Find all `.log` files in `/var` modified in last 7 days > 10MB | `find /var -name "*.log" -mtime -7 -size +10M` | `-mtime -7` (< 7 days), `-size +10M` (> 10MB) |
| **2** | Find all files owned by user `developer` and copy to `/backup` | `find /home -user developer -exec cp {} /backup/ \;` | `{}` replaces match, `\;` terminates `-exec` |
| **3** | Create compressed tarball using `zstd` (high ratio) | `tar --zstd -cvf logs.tar.zst /var/log/` | `--zstd` uses modern Zstandard compression |
| **4** | Extract tar archive to a specific destination folder | `tar -xvf archive.tar.gz -C /opt/destination/` | `-C` specifies target extraction directory |
| **5** | Set password to expire every 90 days with 7-day warning | `chage -M 90 -W 7 username` | `-M` max days, `-W` warning days |
| **6** | Lock a user account immediately | `usermod -L username` | Inserts `!` in front of hashed password in `/etc/shadow` |
| **7** | Unlock a locked user account | `usermod -U username` | Removes `!` from `/etc/shadow` |
| **8** | Grant user sudo privileges without asking for password | `echo "deploy ALL=(ALL) NOPASSWD: ALL" > /etc/sudoers.d/deploy` | Drops clean drop-in file into `/etc/sudoers.d/` |
| **9** | Switch default boot target to multi-user (no GUI) | `systemctl set-default multi-user.target` | Updates symlink `/etc/systemd/system/default.target` |
| **10** | Filter journal logs for current boot from service `sshd` | `journalctl -u sshd -b --no-pager` | `-b` filters current boot only |
| **11** | Create swap partition and activate it | `mkswap /dev/sdb2 && swapon /dev/sdb2` | Initialize swap headers and register with kernel |
| **12** | Inspect hardware architecture and CPU sockets | `lscpu` | Reports NUMA nodes, cores per socket, virtualization |
| **13** | Display real-time disk I/O per process | `iotop -o` | `-o` filters only processes actively generating I/O |
| **14** | Display all listening TCP sockets with process names | `ss -tulpn` | `-t` TCP, `-u` UDP, `-l` listen, `-p` process, `-n` numeric |
| **15** | Set system timezone to America/New_York | `timedatectl set-timezone America/New_York` | Updates `/etc/localtime` symlink |
| **16** | Synchronize time with Chrony NTP daemon | `chronyc sources -v` | Displays connected NTP upstream strata and offsets |
| **17** | Change kernel parameter live and persist | `sysctl -w net.ipv4.ip_forward=1 && echo "net.ipv4.ip_forward=1" >> /etc/sysctl.d/99-ipforward.conf` | Modifies `/proc/sys` live and saves drop-in |
| **18** | List all loaded kernel modules matching `kvm` | `lsmod \| grep kvm` | Reads `/proc/modules` |
| **19** | Blacklist kernel module from loading | `echo "blacklist nouveau" > /etc/modprobe.d/blacklist-nouveau.conf` | Instructs `modprobe` to ignore module |
| **20** | Change file ownership recursively | `chown -R www-data:www-data /var/www/html` | `-R` recursive |
