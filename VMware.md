---
title: "Enterprise VMware vSphere, ESXi & Virtualization Master Architecture Guide"
tags:
  - devops
  - virtualization
  - vmware
  - esxi
  - vcenter
  - vsphere
  - vsan
  - sysadmin
  - infrastructure
  - sre
date_created: 2026-11-02
status: complete
---

# Enterprise VMware vSphere, ESXi & Virtualization Master Architecture Guide

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **Cloud & Systems**: [[Linux]] | [[Ports]] | [[Harding Linux server]] | [[Ansible]] | [[Terraform]] | [[AWS]]

---

## 1. Visual Architecture & VMware Ecosystem Mind Map

```mermaid
mindmap
  root((VMware vSphere))
    ESXi Hypervisor Architecture
      Type 1 Bare-Metal VMkernel Microkernel
      vCPU Scheduling NUMA and Co-Scheduling
      Memory Reclamation TPS Ballooning Compression Swap
      PCI Passthrough SR-IOV and DirectPath
    vCenter Server Architecture
      VCSA Appliance Embedded PostgreSQL
      Clusters Resource Pools Shares Limits
      vSphere Lifecycle Manager vLCM
    Virtual Networking
      Virtual Standard Switch vSS vs Distributed Switch vDS
      VMkernel Ports Management vMotion vSAN iSCSI
      VLAN Tagging Modes EST VST VGT
      NIC Teaming Policies Originating Port IP Hash LACP
    Storage Subsystem
      VMFS6 Clustered Filesystem Automatic UNMAP
      vSAN Software Defined Storage Disk Groups
      Disk Formats Thin Lazy Zeroed Eager Zeroed
      Snapshot Chains Delta VMDKs CBT Consolidation
    High Availability & Clustering
      vSphere HA FDM Agent Heartbeat Datastores
      DRS Dynamic Resource Scheduler vMotion Live
      Fault Tolerance FT Lockstep Secondary
      Site Recovery Manager SRM Runbooks
    CLI Automation Toolkit
      esxcli Hardware Network Storage System
      vim-cmd Internal Virtual Machine Control
      PowerCLI PowerShell Orchestration
```

---

## 2. ESXi Kernel, Compute & Memory Reclamation Architecture

```mermaid
graph TD
    subgraph Physical_Hardware ["Bare-Metal Physical Hardware"]
        HW["Hardware: Dual Intel Xeon / AMD EPYC (NUMA Nodes), 1TB ECC RAM, 4x 25GbE NICs, NVMe HBAs"]
        VMK["VMkernel: Type-1 Microkernel Operating System"]
        HW --- VMK
    end

    subgraph Memory_Reclamation ["VMkernel Memory Reclamation Hierarchy (Order of Invocation)"]
        M1["1. Transparent Page Sharing (TPS) - Deduplicates identical 4KB pages in RAM"]
        M2["2. Memory Ballooning (vmmemctl) - Forces guest OS to page idle memory to guest swap"]
        M3["3. Memory Compression - Compresses inactive pages in hypervisor RAM cache"]
        M4["4. Hypervisor Swapping (.vswp) - Pushes guest memory to disk (Severe latency degradation!)"]
        M1 --> M2 --> M3 --> M4
    end

    VMK --> Memory_Reclamation
```

### CPU Virtualization & Troubleshooting CPU Ready (`%RDY`)
- **vCPU Scheduling**: ESXi schedules vCPUs across physical CPU cores using the **Relaxed Co-Scheduler**. If a VM is allocated 8 vCPUs, the VMkernel attempts to schedule all 8 vCPUs simultaneously.
- **CPU Ready Time (`%RDY`)**: The percentage of time a virtual machine is ready to execute instructions on a CPU, but must wait in the hypervisor queue because physical CPU cores are busy:
  - `%RDY < 3%`: Optimal performance.
  - `%RDY 5% - 10%`: Moderate contention; noticeable latency.
  - `%RDY > 10%`: **Severe CPU contention!**
  - **Golden SRE Rule**: Assigning *too many* vCPUs to a VM causes higher `%RDY` times because the co-scheduler struggles to find enough simultaneous idle physical cores! Right-size VMs to fewer vCPUs.

