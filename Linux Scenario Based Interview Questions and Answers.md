
> [!info]
> This document is a comprehensive collection of 250 real-world, scenario-based Linux administration and DevOps interview questions and answers, fully structured and styled for easy study.

## 🗺️ Study Guide Index & Categories
Click on any category below to jump directly to its questions:

* [Backups, Logging & Scheduling](#backups-logging--scheduling) (27 Questions)
* [Containers & Virtualization](#containers--virtualization) (31 Questions)
* [Filesystem & Storage Administration](#filesystem--storage-administration) (18 Questions)
* [General System Administration](#general-system-administration) (28 Questions)
* [Networking & Firewall Troubleshooting](#networking--firewall-troubleshooting) (48 Questions)
* [Package Management](#package-management) (10 Questions)
* [Process Management & System Performance](#process-management--system-performance) (13 Questions)
* [User Management, Permissions & Security](#user-management-permissions--security) (75 Questions)

---

## 🔒 Linux File Permissions Cheat Sheet
Often referenced in permission questions (e.g. Q2, Q61):

| Octal | Binary | Representation | Permission Level |
| :--- | :--- | :--- | :--- |
| **7** | `111` | `rwx` | Read, Write, and Execute (Full control) |
| **6** | `110` | `rw-` | Read and Write |
| **5** | `101` | `r-x` | Read and Execute |
| **4** | `100` | `r--` | Read Only |
| **3** | `011` | `-wx` | Write and Execute |
| **2** | `010` | `-w-` | Write Only |
| **1** | `001` | `--x` | Execute Only |
| **0** | `000` | `---` | No Permissions |

## 📡 Network Diagnostics Flowchart
Useful for network scenarios (e.g. Q5, Q56, Q77):

```mermaid
graph TD
    A[Server Unreachable] --> B{Ping Server IP}
    B -- Fails --> C[Check Local Route / Gateway]
    B -- Succeeds --> D{Nslookup Domain}
    D -- Fails --> E[Check /etc/resolv.conf Nameservers]
    D -- Succeeds --> F{NC / Telnet Port}
    F -- Fails --> G[Check iptables / UFW Firewall Settings]
    F -- Succeeds --> H[Service is reachable but check App Logs]
```

---

## Backups, Logging & Scheduling

> [!question] Q3: How do you recursively delete all .log files in a directory?
> 
> 
> 
> 
> 
> 
> 
> ```bash
> find /path/to/directory -name "*.log" -type f -delete
> ```
> ​ -name "*.log": Matches files with .log extension.
> ​ -type f: Targets only files.
> ​ -delete: Deletes the files found.

> [!question] Q14: How would you write a script to archive logs older than 7 days?
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> find /var/log -type f -mtime +7 -exec tar -rvf old_logs.tar {} \; -exec rm {} \;​
> ​
> 
> ​
> 
> ○​ -mtime +7: Finds files older than 7 days.
> ○​ -exec: Executes tar to archive and rm to delete.
> ```

> [!question] Q20: How do you find the top 10 largest files in a directory?
> 
> 
> 
> ```bash
> find /path/to/dir -type f -exec du -h {} + | sort -rh | head
> ```
> -n 10
> Backup and Restore

> [!question] Q21: How do you back up a directory using rsync?
> 
> 
> ```bash
> rsync -av /source/directory /destination/directory
> ```
> ​ -a: Archive mode.
> ​ -v: Verbose output.

> [!question] Q22: How do you restore files from a tar backup?
> 
> 
> ```bash
> tar -xvf backup.tar -C /restore/path
> ```

> [!question] Q24: How do you view the last 50 lines of a log file?​ ​

​
> 
> 
> tail -n 50 /var/log/syslog

> [!question] Q49: How do you find specific error messages in a log file?
> 
> 
> grep "ERROR" /var/log/syslog

> [!question] Q50: How do you monitor a log file in real-time?
> 
> 
> tail -f /var/log/syslog

> [!question] Q58: How do you check which services are enabled to start at boot?
> 
> 
> ```bash
> systemctl list-unit-files --type=service | grep enabled​
> ```
> 

> [!question] Q63: Write a script to check if a service is running and restart it if it’s not.​ ​
​

​
> 
> ```bash
> #!/bin/bash
> ​
> 
> SERVICE=nginx
> if ! systemctl is-active --quiet $SERVICE; then
> systemctl restart $SERVICE
> echo "$SERVICE was down and has been restarted."
> else
> echo "$SERVICE is running."
> fi
> ```

> [!question] Q69: How do you schedule a daily backup with cron? ●​
> 
> Edit the cron jobs:​
> 
> ```bash
> crontab -e​
> ```
> Add the job:​
> 
> 0 2 * * * tar -czf /backup/$(date +\%F).tar.gz /data

> [!question] Q89: How do you restore files from a compressed tar archive?
> 
> 
> 
> ```bash
> tar -xvzf backup.tar.gz -C /restore/path
> ```

> [!question] Q91: How do you archive logs older than 60 days?
> 
> 
> 
> ```bash
> find /var/log -type f -mtime +60 -exec tar -rvf old_logs.tar {} \; -exec rm {} \;
> ```

> [!question] Q134: Write a script to back up a directory and log the output.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> DIR=$1
> BACKUP_DIR="/backup/$(date +%F)"​
> ​
> 
> ​
> mkdir -p $BACKUP_DIR
> tar -czf $BACKUP_DIR/backup.tar.gz $DIR >
> /var/log/backup.log 2>&1
> echo "Backup completed. Log available at
> /var/log/backup.log."
> ```

> [!question] Q139: How do you take an incremental backup with rsync?
> 
> 
> 
> ```bash
> rsync -av --delete /source /destination
> ```

> [!question] Q140: How do you restore a specific file from a tar archive?
> 
> 
> 
> ```bash
> tar -xvzf backup.tar.gz path/to/file
> ```

> [!question] Q141: How do you find the most frequent error in a log file?
> 
> 
> 
> grep "ERROR" /var/log/syslog | awk '{print $NF}' | sort |
> uniq -c | sort -nr | head -n 1

> [!question] Q164: How do you restore files from an incremental backup? ●​
> 
> Extract the full backup first:​
> 
> ```bash
> tar -xvzf full_backup.tar.gz -C /restore_path​
> ```
> Extract the incremental backups in order:​
> 
> ```bash
> tar -xvzf incremental_backup.tar.gz -C /restore_path
> ```

> [!question] Q190: How do you restore a system from a tar backup?
> 
> 
> 
> ```bash
> tar -xvzf backup.tar.gz -C /
> ```
> 
> 
> 

> [!question] Q213: How do you verify the integrity of a backup file? ●​
> 
> Generate a checksum:​
> 
> ```bash
> md5sum backup.tar.gz
> ```
> 1.​ Compare it with the original checksum.​
> 
> 
> 
> 

> [!question] Q230: How do you migrate data from one disk to another?
> 
> 
> 
> ```bash
> rsync -av /source/ /destination/
> ```

> [!question] Q232: How do you set up incremental backups with rsync?
> 
> 
> 
> ```bash
> rsync -av --link-dest=/previous/backup /source/ /new/backup/
> ```

> [!question] Q240: Write a script to backup logs and delete the originals after backup.
> 
> ```bash
> #!/bin/bash
> ​
> 
> LOG_DIR="/var/log"​
> ​
> 
> ​
> BACKUP_DIR="/backup"
> mkdir -p $BACKUP_DIR
> tar -czf $BACKUP_DIR/logs_$(date +%F).tar.gz $LOG_DIR/*.log
> rm $LOG_DIR/*.log
> ```

> [!question] Q245: How do you create a differential backup using rsync?
> 
> 
> ```bash
> rsync -av --compare-dest=/path/to/previous/backup /source/
> ```
> /path/to/current/backup/

> [!question] Q246: How do you restore permissions from a backup? ●​
> 
> Use getfacl and setfacl:
> Backup permissions:​
> 
> ```bash
> getfacl -R /path/to/directory > permissions.acl​
> ```
> Restore permissions:​
> 
> ```bash
> setfacl --restore=permissions.acl
> ```

> [!question] Q247: How do you filter logs for a specific date range?
> 
> 
> 
> awk '/2025-01-20/,/2025-01-21/' /var/log/syslog

> [!question] Q248: How do you monitor changes to a log file?
> 
> Use tail with -f:​
> 
> tail -f /var/log/syslog

---

## Containers & Virtualization

> [!question] Q19: How do you extend a mounted LVM partition? ●​
> 
> Increase the logical volume:​
> 
> ```bash
> sudo lvextend -L +10G /dev/mapper/vol_group-lv_name​
> ```
> 
> 
> 
> 
> Resize the filesystem:​
> ```bash
> sudo resize2fs /dev/mapper/vol_group-lv_name
> ```

> [!question] Q31: How do you list all running virtual machines in KVM?
> 
> 
> ```bash
> virsh list
> ```

> [!question] Q32: How do you create a virtual machine in VirtualBox from the command line?
> 
> 
> VBoxManage createvm --name VMName --register

> [!question] Q33: How do you check running Docker containers?
> 
> 
> ```bash
> docker ps
> ```

> [!question] Q34: How do you restart a Kubernetes pod?
> 
> 
> ```bash
> kubectl rollout restart deployment <deployment_name>
> ```

> [!question] Q68: How do you take a snapshot of an LVM volume? ●​
> 
> Create a snapshot:​
> ```bash
> sudo lvcreate --size 1G --snapshot --name snap_name
> ```
> /dev/vol_group/lv_name​
> Mount the snapshot (optional):​
> 
> ```bash
> sudo mount /dev/vol_group/snap_name /mnt
> ```

> [!question] Q96: How do you list available virtual machines in KVM?
> 
> 
> 
> ```bash
> virsh list --all
> ```

> [!question] Q97: How do you take a snapshot of a running VM in KVM?
> 
> 
> 
> 
> 
> ```bash
> virsh snapshot-create-as <vm_name> <snapshot_name>
> ```

> [!question] Q98: How do you restart all Docker containers?
> 
> 
> 
> ```bash
> docker restart $(docker ps -q)
> ```

> [!question] Q99: How do you check the status of Kubernetes pods?
> 
> 
> 
> ```bash
> kubectl get pods
> ```

> [!question] Q121: How do you shut down a running VM in KVM?
> 
> 
> 
> ```bash
> virsh shutdown <vm_name>
> ```

> [!question] Q122: How do you configure a network bridge for a VM in KVM? ●​
> 
> Edit the network configuration file:​
> 
> ```bash
> sudo vi /etc/sysconfig/network-scripts/ifcfg-br0
> ```
> Add bridge configuration:​
> makefile​
> 
> 
> 
> 
> 
> DEVICE=br0
> TYPE=Bridge
> BOOTPROTO=dhcp
> ONBOOT=yes

> [!question] Q123: How do you check the logs of a specific Docker container?
> 
> 
> 
> ```bash
> docker logs <container_id>
> ```

> [!question] Q124: How do you delete all stopped Docker containers?
> 
> 
> 
> ```bash
> docker container prune
> ```

> [!question] Q147: How do you clone a virtual machine in KVM?
> 
> 
> 
> ```bash
> virt-clone --original <vm_name> --name <new_vm_name> --file
> ```
> /var/lib/libvirt/images/new_vm.img

> [!question] Q149: How do you delete unused Docker images?
> 
> 
> 
> ```bash
> docker image prune
> ```

> [!question] Q150: How do you deploy a Kubernetes pod using a YAML file?
> 
> 
> 
> ```bash
> kubectl apply -f pod.yaml
> ```

> [!question] Q156: How do you display a summary of system performance?
> 
> 
> 
> vmstat 1 5
> ​ 1 5: Collects data every second for 5 iterations.

> [!question] Q171: How do you create a snapshot of a virtual machine in KVM?
> 
> 
> 
> ```bash
> virsh snapshot-create-as <vm_name> <snapshot_name>
> ```

> [!question] Q172: How do you configure networking for a VM to use NAT in KVM? ●​
> 
> Edit the virsh network configuration:​
> 
> ```bash
> virsh net-edit default
> ```
> 1.​ Ensure the <forward mode='nat'/> tag is present.

> [!question] Q173: How do you restart a Kubernetes deployment?
> 
> 
> 
> ```bash
> kubectl rollout restart deployment <deployment_name>
> ```

> [!question] Q174: How do you inspect the Docker network?
> 
> 
> 
> ```bash
> docker network inspect <network_name>
> ```

> [!question] Q189: How do you create a snapshot of an LVM volume? ●​
> 
> Create the snapshot:​
> 
> ```bash
> sudo lvcreate --size 1G --snapshot --name snap_name
> ```
> /dev/vol_group/lv_name​
> Mount the snapshot:​
> 
> ```bash
> sudo mount /dev/vol_group/snap_name /mnt
> ```

> [!question] Q197: How do you migrate a VM to another host in KVM?
> 
> 
> 
> ```bash
> virsh migrate --live <vm_name>
> ```
> qemu+ssh://<destination_host>/system

> [!question] Q198: How do you resize a virtual disk in KVM? ●​
> 
> Resize the disk:​
> 
> qemu-img resize /path/to/disk.img +10G
> 1.​ Extend the filesystem inside the VM.
> 
> 
> 
> 
> 

> [!question] Q199: How do you update an image in a Kubernetes deployment?
> 
> 
> 
> ```bash
> kubectl set image deployment/<deployment_name>
> ```
> <container_name>=<new_image>

> [!question] Q200: How do you clean up unused volumes in Docker?
> 
> 
> 
> ```bash
> docker volume prune
> ```

> [!question] Q221: How do you start a VM using virsh?
> 
> 
> 
> ```bash
> virsh start <vm_name>
> ```

> [!question] Q222: How do you display the console output of a VM?
> 
> 
> 
> ```bash
> virsh console <vm_name>
> ```

> [!question] Q223: How do you view resource usage of a Kubernetes pod?
> 
> 
> 
> ```bash
> kubectl top pod <pod_name>
> ```

> [!question] Q224: How do you build a Docker image from a Dockerfile?
> 
> 
> 
> ```bash
> docker build -t <image_name>:<tag> .
> ```

---

## Filesystem & Storage Administration

> [!question] Q1: How would you find all files larger than 100MB in a directory and its subdirectories?
> 
> Use the find command:​
> 
> ```bash
> find /path/to/directory -type f -size +100M
> ```
> ​ -type f: Finds only files.
> ​ -size +100M: Specifies files larger than 100MB.

> [!question] Q17: What steps would you take to troubleshoot a slow server? ●​
> 
> Check CPU usage:​
> 
> Top​
> Analyze disk usage:​
> 
> ```bash
> df -h​
> ```
> 
> 
> 
> Inspect running processes:​
> 
> ```bash
> ps aux --sort=-%cpu | head​
> ```
> Check I/O operations:​
> 
> ```bash
> iostat -x 2​
> ```
> Verify memory usage:​
> 
> ```bash
> free -m
> ```

> [!question] Q35: How do you troubleshoot if a Linux system fails to boot? ●​
> 
> 1.​ Boot into recovery mode or single-user mode.
> 2.​ Check logs in /var/log/boot.log or /var/log/messages.
> Verify the GRUB configuration:​
> cat /boot/grub2/grub.cfg​
> Check disk integrity:​
> 
> 
> 
> 
> 
> 
> ```bash
> fsck /dev/sdX​
> ```
> Reinstall GRUB if required:​
> 
> grub2-install /dev/sdX

> [!question] Q41: How do you check for disk usage by each directory in the current path?
> 
> 
> ```bash
> du -sh *
> ```

> [!question] Q42: How do you create and mount an ext4 filesystem? ●​
> 
> Create the filesystem:​
> 
> mkfs.ext4 /dev/sdX​
> Mount the filesystem:​
> 
> mount /dev/sdX /mnt

> [!question] Q62: Write a script to monitor disk usage and send an email alert if usage exceeds 80%.
> 
> ```bash
> #!/bin/bash
> ​
> 
> THRESHOLD=80
> USAGE=$(df -h / | grep -v Filesystem | awk '{print $5}' |
> sed 's/%//')
> if [ "$USAGE" -gt "$THRESHOLD" ]; then
> echo "Disk usage is at ${USAGE}% on $(hostname)" | mail
> -s "Disk Usage Alert" user@example.com
> fi
> ```

> [!question] Q82: Write a script to display the top 5 largest files in a directory.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> du -ah $1 | sort -rh | head -n 5
> ```

> [!question] Q85: How do you check the inode usage on a filesystem?
> 
> 
> ```bash
> df -i
> ```

> [!question] Q106: How do you find the top 5 CPU-consuming processes?
> 
> 
> ```bash
> ps -eo pid,ppid,cmd,%mem,%cpu --sort=-%cpu | head -n 5
> ```

> [!question] Q107: Write a script to check if a directory exists and create it if not.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> DIR=$1
> if [ ! -d "$DIR" ]; then
> mkdir -p "$DIR"
> echo "Directory $DIR created."
> else
> echo "Directory $DIR already exists."
> fi
> ```

> [!question] Q109: How do you display disk usage for a specific directory in a human-readable format?
> 
> 
> 
> ```bash
> du -sh /path/to/directory
> ```

> [!question] Q116: How do you delete log files older than 90 days?
> 
> 
> 
> ```bash
> find /var/log -type f -mtime +90 -exec rm -f {} \;
> ```

> [!question] Q158: Write a script to check disk usage and send an email alert if it exceeds 90%.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> ​
> ​
> 
> ​
> 
> THRESHOLD=90
> USAGE=$(df -h / | grep / | awk '{print $5}' | sed 's/%//')
> if [ "$USAGE" -gt "$THRESHOLD" ]; then
> echo "Disk usage is at ${USAGE}% on $(hostname)" | mail
> -s "Disk Usage Alert" admin@example.com
> fi
> ```

> [!question] Q160: How do you find disk partitions and their usage?
> 
> 
> 
> ```bash
> lsblk
> ```

> [!question] Q206: How do you find disk latency using iostat?​ ​

​
> 
> 
> 
> ```bash
> iostat -x
> ```
> ​ Check await and svctm columns for latency.

> [!question] Q207: Write a script to find the largest file in a directory.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> find $1 -type f -exec du -h {} + | sort -rh | head -n 1
> ```

> [!question] Q218: How do you list the system’s block devices?
> 
> 
> 
> ```bash
> lsblk
> ```

> [!question] Q239: Write a script to list all files modified in the last 7 days.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> find $1 -type f -mtime -7
> ```

---

## General System Administration

> [!question] Q10: How do you list all services and their statuses?
> 
> 
> 
> ```bash
> systemctl list-units --type=service
> ```

> [!question] Q13: Write a script to check if a file exists and display its permissions.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> FILE=$1
> if [ -e "$FILE" ]; then
> echo "File exists."
> ls -l "$FILE" | awk '{print $1}'
> else
> echo "File does not exist."
> fi
> ○​ Usage: ./script.sh filename
> ```

> [!question] Q25: How do you check which kernel modules are currently loaded?
> 
> 
> lsmod

> [!question] Q51: How do you check the current Linux kernel version?
> 
> 
> uname -r

> [!question] Q55: Write a script to print the number of files in a directory.
> 
> ```bash
> #!/bin/bash
> ​
> 
> DIR=$1
> if [ -d "$DIR" ]; then
> echo "Number of files in $DIR: $(ls -1 $DIR | wc -l)"
> else
> echo "$DIR is not a directory."
> fi
> ```

> [!question] Q100: How do you determine the Linux distribution and version?
> 
> 
> 
> lsb_release -a​
> Or:​
> 
> cat /etc/os-release

> [!question] Q108: Write a script to calculate the factorial of a given number.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> factorial=1
> for (( i=1; i<=$1; i++ ))
> do
> factorial=$((factorial * i))
> done
> echo "Factorial of $1 is $factorial"
> 
> ​
> ​
> ```

> [!question] Q115: How do you view only the last 10 lines of multiple log files?
> 
> 
> 
> tail -n 10 /var/log/*.log

> [!question] Q118: How do you check the kernel boot parameters?​ ​

​
> 
> 
> 
> ```bash
> cat /proc/cmdline
> ```

> [!question] Q125: How do you display the currently logged-in users?
> 
> 
> 
> who

> [!question] Q133: Write a script to check if a website is reachable.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> WEBSITE=$1
> if curl -Is $WEBSITE | grep "200 OK"; then
> echo "$WEBSITE is reachable."
> else
> echo "$WEBSITE is not reachable."
> fi
> ```

> [!question] Q143: How do you verify kernel parameters in Linux?
> 
> 
> 
> 
> 
> ```bash
> sysctl -a
> ```

> [!question] Q153: How do you list all active and inactive services?
> 
> 
> 
> ```bash
> systemctl list-units --type=service
> ```
> 
> 

> [!question] Q157: Write a script to count the number of users currently logged in.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> echo "Number of logged-in users: $(who | wc -l)"
> ```

> [!question] Q165: How do you monitor log files in real-time for multiple files?
> 
> 
> 
> multitail /var/log/file1 /var/log/file2

> [!question] Q168: How do you list loaded kernel modules with descriptions?
> 
> 
> 
> lsmod | column -t

> [!question] Q176: How do you schedule a one-time job using at?
> 
> 
> 
> echo "shutdown -h now" | at 23:00

> [!question] Q180: How do you view the system logs of a specific service?
> 
> 
> 
> journalctl -u <service_name>

> [!question] Q181: How do you check the uptime of a system?
> 
> 
> 
> Uptime​
> 

> [!question] Q183: Write a script to monitor a directory and log changes.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> inotifywait -m /path/to/directory -e create -e delete -e
> modify |
> while read path action file; do
> echo "[$(date)] $file was $action in $path" >>
> /var/log/dir_changes.log
> done
> ```

> [!question] Q184: Write a script to send an email alert if a service is down.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> SERVICE=nginx
> if ! systemctl is-active --quiet $SERVICE; then
> echo "$SERVICE is down on $(hostname)" | mail -s
> "Service Alert" admin@example.com
> fi
> ```

> [!question] Q192: How do you analyze logs for the most common HTTP errors?
> 
> 
> 
> cat /var/log/httpd/access.log | awk '{print $9}' | sort |
> uniq -c | sort -nr

> [!question] Q217: How do you view active IRQs in Linux?​ ​
​

​
> 
> 
> 
> ```bash
> cat /proc/interrupts
> ```

> [!question] Q225: How do you display system architecture?
> 
> 
> 
> uname -m

> [!question] Q226: How do you display the last reboot time of the system?
> 
> 
> 
> who -b

> [!question] Q238: How do you monitor user activity on a Linux system?
> 
> Use the w command:​
> 
> w
> ​ It shows logged-in users and their activity.

> [!question] Q243: How do you list all open files by a specific process?
> 
> 
> 
> ```bash
> lsof -p <PID>
> ```

> [!question] Q249: How do you list all currently loaded kernel modules with their sizes?
> 
> 
> 
> 
> 
> 
> 
> 
> lsmod

---

## Networking & Firewall Troubleshooting

> [!question] Q4: How do you create a tarball of /var/log and compress it with gzip?
> 
> 
> 
> ```bash
> tar -czvf logs.tar.gz /var/log
> ```
> ​ -c: Creates a tarball.
> ​ -z: Compresses using gzip.
> ​ -v: Verbose output.
> ​ -f logs.tar.gz: Specifies the tarball file name.​

> [!question] Q5: How do you troubleshoot a network issue where a server is unreachable? ●​
> 
> Check network connectivity:​
> 
> ```bash
> ping <server_ip>​
> ```
> Verify DNS resolution:​
> 
> ```bash
> nslookup <server_name>​
> ```
> Check routes:​
> 
> ```bash
> ip route​
> ```
> 
> 
> 
> Verify firewall settings:​
> 
> ```bash
> sudo iptables -L​
> ```
> Test specific port availability:​
> 
> nc -zv <server_ip> <port>

> [!question] Q6: How do you permanently assign an IP address in Linux? ●​
> 
> Edit the network configuration file:
> For RHEL/CentOS:​
> 
> ```bash
> vi /etc/sysconfig/network-scripts/ifcfg-eth0​
> ```
> Add or update:​
> 
> ```bash
> IPADDR=192.168.1.100
> ```
> NETMASK=255.255.255.0
> GATEWAY=192.168.1.1​
> Restart the network service:​
> 
> ```bash
> sudo systemctl restart network
> ```
> 

> [!question] Q7: How do you identify a process consuming high CPU?
> 
> ​ Sort by CPU usage by pressing Shift + P.​
> 
> 
> 
> 
> Alternatively, use:​
> 
> ```bash
> ps -eo pid,ppid,cmd,%mem,%cpu --sort=-%cpu | head
> ```

> [!question] Q9: How do you kill a process by its name?
> 
> 
> 
> ```bash
> pkill <process_name>​
> ```
> To verify:​
> 
> ```bash
> pgrep <process_name>
> ```

> [!question] Q11: How do you set up a basic firewall rule to allow SSH traffic?
> 
> 
> 
> ```bash
> sudo ufw allow ssh​
> ```
> 
> 
> 
> 
> Check the status:​
> 
> ```bash
> sudo ufw status
> ```

> [!question] Q12: How do you check for unauthorized access attempts on your server?
> 
> 
> 
> ```bash
> sudo cat /var/log/auth.log | grep "Failed password"
> ```

> [!question] Q36: What is the role of the init system in Linux? ●​
> 
> ​ The init system is the first process started by the kernel after booting.
> ​ It initializes the system by starting necessary services and managing
> runlevels (or targets in systemd).

> [!question] Q37: How do you check the open ports on a Linux server?
> 
> 
> ```bash
> sudo netstat -tuln​
> ```
> Or using ss:​
> 
> ss -tuln

> [!question] Q38: How do you add a persistent static route in Linux? ●​
> 
> ​ Edit the network configuration file:
> RHEL/CentOS:​
> ```bash
> vi /etc/sysconfig/network-scripts/route-eth0
> ```
> Add:​
> 192.168.2.0/24 via 192.168.1.1 dev eth0
> Restart the network service:​
> ```bash
> sudo systemctl restart network
> ```

> [!question] Q43: How do you find out which process is using the most memory?
> 
> 
> ```bash
> ps aux --sort=-%mem | head
> ```

> [!question] Q44: How do you monitor live network traffic on an interface?
> 
> 
> 
> 
> 
> 
> 
> 
> ```bash
> sudo tcpdump -i eth0
> ```

> [!question] Q56: How do you test if a specific port on a remote server is open?
> 
> 
> nc -zv <server_ip> <port>
> ​ -z: Scans without sending data.
> ​ -v: Enables verbose output.

> [!question] Q57: How do you flush the DNS cache in Linux? ●​
> 
> For systemd-resolved:​
> ```bash
> sudo systemd-resolve --flush-caches​
> ```
> Verify:​
> ```bash
> sudo systemd-resolve --statistics
> ```

> [!question] Q61: How do you identify zombie processes?
> 
> 
> ```bash
> ps aux | grep 'Z'
> ```
> ​ A zombie process will have a status of Z.

> [!question] Q70: How do you compress log files older than 30 days?
> 
> 
> ```bash
> find /var/log -type f -mtime +30 -exec gzip {} \;
> ```

> [!question] Q76: How do you configure a static IP address on a Linux server? ●​
> 
> ​ For RHEL/CentOS:
> Edit the network configuration file:​
> ```bash
> sudo vi /etc/sysconfig/network-scripts/ifcfg-eth0​
> ```
> Add or update:​
> makefile​
> 
> BOOTPROTO=static
> ```bash
> IPADDR=192.168.1.100
> ```
> NETMASK=255.255.255.0
> GATEWAY=192.168.1.1
> DNS1=8.8.8.8​
> Restart the network:​
> 
> ```bash
> sudo systemctl restart network
> ```

> [!question] Q77: How do you check the default gateway on a Linux system?
> 
> 
> 
> 
> 
> 
> 
> 
> ```bash
> ip route | grep default
> ```

> [!question] Q78: How do you find the parent process of a given process?
> 
> 
> ```bash
> ps -o ppid= -p <PID>
> ```

> [!question] Q80: How do you generate a CPU usage report over time?
> 
> 
> ```bash
> sar -u 1 10
> ```
> ​ -u: CPU usage.
> ​ 1 10: Sample every 1 second for 10 intervals.

> [!question] Q87: How do you configure a Linux firewall to allow only HTTP and SSH traffic?
> 
> 
> ```bash
> sudo ufw allow ssh
> sudo ufw allow http
> sudo ufw enable
> ```

> [!question] Q101: How do you test network connectivity using ping and set a timeout?
> 
> 
> 
> ```bash
> ping -c 4 -W 2 <host>
> ```
> ​ -c 4: Sends 4 packets.
> ​ -W 2: Sets a timeout of 2 seconds.

> [!question] Q102: How do you check active network connections on a system?​ ​
​

​
> 
> 
> 
> ```bash
> netstat -an​
> ```
> Or:​
> 
> ss -tunap

> [!question] Q103: How do you schedule a process to run at a specific time using at? ●​
> 
> Install at if not already available:​
> 
> ```bash
> sudo apt install at​
> ```
> Use the at command:​
> 
> echo "service apache2 restart" | at 02:00

> [!question] Q112: How do you set up a firewall rule to block all incoming traffic except SSH?
> 
> 
> 
> ```bash
> sudo ufw default deny incoming
> sudo ufw allow ssh
> sudo ufw enable
> ```

> [!question] Q113: How do you compress and back up a MySQL database?
> 
> 
> 
> 
> 
> 
> ```bash
> mysqldump -u root -p database_name | gzip >
> ```
> database_backup.sql.gz

> [!question] Q126: How do you set an environment variable permanently for a user? ●​
> 
> Add the variable to the user’s .rc file:​
> 
> echo "export VAR_NAME=value" >> ~/.rc​
> Reload the shell:​
> 
> source ~/.rc

> [!question] Q127: How do you troubleshoot if a specific port is not accessible on a server? ●​
> 
> Check if the service is running:​
> 
> ```bash
> sudo systemctl status <service_name>​
> ```
> Verify if the port is open:​
> 
> ```bash
> sudo netstat -tuln | grep <port>​
> ```
> Check firewall rules:​
> 
> ```bash
> sudo ufw status
> ```
> Test connectivity using telnet or nc:​
> 
> telnet <server_ip> <port>
> 1.​ Inspect logs for errors in /var/log.

> [!question] Q128: How do you configure DNS resolution in Linux? ●​
> 
> Edit the /etc/resolv.conf file:​
> 
> nameserver 8.8.8.8
> nameserver 8.8.4.4​
> Save and test using:​
> 
> 
> 
> 
> 
> 
> ```bash
> nslookup google.com
> ```

> [!question] Q132: How do you generate a CPU usage report for the past hour?
> 
> 
> 
> ```bash
> sar -u -s HH:MM -e HH:MM
> ```
> ​ Replace HH:MM with the time range.

> [!question] Q151: How do you find the IP address of your Linux machine?
> 
> 
> 
> ip addr show​
> Or for a specific interface:​
> 
> ip addr show eth0

> [!question] Q152: How do you capture network packets on a specific interface?
> 
> 
> 
> ```bash
> sudo tcpdump -i eth0
> ```

> [!question] Q162: How do you check for open ports on your system?
> 
> 
> 
> ```bash
> sudo netstat -tuln​
> ```
> Or:​
> 
> ```bash
> sudo ss -tuln
> ```

> [!question] Q175: How do you set a default editor for the terminal?
> 
> 
> 
> 
> 
> 
> 
> 
> 
> export EDITOR=vim​
> To make it persistent:​
> 
> echo "export EDITOR=vim" >> ~/.rc
> source ~/.rc

> [!question] Q177: How do you add a static route in Linux? ●​
> 
> Add a temporary route:​
> 
> ```bash
> sudo ip route add 192.168.2.0/24 via 192.168.1.1 dev eth0
> ```
> 1.​ Add a persistent route:
> For RHEL/CentOS, edit /etc/sysconfig/network-scripts/route-eth0 and
> add:​
> 
> 192.168.2.0/24 via 192.168.1.1

> [!question] Q178: How do you troubleshoot high network latency? ●​
> 
> Check connectivity with ping:​
> 
> 
> 
> 
> 
> 
> ```bash
> ping <destination>
> ```
> Trace the network path with traceroute:​
> 
> traceroute <destination>​
> Inspect network traffic:​
> 
> ```bash
> sudo tcpdump -i eth0​
> ```
> Monitor interface statistics:​
> 
> ifconfig eth0

> [!question] Q179: How do you set CPU affinity for a process?
> 
> 
> 
> taskset -c 0,1 <PID>
> ​ This assigns the process to CPUs 0 and 1.

> [!question] Q188: How do you block an IP address using iptables?
> 
> 
> 
> ```bash
> sudo iptables -A INPUT -s <IP_ADDRESS> -j DROP
> ```

> [!question] Q202: How do you troubleshoot DNS resolution issues? ●​
> 
> 1.​ Check /etc/resolv.conf for DNS server entries.
> Test resolution:​
> 
> ```bash
> nslookup google.com
> ```
> 
> 
> 
> 
> Use dig for detailed DNS queries:​
> 
> dig google.com

> [!question] Q203: How do you debug a hung process in Linux? ●​
> 
> Check the state of the process:​
> 
> ```bash
> ps -o stat= -p <PID>​
> ```
> Use strace to trace system calls:​
> 
> strace -p <PID>

> [!question] Q227: How do you configure a VLAN in Linux?
> 
> 
> 
> ```bash
> sudo ip link add link eth0 name eth0.100 type vlan id 100
> sudo ip addr add 192.168.1.2/24 dev eth0.100
> sudo ip link set dev eth0.100 up
> ```

> [!question] Q228: How do you test the MTU size of a network?
> 
> 
> 
> 
> 
> ```bash
> ping -M do -s 1472 <destination>
> ```

> [!question] Q229: Write a script to monitor a process and restart it if it stops.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> PROCESS="nginx"
> if ! pgrep $PROCESS > /dev/null; then
> echo "$PROCESS is not running. Restarting..."
> sudo systemctl restart $PROCESS
> fi
> ```

> [!question] Q231: How do you prioritize a process using nice?
> 
> 
> 
> nice -n 10 <command>

> [!question] Q233: How do you configure a Linux server as a router? ●​
> 
> 
> 
> 
> 
> 
> 
> Enable IP forwarding:​
> 
> ```bash
> sudo sysctl -w net.ipv4.ip_forward=1​
> ```
> Make it persistent:​
> 
> echo "net.ipv4.ip_forward=1" | sudo tee -a /etc/sysctl.conf​
> Add routing rules using iptables:​
> 
> ```bash
> sudo iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
> ```

> [!question] Q234: How do you capture only HTTP traffic using tcpdump?
> 
> 
> 
> ```bash
> sudo tcpdump -i eth0 port 80
> ```

> [!question] Q235: How do you set a process to run at a specific nice level permanently? ●​
> 
> Use nice while starting the process:​
> 
> nice -n 10 <command>​
> Use renice for running processes:​
> 
> renice 10 -p <PID>

> [!question] Q244: How do you block specific IP ranges using iptables?
> 
> 
> ```bash
> sudo iptables -A INPUT -m iprange --src-range
> ```
> 192.168.1.0-192.168.1.255 -j DROP​
> 

---

## Package Management

> [!question] Q29: How do you check the installed Linux distribution?
> 
> 
> lsb_release -a​
> Or:​
> 
> cat /etc/os-release

> [!question] Q30: How do you list installed packages in RHEL/CentOS?​ ​
​

​
> 
> 
> yum list installed

> [!question] Q39: How do you list all installed packages on an Ubuntu system?
> 
> 
> ```bash
> dpkg --get-selections
> ```

> [!question] Q72: How do you list all available kernel versions?
> 
> 
> 
> ```bash
> dpkg --list | grep linux-image
> ```

> [!question] Q75: How do you check dependencies for a package in Ubuntu?
> 
> 
> ```bash
> apt-cache depends <package_name>
> ```

> [!question] Q94: How do you check which package owns a specific file? ●​
> 
> For Debian/Ubuntu:​
> 
> ```bash
> dpkg -S /path/to/file​
> ```
> For RHEL/CentOS:​
> 
> rpm -qf /path/to/file

> [!question] Q195: How do you verify the integrity of a package in CentOS?
> 
> 
> 
> rpm -V <package_name>

> [!question] Q196: How do you list dependencies for a package in Ubuntu?
> 
> 
> 
> ```bash
> apt-cache depends <package_name>
> ```

> [!question] Q208: Write a script to list all installed packages and save them to a file.
> 
> ```bash
> #!/bin/bash
> ​
> ​
> 
> dpkg --get-selections > installed_packages.txt
> ```

> [!question] Q220: How do you check the changelog of an installed package?
> 
> 
> 
> apt changelog <package_name>

---

## Process Management & System Performance

> [!question] Q8: How do you monitor disk I/O in real-time?
> 
> 
> ```bash
> iostat -x 2
> ```
> ​ -x: Shows extended statistics.
> ​ 2: Refreshes every 2 seconds.

> [!question] Q28: How do you check the groups a user belongs to?
> 
> 
> groups username

> [!question] Q60: How do you check memory usage in Linux?
> 
> 
> ```bash
> free -m
> ```
> ​ Or using top or htop for a real-time view.

> [!question] Q81: How do you monitor real-time I/O usage per process?
> 
> 
> ```bash
> iotop
> ```

> [!question] Q104: How do you view the priority of a running process?
> 
> 
> 
> ```bash
> ps -eo pid,ni,comm | grep <process_name>
> ```
> ​ ni: Displays the process's nice value.

> [!question] Q105: How do you monitor memory usage for a specific process?
> 
> 
> 
> pmap <PID> | grep total​
> 
> ​ pmap: Displays memory map of a process.

> [!question] Q130: How do you check all processes owned by a specific user?
> 
> 
> 
> ```bash
> ps -u <username>
> ```

> [!question] Q131: How do you monitor network bandwidth usage in real-time?
> 
> 
> 
> iftop -i <interface>
> 
> 
> 
> 
> Or:​
> 
> nload <interface>

> [!question] Q155: How do you analyze disk I/O performance?
> 
> 
> 
> ```bash
> iostat -d -x 2
> ```
> ​ -d: Displays device utilization.
> ​ -x: Displays extended statistics.

> [!question] Q182: How do you monitor disk throughput in real-time?
> 
> 
> 
> ```bash
> iotop
> ```

> [!question] Q194: How do you display CPU information?​ ​

​
> 
> 
> ```bash
> cat /proc/cpuinfo
> ```

> [!question] Q205: How do you analyze system load averages?
> 
> Use the uptime or top command:​
> 
> uptime
> ​ Load averages represent the number of processes waiting for CPU over 1,
> 5, and 15 minutes.

> [!question] Q237: How do you monitor real-time system statistics?
> 
> Use the dstat command:​
> 
> dstat
> ​ It provides real-time statistics for CPU, memory, disk I/O, and more.

---

## User Management, Permissions & Security

> [!question] Q2: What does the command chmod 755 file do? ●​
> 
> ​ Changes the file's permissions to 755.
> ​ 7: Full permission for the owner (read, write, execute).
> ​ 5: Read and execute for group and others.
> Syntax breakdown:​
> 
> r = 4, w = 2, x = 1 → rwx (7), r-x (5)

> [!question] Q15: How do you add a new user with a specific home directory?
> 
> 
> ```bash
> sudo useradd -m -d /custom/home/username username
> ```
> ​ -m: Creates the home directory.
> ​ -d: Specifies the custom directory.

> [!question] Q16: How do you change the default shell for a user?
> 
> 
> 
> ```bash
> sudo usermod -s /bin/ username​
> ```
> Verify with:​
> 
> cat /etc/passwd | grep username

> [!question] Q18: How do you resolve a "permission denied" error for a script? ●​
> 
> Check file permissions:​
> 
> ls -l script.sh​
> Add execute permission:​
> 
> ```bash
> chmod +x script.sh
> ```

> [!question] Q23: How do you rotate logs manually? ●​
> 
> Use logrotate:​
> 
> ```bash
> sudo logrotate /etc/logrotate.conf --force
> ```

> [!question] Q26: How do you load a kernel module manually?
> 
> 
> ```bash
> sudo modprobe <module_name>
> ```

> [!question] Q27: How do you lock a user account?
> 
> 
> ```bash
> sudo passwd -l username
> ```

> [!question] Q40: How do you remove a package along with its configuration files in Debian/Ubuntu?
> 
> 
> ```bash
> sudo apt-get purge <package_name>
> ```

> [!question] Q45: How do you change the priority of a running process? ●​
> 
> Use the renice command:​
> ```bash
> sudo renice -n 10 -p <PID>
> ```
> ​ 10: New priority value.

> [!question] Q46: How do you restart a failed systemd service?
> 
> 
> ```bash
> sudo systemctl restart <service_name>
> ```

> [!question] Q47: How do you generate an SSH key pair?
> 
> 
> ssh-keygen -t rsa -b 4096 -C "your_email@example.com"
> ​ -t rsa: Specifies the key type.
> ​ -b 4096: Sets the key length.

> [!question] Q48: How do you prevent a user from logging in via SSH? ●​
> 
> Add the user to /etc/ssh/sshd_config:​
> DenyUsers username​
> Restart the SSH service:​
> ```bash
> sudo systemctl restart sshd
> ```

> [!question] Q52: How do you remove a kernel module?
> 
> 
> ```bash
> sudo rmmod <module_name>
> ```

> [!question] Q53: How do you create a group and add a user to it? ●​
> 
> Create the group:​
> ```bash
> sudo groupadd groupname​
> ```
> Add the user:​
> ```bash
> sudo usermod -aG groupname username
> ```

> [!question] Q54: How do you delete a user and their home directory?
> 
> 
> ```bash
> sudo userdel -r username
> ```

> [!question] Q59: How do you stop a service and ensure it doesn’t start at boot?
> 
> 
> ```bash
> sudo systemctl stop <service_name>
> sudo systemctl disable <service_name>
> ```

> [!question] Q64: How do you unmount a busy filesystem? ●​
> 
> Identify processes using the filesystem:​
> 
> ```bash
> lsof | grep /path/to/mount​
> ```
> Kill those processes:​
> 
> kill -9 <PID>​
> Unmount the filesystem:​
> 
> ```bash
> sudo umount /path/to/mount
> ```

> [!question] Q65: How do you create a swap file? ●​
> 
> Create the file:​
> ```bash
> sudo dd if=/dev/zero of=/swapfile bs=1G count=2​
> ```
> 
> Set permissions:​
> 
> ```bash
> sudo chmod 600 /swapfile​
> ```
> Set up the swap space:​
> 
> ```bash
> sudo mkswap /swapfile
> sudo swapon /swapfile​
> ```
> Make it persistent:​
> 
> echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab

> [!question] Q66: How do you check for failed login attempts?
> 
> 
> ```bash
> sudo grep "Failed password" /var/log/auth.log
> ```

> [!question] Q67: How do you restrict a user to their home directory using SSH? ●​
> 
> Edit /etc/ssh/sshd_config:​
> 
> Match User username
> ChrootDirectory /home/username
> AllowTCPForwarding no
> X11Forwarding no​
> Restart the SSH service:​
> ```bash
> sudo systemctl restart sshd
> ```
> 
> 

> [!question] Q71: How do you rotate logs for a custom application? ●​
> 
> 
> 
> 
> 
> 
> 
> Create a logrotate configuration file:​
> ```bash
> sudo vi /etc/logrotate.d/custom_app​
> ```
> Add the configuration:​
> /var/log/custom_app/*.log {
> daily
> rotate 7
> compress
> missingok
> notifempty
> }
> Test the configuration:​
> ```bash
> sudo logrotate -d /etc/logrotate.d/custom_app
> ```

> [!question] Q73: How do you update the Linux kernel? ●​
> 
> For Debian/Ubuntu:​
> 
> ```bash
> sudo apt-get update
> sudo apt-get upgrade linux-image-$(uname -r)
> ```

> [!question] Q74: How do you update all installed packages on a CentOS system?​ ​
​
​

​
> 
> 
> ```bash
> sudo yum update
> ```

> [!question] Q79: How do you kill all processes owned by a specific user?
> 
> 
> ```bash
> sudo pkill -u <username>
> ```

> [!question] Q83: Write a script to automate user creation and password assignment.​ ​
​

​
> 
> ```bash
> #!/bin/bash
> ​
> 
> USER=$1
> PASS=$2
> sudo useradd -m $USER
> echo "$USER:$PASS" | sudo chpasswd
> echo "User $USER created with the given password."
> ```

> [!question] Q84: How do you repair a corrupted filesystem? ●​
> 
> Unmount the filesystem:​
> ```bash
> sudo umount /dev/sdX​
> ```
> Run fsck:​
> 
> ```bash
> sudo fsck -y /dev/sdX
> ```

> [!question] Q86: How do you disable root login over SSH? ●​
> 
> Edit the SSH configuration file:​
> ```bash
> sudo vi /etc/ssh/sshd_config​
> ```
> Update or add:​
> 
> 
> 
> 
> 
> perl​
> 
> PermitRootLogin no​
> Restart the SSH service:​
> 
> ```bash
> sudo systemctl restart sshd
> ```

> [!question] Q88: How do you schedule a weekly backup of the /home directory? ●​
> 
> ```bash
> #!/bin/bash
> Create a backup script:​
> ​
> vi /usr/local/bin/backup.sh
> Add:​
> ​
> 
> tar -czf /backup/home_$(date +%F).tar.gz /home​
> Make the script executable:​
> ​
> chmod +x /usr/local/bin/backup.sh​
> Add to cron:​
> ​
> 
> ​
> crontab -e
> Add:​
> ​
> 0 3 * * 0 /usr/local/bin/backup.sh
> ```

> [!question] Q90: How do you clear logs without deleting the file?
> 
> 
> 
> ```bash
> sudo truncate -s 0 /var/log/syslog
> ```

> [!question] Q92: How do you rebuild the initramfs image?
> 
> 
> 
> ```bash
> sudo dracut -f
> ```

> [!question] Q93: How do you blacklist a kernel module? ●​
> 
> Add the module name to /etc/modprobe.d/blacklist.conf:​
> 
> 
> 
> 
> 
> echo "blacklist <module_name>" | sudo tee -a
> /etc/modprobe.d/blacklist.conf​
> Regenerate the initramfs:​
> 
> ```bash
> sudo dracut -f
> ```

> [!question] Q95: How do you clean up cached package files in CentOS?
> 
> 
> 
> ```bash
> sudo yum clean all
> ```

> [!question] Q110: How do you check for filesystem errors on a specific partition?
> 
> 
> 
> ```bash
> sudo fsck /dev/sdX
> ```

> [!question] Q111: How do you enforce password expiration for a user?
> 
> 
> 
> ```bash
> sudo chage -M 30 username
> ```
> ​ -M 30: Sets the maximum number of days before password expiration.

> [!question] Q114: How do you restore a database from a compressed backup?
> 
> 
> 
> gunzip < database_backup.sql.gz | mysql -u root -p
> database_name

> [!question] Q117: How do you enable or disable a kernel module at runtime? ●​
> 
> Enable:​
> 
> ```bash
> sudo modprobe <module_name>​
> ```
> Disable:​
> 
> ```bash
> sudo rmmod <module_name>
> ```

> [!question] Q119: How do you list all available updates for an Ubuntu system?
> 
> 
> 
> ```bash
> sudo apt list --upgradable
> ```

> [!question] Q120: How do you install a package from a .rpm file in CentOS?
> 
> 
> 
> ```bash
> sudo rpm -ivh package.rpm
> ```

> [!question] Q129: How do you restart a service automatically if it crashes? ●​
> 
> Create a systemd service file or edit an existing one:​
> 
> ```bash
> sudo vi /etc/systemd/system/<service_name>.service​
> ```
> Add the following lines under [Service]:​
> makefile​
> 
> Restart=always
> RestartSec=5​
> Reload systemd and enable the service:​
> 
> ```bash
> sudo systemctl daemon-reload
> sudo systemctl enable <service_name>
> ```

> [!question] Q135: How do you add a new disk to an existing Linux system without rebooting? ●​
> 
> Scan for new disks:​
> 
> ```bash
> sudo partprobe​
> ```
> Create a partition:​
> 
> ```bash
> sudo fdisk /dev/sdX​
> ```
> Create a filesystem:​
> 
> ```bash
> sudo mkfs.ext4 /dev/sdX1​
> ```
> Mount the partition:​
> 
> ```bash
> sudo mount /dev/sdX1 /mnt
> ```

> [!question] Q136: How do you increase the size of an existing filesystem? ●​
> 
> Extend the logical volume:​
> ```bash
> sudo lvextend -L +10G /dev/vol_group/lv_name​
> ```
> 
> 
> 
> Resize the filesystem:​
> 
> ```bash
> sudo resize2fs /dev/vol_group/lv_name
> ```

> [!question] Q137: How do you enable auditing on a file? ●​
> 
> Install auditd if not already available:​
> 
> ```bash
> sudo apt install auditd​
> ```
> Add a rule:​
> 
> ```bash
> sudo auditctl -w /path/to/file -p rwxa -k file_audit​
> ```
> Check logs:​
> 
> ```bash
> sudo ausearch -k file_audit
> ```

> [!question] Q138: How do you disable password-based SSH authentication? ●​
> 
> Edit /etc/ssh/sshd_config:​
> 
> PasswordAuthentication no​
> Restart the SSH service:​
> 
> ```bash
> sudo systemctl restart sshd
> ```
> 
> 

> [!question] Q142: How do you configure centralized log management using rsyslog? ●​
> 
> On the client, edit /etc/rsyslog.conf:​
> 
> ```bash
> *.* @logserver_ip:514​
> ```
> Restart the rsyslog service:​
> 
> ```bash
> sudo systemctl restart rsyslog
> ```

> [!question] Q144: How do you temporarily modify a kernel parameter?
> 
> 
> 
> ```bash
> sudo sysctl -w net.ipv4.ip_forward=1
> ```

> [!question] Q145: How do you search for a package using yum?
> 
> 
> 
> ```bash
> sudo yum search <package_name>
> ```

> [!question] Q146: How do you install a package from a .deb file?
> 
> 
> 
> ```bash
> sudo dpkg -i package.deb
> sudo apt-get install -f
> ```

> [!question] Q148: How do you check the virtualized environment of a Linux system?
> 
> 
> 
> ```bash
> sudo dmidecode -s system-product-name
> ```
> 
> 
> 
> 

> [!question] Q154: How do you view the startup services and their statuses?
> 
> 
> 
> ```bash
> sudo systemctl list-unit-files --type=service
> ```

> [!question] Q159: How do you remove a mount point that is in use? ●​
> 
> Identify processes using the mount point:​
> 
> ```bash
> lsof | grep /mount/point​
> ```
> Kill the processes:​
> 
> kill -9 <PID>​
> Unmount:​
> 
> ```bash
> sudo umount /mount/point
> ```

> [!question] Q161: How do you add a user to the sudo group?
> 
> 
> 
> 
> 
> 
> 
> ```bash
> sudo usermod -aG sudo username
> ```

> [!question] Q163: How do you set up an automatic daily backup using cron? ●​
> 
> ```bash
> #!/bin/bash
> Create a script:​
> ​
> vi /usr/local/bin/daily_backup.sh​
> Add:​
> ​
> 
> tar -czf /backup/$(date +%F).tar.gz /data​
> Make it executable:​
> ​
> chmod +x /usr/local/bin/daily_backup.sh​
> Add to cron:​
> ​
> crontab -e
> Add:​
> ​
> 
> ​
> 0 3 * * * /usr/local/bin/daily_backup.sh
> ```

> [!question] Q166: How do you rotate logs for a specific application? ●​
> 
> Create a logrotate config:​
> 
> ```bash
> sudo vi /etc/logrotate.d/app_name​
> ```
> Add:​
> 
> /var/log/app_name/*.log {
> daily
> rotate 5​
> 
> 
> 
> 
> compress
> missingok
> notifempty
> }​
> Test:​
> 
> ```bash
> sudo logrotate -d /etc/logrotate.d/app_name
> ```

> [!question] Q167: How do you enable IP forwarding temporarily?
> 
> 
> 
> ```bash
> sudo sysctl -w net.ipv4.ip_forward=1
> ```

> [!question] Q169: How do you remove a package and its dependencies in Ubuntu?
> 
> 
> 
> ```bash
> sudo apt-get autoremove --purge <package_name>
> ```

> [!question] Q170: How do you upgrade a specific package in CentOS?
> 
> 
> 
> ```bash
> sudo yum update <package_name>
> ```
> 
> 
> 

> [!question] Q185: How do you mount a filesystem at boot? ●​
> 
> 
> 
> 
> 
> 
> 
> Add an entry in /etc/fstab:​
> 
> /dev/sdX1 /mnt/data ext4
> 
> defaults
> 
> 0
> 
> 2​
> 
> Test the entry:​
> 
> ```bash
> sudo mount -a
> ```

> [!question] Q186: How do you increase the size of a swap file? ●​
> 
> Turn off the current swap file:​
> 
> ```bash
> sudo swapoff /swapfile​
> ```
> Resize the swap file:​
> 
> ```bash
> sudo dd if=/dev/zero of=/swapfile bs=1G count=4​
> ```
> Set it up again:​
> 
> ```bash
> sudo mkswap /swapfile
> sudo swapon /swapfile
> ```

> [!question] Q187: How do you configure SSH key-based authentication? ●​
> 
> Generate a key pair:​
> ssh-keygen -t rsa​
> 
> 
> 
> 
> Copy the public key to the remote server:​
> 
> ssh-copy-id user@remote_server​
> Verify login:​
> 
> ssh user@remote_server

> [!question] Q191: How do you configure remote logging using rsyslog? ●​
> 
> On the client machine, edit /etc/rsyslog.conf:​
> 
> ```bash
> *.* @<log_server_ip>:514​
> ```
> Restart the rsyslog service:​
> 
> ```bash
> sudo systemctl restart rsyslog
> ```

> [!question] Q193: How do you persist kernel parameter changes? ●​
> 
> Add the parameter to /etc/sysctl.conf:​
> 
> net.ipv4.ip_forward=1​
> Apply the changes:​
> ```bash
> sudo sysctl -p
> ```

> [!question] Q201: How do you configure a bonded network interface in Linux? ●​
> 
> Install the bonding module:​
> 
> ```bash
> sudo modprobe bonding
> ```
> 1.​ Configure the bond in /etc/network/interfaces (Debian/Ubuntu)
> or /etc/sysconfig/network-scripts/ifcfg-bond0
> (RHEL/CentOS).

> [!question] Q204: How do you enable a service to start on boot?
> 
> 
> 
> ```bash
> sudo systemctl enable <service_name>
> ```

> [!question] Q209: How do you check the health of a hard drive?
> 
> 
> 
> ```bash
> sudo smartctl -H /dev/sdX
> ```

> [!question] Q210: How do you enable quotas on a filesystem? ●​
> 
> Mount the filesystem with quota options:​
> 
> ```bash
> sudo mount -o remount,usrquota,grpquota /dev/sdX /mnt
> ```
> 
> 
> 
> 
> Create quota files:​
> 
> ```bash
> sudo touch /mnt/aquota.user /mnt/aquota.group
> sudo chmod 600 /mnt/aquota.*
> sudo quotacheck -cug /mnt​
> ```
> Enable quotas:​
> 
> ```bash
> sudo quotaon /mnt
> ```

> [!question] Q211: How do you monitor failed login attempts?
> 
> 
> 
> ```bash
> sudo grep "Failed password" /var/log/auth.log
> ```

> [!question] Q212: How do you lock a user account?
> 
> 
> 
> ```bash
> sudo passwd -l <username>
> ```

> [!question] Q214: How do you back up a MySQL database with compression?
> 
> 
> 
> ```bash
> mysqldump -u root -p database_name | gzip > backup.sql.gz
> ```

> [!question] Q215: How do you set up log rotation for custom application logs? ●​
> 
> Create a custom configuration file:​
> 
> ```bash
> sudo vi /etc/logrotate.d/custom_app​
> ```
> Add:​
> 
> /var/log/custom_app/*.log {
> daily
> rotate 7
> compress
> missingok
> notifempty
> }

> [!question] Q216: How do you clear logs securely?
> 
> 
> 
> ```bash
> sudo shred -u /var/log/<logfile>
> ```

> [!question] Q219: How do you downgrade a package in Ubuntu?
> 
> 
> 
> ```bash
> sudo apt-get install <package_name>=<version>
> ```

> [!question] Q236: How do you restart all failed services?​ ​
​

​
> 
> 
> 
> ```bash
> sudo systemctl list-units --failed | awk '{print $1}' |
> ```
> xargs sudo systemctl restart

> [!question] Q241: How do you move a partition to a new disk? ●​
> 
> Copy data using dd:​
> 
> ```bash
> sudo dd if=/dev/sdX1 of=/dev/sdY1 bs=64K conv=noerror,sync
> ```
> 1.​ Update /etc/fstab to reflect the new disk.

> [!question] Q242: How do you defragment a filesystem? ●​
> 
> For ext4 filesystems:​
> 
> ```bash
> sudo e4defrag /path/to/filesystem
> ```

> [!question] Q250: How do you remove a kernel module that’s in use? ●​
> 
> Identify dependent processes:​
> 
> lsmod | grep <module_name>​
> Stop dependent processes or unload dependencies first:​
> 
> ```bash
> sudo modprobe -r <module_name>
> ```
> 
> 

---

