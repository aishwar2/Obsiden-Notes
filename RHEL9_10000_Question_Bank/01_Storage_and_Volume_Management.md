---
title: "RHEL 9 Domain 01: Storage & Volume Management (#00001 - #01000)"
tags:
  - rhel9
  - storage
  - lvm
  - xfs
  - ext4
  - fstab
  - rhcsa
created: 2026-11-04
updated: 2026-11-04
---

# 💾 Domain 01: Storage & Volume Management (#00001 - #01000)

> 📚 **Part of RHEL 9 10,000 Question Bank** | Master Index: [[00_RHEL9_10000_Master_Study_Map]]  
> **Domain:** Storage & Volume Management | **Scenarios:** 1,000 Labs (#00001 – #01000)

---

## 🗺️ Storage Architecture & LVM Stack

```mermaid
flowchart TD
    Disk["Raw Block Devices<br>(/dev/sdb, /dev/sdc, /dev/nvme0n1)"]
    PV["Physical Volumes (PV)<br>pvcreate /dev/sdb1"]
    VG["Volume Groups (VG)<br>vgcreate vg_data /dev/sdb1"]
    LV["Logical Volumes (LV)<br>lvcreate -L 20G -n lv_db vg_data"]
    FS["Filesystems (XFS / Ext4)<br>mkfs.xfs /dev/vg_data/lv_db"]
    Mount["Persistent Mounts (/etc/fstab)<br>/var/lib/data_store_X"]

    Disk --> PV --> VG --> LV --> FS --> Mount
```

---

## ⚡ Core CLI Cheat Sheet

| Task | Command | Exam Pro-Tip |
| :--- | :--- | :--- |
| **Inspect Physical Volumes** | `pvs` or `pvdisplay` | Check free PE (Physical Extents). |
| **Inspect Volume Groups** | `vgs` or `vgdisplay` | Verify unallocated extents before extending LV. |
| **Inspect Logical Volumes** | `lvs` or `lvdisplay` | Check LV size, volume path, and thin pool attributes. |
| **Extend LV + Filesystem (Online)** | `lvextend -L +500M -r /dev/vg/lv` | Always use `-r` (resizefs) to grow XFS/ext4 automatically in one command! |
| **Grow XFS Manually** | `xfs_growfs /mountpoint` | XFS takes the **mount point**, NOT the block device! Cannot be shrunk. |
| **Grow Ext4 Manually** | `resize2fs /dev/vg/lv` | Ext4 takes the **device node**. Can grow online. |
| **Create Swap File** | `dd if=/dev/zero of=/swapfile bs=1M count=512` | Always `chmod 600 /swapfile` before formatting! |
| **Activate Swap** | `mkswap /swapfile && swapon /swapfile` | Persist in `/etc/fstab` with defaults `0 0`. |
| **Set POSIX ACLs** | `setfacl -m u:username:rw /path/file` | Use `-d` for directory default ACL inheritance. |
| **Inspect POSIX ACLs** | `getfacl /path/file` | Notice the `+` sign in `ls -l` permissions. |
| **Lock File with Immutable** | `chattr +i /path/file` | Even root cannot modify, rename, or delete until `-i`. |

---

## 🛠️ Core Incident Patterns & Solutions (Q00001 - Q01000)

### Incident Pattern 1: Online LVM Volume & XFS Filesystem Extension
**Scenarios:** `#00001`, `#00011`, `#00021`, ...  
**Difficulty:** Senior SRE | **Target Time:** 2 mins

#### 📝 Scenario Description
A production database volume mounted at `/var/lib/data_store_X` on logical volume `/dev/vg_data_X/lv_data_X` is running out of disk space, triggering alert thresholds. Extend the logical volume by 400MB and grow the underlying XFS filesystem without unmounting or taking service downtime.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Inspect available space in the underlying volume group
vgs vg_data_X

# 2. Extend logical volume and automatically grow filesystem online with -r
lvextend -L +400M -r /dev/vg_data_X/lv_data_X

# Or alternatively execute the two atomic steps:
# lvextend -L +400M /dev/vg_data_X/lv_data_X
# xfs_growfs /var/lib/data_store_X
```

#### 🔍 Verification
```bash
# Verify new filesystem capacity
df -h /var/lib/data_store_X
# Output must show filesystem grew by 400MB
```

#### 🧠 Key Explanation & Exam Hints
> [!tip] Never Forget the `-r` Flag
> `lvextend -r` invokes `fsadm`, which queries whether the underlying filesystem is XFS or Ext4 and executes the corresponding growth tool automatically. This prevents the common exam mistake of extending the LV block device while forgetting to expand the filesystem!

---

### Incident Pattern 2: Corrupted `/etc/fstab` Boot Blocker Recovery
**Scenarios:** `#00002`, `#00012`, `#00022`, ...  
**Difficulty:** Production Firefighter | **Target Time:** 3 mins

#### 📝 Scenario Description
An invalid UUID or unreachable NFS share `/mnt/backup_nas_X` was added to `/etc/fstab` without the `nofail` option. On system reboot, systemd drops into emergency mode because the mount target dependency fails. Clean up the corrupted entry or add safety parameters.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Test current fstab syntax without rebooting
mount -a

# 2. Locate broken entries in /etc/fstab
grep -n "backup_nas" /etc/fstab

# 3. Safely delete the broken entry or append nofail mount option
sed -i '/backup_nas/d' /etc/fstab

# 4. Re-verify mount syntax
mount -a
echo $? # Must return 0
```

#### 🧠 Key Explanation & Exam Hints
> [!caution] Always Run `mount -a` Before Rebooting
> In production and the RHCSA exam, **always** execute `mount -a` immediately after modifying `/etc/fstab`. If `mount -a` returns any error or hangs, fix it immediately; otherwise, the machine will fail to boot upon reboot evaluation!

---

### Incident Pattern 3: Dedicated Swap File Provisioning & Persistent Activation
**Scenarios:** `#00003`, `#00013`, `#00023`, ...  
**Difficulty:** Junior SysAdmin | **Target Time:** 3 mins

#### 📝 Scenario Description
Node memory pressure requires allocating an auxiliary 256MB swap file at `/swapfile_X`. Secure file permissions to `0600`, format with swap signature, activate into memory, and persist across reboots in `/etc/fstab`.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Allocate continuous zeroed space
dd if=/dev/zero of=/swapfile_X bs=1M count=256 status=progress

# 2. Enforce strict permissions (required by security audits and swapon)
chmod 600 /swapfile_X

# 3. Format swap structure
mkswap /swapfile_X

# 4. Activate live swap space
swapon /swapfile_X

# 5. Persist in /etc/fstab
echo "/swapfile_X none swap defaults 0 0" >> /etc/fstab

# 6. Verify active swap pools
swapon --show
```

---

### Incident Pattern 4: POSIX Access Control Lists (ACLs) for Auditor Access
**Scenarios:** `#00004`, `#00014`, `#00024`, ...  
**Difficulty:** Junior SysAdmin | **Target Time:** 2 mins

#### 📝 Scenario Description
User `auditor_X` requires read-write permissions on `/var/log/finance_report_X.csv`. The file is owned by `root:root` with base permissions `0600`. Grant `auditor_X` access without altering file ownership or adding them to the root group.

#### 💡 Step-by-Step Solution Commands
```bash
# 1. Apply user ACL entry
setfacl -m u:auditor_X:rw /var/log/finance_report_X.csv

# 2. Verify ACL entries
getfacl /var/log/finance_report_X.csv

# 3. Test access as auditor_X
sudo -u auditor_X head -n 5 /var/log/finance_report_X.csv
```

---

## 📋 Domain 01 Mastery Checklist
- [ ] Can create, extend, and monitor Physical Volumes (`pvs`), Volume Groups (`vgs`), and Logical Volumes (`lvs`).
- [ ] Understand difference between `xfs_growfs` (online only, mount point) vs `resize2fs` (Ext4).
- [ ] Can write error-free `/etc/fstab` lines (`UUID=... /mount xfs defaults 0 0`).
- [ ] Master swap configuration with `dd`, `chmod 600`, `mkswap`, `swapon`.
- [ ] Can configure file and default directory ACLs using `setfacl` and `getfacl`.
- [ ] Can protect sensitive logs with `chattr +i` and view attributes with `lsattr`.