---

## 3. Virtual Networking: vSS vs vDS & VLAN Tagging

```mermaid
graph TD
    subgraph vDS ["vSphere Distributed Switch (vDS) - Managed Centrally via vCenter"]
        DVPortGroup1["dvPortGroup: Production App (VLAN 100)"]
        DVPortGroup2["dvPortGroup: vMotion Dedicated (VLAN 200)"]
        DVPortGroup3["dvPortGroup: Storage / vSAN (VLAN 300)"]
    end

    subgraph ESXi_Host_1 ["ESXi Host 1"]
        Uplink1["Uplink: vmnic0 (25GbE)"]
        Uplink2["Uplink: vmnic1 (25GbE)"]
    end

    subgraph ESXi_Host_2 ["ESXi Host 2"]
        Uplink3["Uplink: vmnic0 (25GbE)"]
        Uplink4["Uplink: vmnic1 (25GbE)"]
    end

    DVPortGroup1 --> Uplink1
    DVPortGroup1 --> Uplink3
    DVPortGroup2 --> Uplink2
    DVPortGroup2 --> Uplink4
```

### VLAN Tagging Modes in vSphere

| Mode | Acronym | Where Tagging Occurs | Switch Port Configuration |
|:---|:---:|:---|:---|
| **External Switch Tagging** | **EST** | Physical Top-of-Rack Switch | Physical switch is configured as an **Access Port** in a single VLAN. vSwitch is unaware of VLANs (VLAN ID 0). |
| **Virtual Switch Tagging** *(Standard)* | **VST** | **vSphere vSwitch / vDS** | Physical switch is configured as a **Trunk Port** (802.1Q). The port group is tagged with the VLAN ID (1–4094). |
| **Virtual Guest Tagging** | **VGT** | **Inside the Guest VM OS** | Physical switch is Trunk. Port group is set to VLAN 4095 (All VLANs). The guest OS driver handles 802.1Q tags (used by virtual routers/firewalls). |

---

## 4. Storage Architecture: VMFS-6, vSAN & Disk Provisioning

### VMDK Disk Provisioning Formats Comparison

```mermaid
graph TD
    subgraph Disk_Formats ["VMDK Disk Provisioning Types"]
        Thin["Thin Provisioning:<br>• Allocates 0GB initially<br>• Grows dynamically as data is written<br>• Highest storage efficiency; risk of datastore oversubscription"]
        Lazy["Thick Provision Lazy Zeroed (Default):<br>• Allocates full capacity upfront on disk<br>• Blocks are zeroed-out only on first write<br>• Fast creation; slight first-write latency penalty"]
        Eager["Thick Provision Eager Zeroed:<br>• Allocates full capacity upfront<br>• All disk blocks zeroed out immediately during creation<br>• Highest performance; required for FT & MSCS clustering"]
    end
```

### Snapshot Chains & Delta Disks Mechanics
When an engineer takes a snapshot of a VM (`app.vmdk`):
1. The base disk `app.vmdk` is instantly locked as **read-only**.
2. A new child delta disk is created: `app-000001.vmdk` (Redo Log).
3. All new writes are directed to the delta disk in 512-byte sectors.
4. **The SRE Snapshot Danger**: Snapshots are **NOT backups**! Delta disks grow continuously. If left unattended for weeks, the delta disk fills the datastore, pausing all VMs on that LUN.
5. **Snapshot Consolidation**: Merges delta blocks back into the parent base disk and deletes delta files without powering off the VM.

---

## 5. High Availability (HA) vs Distributed Resource Scheduler (DRS)

```mermaid
graph LR
    subgraph HA_Workflow ["vSphere HA (Hardware Failure Recovery)"]
        H1[Host 1 Crashes / Hard Power Loss] --> FDM[Fault Domain Manager Agent Detects Failure via Network & Datastore Heartbeats]
        FDM --> Restart[VMs are automatically RESTARTED on surviving Host 2]
    end

    subgraph DRS_Workflow ["vSphere DRS (Load Balancing & Optimization)"]
        D1[Host 1 CPU Saturation > 85%] --> Eval[DRS evaluates cluster load every 5 minutes]
        Eval --> vMotion[Triggers live vMotion migration of VM to Host 2 without downtime!]
    end
```

### vSphere High Availability (HA) Mechanics
- **Agent**: Fault Domain Manager (FDM) runs on every ESXi host. One host is elected **Master**, others are **Slaves**.
- **Heartbeating**: Master exchanges ICMP heartbeats over the management VMkernel network.
- **Datastore Heartbeats**: If network heartbeats stop, the Master inspects shared storage **Datastore Heartbeats** to determine if the slave host has crashed or is merely isolated from the network.
- **Admission Control**: Enforces cluster resource capacity reservations to guarantee that if 1 or 2 ESXi hosts fail simultaneously, sufficient RAM and CPU remain to power on all displaced VMs.

---

## 6. Enterprise `esxcli` & `vim-cmd` Command Master Reference

### 1. Virtual Machine Management (`vim-cmd` & `esxcli`)
```bash
# 1. List all registered virtual machines with VMIDs
vim-cmd vmsvc/getallvms

# 2. Get current power state of VM
vim-cmd vmsvc/power.getstate <vmid>

# 3. Gracefully power off guest OS via VMware Tools
vim-cmd vmsvc/power.shutdown <vmid>

# 4. Force kill a completely hung/frozen virtual machine
esxcli vm process list
esxcli vm process kill --type=force --world-id=<world-id>

# 5. Consolidate snapshot chain on command line
vim-cmd vmsvc/snapshot.consolidate <vmid>
```

### 2. Network Diagnostics (`esxcli network`)
```bash
# 1. Display status, speed, duplex, and link state of physical NICs
esxcli network nic list

# 2. Inspect physical NIC statistics and dropped packet counts
esxcli network nic stats get -n vmnic0

# 3. List active VMkernel interfaces, IPs, and assigned services
esxcli network ip interface ipv4 get

# 4. Ping remote vMotion gateway using specific VMkernel interface and MTU 9000 (Jumbo Frame check)
vmkping -I vmk1 -d -s 8972 192.168.20.1
```

### 3. Storage Diagnostics (`esxcli storage`)
```bash
# 1. List all mounted VMFS datastores, UUIDs, and free capacity
esxcli storage filesystem list

# 2. List all SCSI storage devices (LUNs) attached via Fibre Channel or iSCSI
esxcli storage core device list

# 3. Re-scan storage HBAs for newly mapped SAN LUNs
esxcli storage core adapter rescan --all

# 4. Trigger manual UNMAP space reclamation on VMFS-6 datastore
esxcli storage vmfs unmap -l Datastore_NVMe_01
```

### 4. System & Hardware Telemetry (`esxcli system`)
```bash
# 1. Display ESXi build version and patch level
esxcli system version get

# 2. Check and configure NTP time synchronization daemons
esxcli system ntp get

# 3. Place ESXi host in Maintenance Mode (evacuating VMs via DRS)
esxcli system maintenanceMode set --enable true

# 4. Capture real-time hardware telemetry (CPU, RAM, Disks)
esxtop
```

---

## 7. PowerCLI PowerShell Automation Scripts

```powershell
# ==============================================================================
# Script: Audit-StaleSnapshots.ps1
# Description: Identifies and reports all VM snapshots older than 7 days
# ==============================================================================
Connect-VIServer -Server "vcsa.enterprise.corp" -User "administrator@vsphere.local" -Password "SecretPass2026"

$StaleDays = 7
$CutoffDate = (Get-Date).AddDays(-$StaleDays)

Write-Host "Auditing VM snapshots older than $StaleDays days..." -ForegroundColor Cyan

$StaleSnapshots = Get-VM | Get-Snapshot | Where-Object { $_.Created -lt $CutoffDate }

$Report = foreach ($snap in $StaleSnapshots) {
    [PSCustomObject]@{
        VMName      = $snap.VM.Name
        SnapshotName= $snap.Name
        CreatedDate = $snap.Created
        SizeGB      = [Math]::Round($snap.SizeGB, 2)
        Creator     = $snap.Creator
    }
}

$Report | Format-Table -AutoSize
Write-Host "Total Stale Snapshots Found: $($Report.Count)" -ForegroundColor Yellow

Disconnect-VIServer -Confirm:$false
```

---

## 8. 15 Senior VMware / Enterprise Virtualization Interview Questions

#### Q1: What is the architectural difference between a Type-1 and Type-2 Hypervisor?
- **Type-1 Hypervisor (Bare-Metal, e.g. VMware ESXi)**: Installs and runs directly on physical bare-metal server hardware without an underlying host operating system. The hypervisor kernel (VMkernel) controls all CPU scheduling, memory management, and hardware device drivers directly. Highest performance and security.
- **Type-2 Hypervisor (Hosted, e.g. VMware Workstation, VirtualBox)**: Runs as an application inside a host operating system (Windows or Linux). Hardware access must traverse the host OS kernel, introducing latency and performance overhead.

#### Q2: How does vMotion achieve zero-downtime live migration of virtual machines?
1. **Initial Memory Copy**: vMotion copies the VM's memory pages across the dedicated vMotion network to the destination ESXi host while the VM continues running on the source host.
2. **Memory Bitmap Tracking**: As memory is being transferred, the VMkernel tracks pages modified by the guest OS in a memory bitmap (dirty pages).
3. **Iterative Copying**: Successive passes copy dirty pages until the delta is small enough.
4. **Quiesce & Cutover (Milliseconds)**: vMotion momentarily suspends the VM (typically < 100ms), transfers the final bitmap state and CPU registers, and activates the VM on the destination host.
5. **Reverse ARP**: The destination host broadcasts a Reverse ARP (RARP) packet so physical network switches update their MAC address tables to route traffic to the new switch port.

#### Q3: What is the exact difference between vSphere HA and vSphere Fault Tolerance (FT)?
- **vSphere HA**: High Availability. Provides **cold restart recovery**. When a physical host dies, VMs on that host are automatically rebooted on surviving hosts in the cluster. Downtime is equal to the time required for the guest OS and applications to reboot (1–3 minutes). $RPO > 0$, $RTO > 0$.
- **vSphere Fault Tolerance (FT)**: Continuous availability. Runs a **live, secondary shadow VM in lockstep** on a separate physical host using vLockstep technology. If the primary host fails, the secondary VM steps in instantaneously with **zero downtime, zero packet loss, and zero data loss ($RPO = 0, RTO = 0$)**.

#### Q4: What is the difference between Virtual Standard Switch (vSS) and vSphere Distributed Switch (vDS)?
- **vSS**: Configured and maintained **individually on each physical ESXi host**. If you have 50 hosts, you must configure port groups, VLANs, and security policies 50 separate times. Does not support advanced features like LACP, NetFlow, or Port Mirroring.
- **vDS**: Configured and managed **centrally at the vCenter Server level**. A single virtual switch spans across hundreds of ESXi hosts. Configuration changes automatically synchronize across all hosts. Supports enterprise features: LACP, Private VLANs (PVLAN), ingress/egress traffic shaping, and Network I/O Control (NIOC).

#### Q5: How does Memory Ballooning (`vmmemctl`) work?
Memory ballooning is an ESXi memory reclamation technique that operates via the VMware Tools balloon driver inside the guest OS:
1. When ESXi experiences memory pressure, the VMkernel instructs the balloon driver to inflate.
2. The balloon driver requests memory from the guest OS kernel.
3. The guest OS allocates idle physical RAM pages to the balloon, forcing the guest OS to page its own low-priority processes to its internal swap file.
4. The guest driver informs the VMkernel which physical memory pages it was assigned.
5. The VMkernel reclaims those physical host RAM pages for other VMs without inducing hypervisor swapping!

#### Q6: What is Changed Block Tracking (CBT) and why is it critical for enterprise backup software?
CBT is a VMkernel feature that tracks disk blocks that have changed since a specific point in time (snapshot).
- Backup solutions (Veeam, Commvault) query the CBT API (`*ctk.vmdk`) to identify **only the specific blocks modified since the last backup run**.
- This enables incremental backups of multi-terabyte virtual machines in minutes rather than reading the entire disk, drastically reducing network and storage I/O.

#### Q7: What are the three VMkernel network traffic types that require network isolation?
1. **vMotion Traffic**: Unencrypted state transfers across hosts. Must run on a dedicated, non-routed VLAN or 10/25GbE link to prevent saturating production app traffic.
2. **vSAN Traffic**: Extremely sensitive to latency (< 1ms). Requires dedicated 10GbE/25GbE interfaces.
3. **Management Network**: Access to the ESXi host console and DCUI. Must be isolated on a secure out-of-band management VLAN.

#### Q8: What is the difference between Storage vMotion and standard vMotion?
- **Standard vMotion**: Migrates active VM compute (CPU state and RAM) to another ESXi host while keeping virtual disk files on the same shared datastore.
- **Storage vMotion**: Migrates virtual disk files (`.vmdk`, `.vmx`) from one datastore (e.g. slow spinning HDD SAN) to another datastore (e.g. ultra-fast NVMe array) while the VM remains powered on and serving user traffic.

#### Q9: What happens when an ESXi host experiences a "PSOD" (Purple Screen of Death)?
A PSOD is a fatal kernel panic in the VMkernel. When the VMkernel encounters an unrecoverable hardware fault (MCE - Machine Check Exception, RAM parity error) or software panic:
1. It halts all running CPU instructions to prevent data corruption.
2. It dumps the current CPU register states, backtrace, and kernel stack memory to a designated core dump partition.
3. It displays a diagnostic purple screen on the console.
vSphere HA detects the host failure via lost heartbeats and reboots the affected VMs on surviving cluster hosts.

#### Q10: What is Storage I/O Control (SIOC)?
SIOC dynamically allocates storage bandwidth to virtual machines when a shared datastore experiences disk latency contention (e.g. latency exceeds 30ms). It throttles low-priority VMs based on assigned **Storage Shares** to ensure critical production database VMs receive guaranteed IOPS.

#### Q11: What is the purpose of the `.vswp` (Virtual Swap) file?
When a VM powers on, ESXi creates a `.vswp` file on the datastore equal in size to:
$$\text{Swap File Size} = \text{Allocated VM RAM} - \text{Memory Reservation}$$
If a VM is given 16GB RAM with 0GB reservation, a 16GB `.vswp` file is created. If host RAM is completely exhausted and ballooning fails, the VMkernel pushes guest pages directly to this disk file.

#### Q12: How does vSphere Distributed Resource Scheduler (DRS) evaluate cluster balance?
DRS evaluates cluster load every **5 minutes** by calculating a target cluster balance score. It evaluates CPU and memory demand (not just allocation) across all hosts. If migration recommendations exceed the configured **migration threshold** (conservative to aggressive), DRS executes live vMotion migrations to rebalance the cluster.

#### Q13: What is the difference between VM-Host Affinity and Anti-Affinity rules?
- **VM-VM Anti-Affinity**: Enforces that two specific VMs (e.g. two Active Directory Domain Controllers or two NGINX proxies) **must never run on the same physical host**, guaranteeing high availability during a host crash.
- **VM-Host Affinity**: Dictates that specific VMs must run on designated physical hosts (often required for per-socket software licensing models like Oracle or Microsoft SQL Server).

#### Q14: What is the purpose of VMware Tools?
VMware Tools is a suite of in-guest utilities and drivers:
1. **Device Drivers**: High-performance VMXNET3 virtual NIC driver and PVSCSI (Paravirtual SCSI) storage controller driver.
2. **Memory Management**: Enables the balloon driver (`vmmemctl`).
3. **Operational Control**: Allows vCenter to read guest IP addresses, execute clean OS shutdowns, and coordinate application-consistent VSS volume snapshots.

#### Q15: How does vSAN achieve fault tolerance without traditional RAID controllers?
vSAN pools local NVMe and SSD storage across physical ESXi hosts into a single shared distributed datastore. It enforces resilience in software using **Storage Policies (Failures to Tolerate - FTT)**:
- **FTT=1 (RAID-1 Mirroring)**: Creates 2 identical object replicas on separate hosts plus 1 witness component (requires minimum 3 hosts). Tolerates 1 host failure.
- **FTT=2 (RAID-6 Erasure Coding)**: Uses $4+2$ parity striping (requires minimum 6 hosts). Tolerates 2 simultaneous host failures with only 1.5x storage overhead.
