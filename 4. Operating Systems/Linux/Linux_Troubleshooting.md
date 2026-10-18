# Linux Troubleshooting — Real-World Scenarios & Diagnostic Procedures

> **"When something breaks in Linux, the system itself gives you the tools to figure out why. You just need to know where to look."**

**New to troubleshooting?** Begin with the shared [Troubleshooting Foundations field guide](../../1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) for safe first checks, data-protection warnings, and an escalation checklist.

**Scenario convention:** Follow the [Troubleshooting Documentation Standard](../../Troubleshooting_Standards.md) for levels, safety labels, verification, and escalation evidence.

---

## Scenario 1: Kernel Panic — System Crash Analysis

### The Problem
The system freezes or reboots unexpectedly, displaying a "Kernel panic — not syncing" message on the console. The system may or may not reboot automatically depending on the `kernel.panic` sysctl setting.

### Understanding the Cause
A **kernel panic** is the Linux equivalent of a Windows BSOD. It occurs when the kernel detects a fatal error from which it cannot safely recover. The kernel halts to prevent data corruption.

Common causes:
- **Faulty kernel module or driver** (especially after kernel updates or new hardware)
- **Hardware failures** (defective RAM, failing disk, overheating)
- **Corrupted root filesystem** (cannot mount `/`)
- **Out-of-memory conditions** (when even the OOM killer cannot free enough memory)
- **Kernel bugs** (rare in stable releases but possible)

### Step-by-Step Diagnostic Procedure

#### Step 1: Capture the Panic Message
The panic message is the most critical clue. It typically contains:
- The panic reason (e.g., "VFS: Unable to mount root fs", "BUG: unable to handle page fault")
- A **call trace** (stack trace) showing which kernel functions were executing
- The faulting **module** (e.g., `[nvidia]`, `[ext4]`)

If the message scrolls by too fast:
```bash
# After reboot, check the previous boot's logs
journalctl -b -1                       # Logs from the previous boot
journalctl -b -1 -k                    # Only kernel messages from previous boot
journalctl -b -1 -p err                # Only errors from previous boot

# Check the kernel ring buffer (current boot)
dmesg | tail -100
dmesg | grep -i "panic\|oops\|bug\|error"
```

#### Step 2: Analyze kdump (if configured)
**kdump** captures a crash dump when a kernel panic occurs, allowing post-mortem analysis.

```bash
# Check if kdump is active
systemctl status kdump

# If kdump captured a dump, it's typically saved in /var/crash/
ls -la /var/crash/

# Analyze the crash dump with the crash utility
crash /usr/lib/debug/lib/modules/$(uname -r)/vmlinux /var/crash/<timestamp>/vmcore

# In the crash shell:
crash> bt                    # Backtrace (call stack at time of panic)
crash> log                   # Kernel log buffer
crash> mod                   # List loaded modules
crash> ps                    # Process list at time of crash
crash> files <PID>           # Open files of a specific process
```

#### Step 3: Boot into Previous Kernel
If the panic occurs after a kernel update:
```
1. Reboot the system
2. At the GRUB boot menu, select "Advanced options"
3. Choose a previous kernel version
4. If the system boots successfully, the new kernel is the problem
5. Rollback:
   # On RHEL/CentOS/Fedora:
   sudo dnf remove kernel-$(uname -r)
   
   # On Ubuntu/Debian:
   sudo apt remove linux-image-<version>
```

#### Step 4: Check Hardware
```bash
# Test memory for errors
sudo memtest86+     # Select from GRUB menu or boot from USB

# Check disk health
sudo smartctl -a /dev/sda
sudo smartctl -t short /dev/sda     # Run a short self-test

# Check temperature
sensors              # Requires lm-sensors package

# Check for MCE (Machine Check Exception) errors
mcelog --client       # Hardware-detected errors
```

#### Step 5: Apply the Fix

| Cause | Resolution |
|---|---|
| **Faulty kernel module** | Blacklist the module: `echo "blacklist module_name" >> /etc/modprobe.d/blacklist.conf` |
| **Kernel update issue** | Boot previous kernel; wait for a patch; report bug |
| **Corrupted filesystem** | Boot from live USB; run `fsck /dev/sdaX`; repair |
| **RAM failure** | Replace the defective memory module |
| **Root FS mount failure** | Check `/etc/fstab` for incorrect UUIDs/device names; fix from rescue mode |

---

## Scenario 2: CPU Exhaustion — System Load Average Skyrockets

### The Problem
The system becomes sluggish. The load average (visible in `top`, `uptime`, or `w`) is significantly higher than the number of CPU cores.

### Understanding Load Average
The **load average** represents the average number of processes in the **running** or **waiting** (runnable + uninterruptible) state over 1, 5, and 15 minutes.

- A load average of **1.0** on a **single-core** system means the CPU is fully utilized.
- A load average of **4.0** on a **4-core** system is fully utilized.
- A load average **higher than the number of cores** means processes are waiting for CPU time.

### Step-by-Step Diagnostic Procedure

#### Step 1: Assess the Situation
```bash
# Quick overview: uptime and load average
uptime
# Example: load average: 12.50, 8.30, 4.20
# (On a 4-core system, this is 3x over capacity)

# Count available CPU cores
nproc
# Or:
lscpu | grep "^CPU(s):"
```

#### Step 2: Identify CPU-Consuming Processes
```bash
# Interactive process monitor (sort by CPU)
top
# In top: press 'P' to sort by CPU, '1' to show per-core usage

# Better interactive monitor
htop

# One-shot view of top CPU consumers
ps aux --sort=-%cpu | head -20

# Check if the load is from CPU or I/O
vmstat 1 5
# Look at columns:
# - 'us' (user CPU) + 'sy' (system CPU) = CPU-bound load
# - 'wa' (I/O wait) = I/O-bound load (processes waiting for disk)
# - 'r' (run queue) = number of runnable processes
# - 'b' (blocked) = number of processes in uninterruptible sleep (D state)
```

#### Step 3: Handle I/O Wait (if `wa` is high)
```bash
# Identify which processes are waiting for I/O
iotop           # Real-time I/O usage by process (requires root)

# Identify which disks are saturated
iostat -xz 1    # Per-disk I/O statistics every second
# Look for:
# - %util close to 100% → disk is saturated
# - await (average wait time) > 10ms → I/O bottleneck
# - r/s + w/s (IOPS) → compare against disk's rated capability

# Check for processes in D (uninterruptible) state
ps aux | awk '$8 ~ /D/'
```

#### Step 4: Apply the Fix

| Cause | Resolution |
|---|---|
| **Runaway process** (infinite loop, fork bomb) | `kill -9 <PID>`; investigate the application |
| **Fork bomb** (e.g., `:(){ :\|:& };:`) | `kill -9 -1` (kill all user processes); set `ulimit -u` limits in `/etc/security/limits.conf` |
| **I/O-bound load** | Identify the I/O source; add SSDs; optimize queries; tune I/O scheduler |
| **Too many processes** | Scale horizontally (add servers); optimize application |
| **Cryptocurrency miner / malware** | Check for unknown processes; scan with `rkhunter`, `chkrootkit`, `clamav` |

---

## Scenario 3: Memory Exhaustion — OOM Killer Activated

### The Problem
Applications are being killed unexpectedly. The system log shows messages like:
```
Out of memory: Killed process 12345 (java) total-vm:4096000kB, anon-rss:3500000kB
```

### Step-by-Step Diagnostic Procedure

#### Step 1: Confirm OOM Events
```bash
# Search for OOM events in logs
dmesg | grep -i "oom\|out of memory\|killed process"
journalctl -k | grep -i "oom"

# Check current memory state
free -h
cat /proc/meminfo | head -20
```

#### Step 2: Identify Memory Consumers
```bash
# Sort processes by memory usage (RSS = Resident Set Size)
ps aux --sort=-%mem | head -20

# More accurate view (PSS = Proportional Set Size, accounts for shared memory)
smem -rs pss | tail -20

# Detailed memory map of a specific process
pmap -x <PID> | tail -5

# Watch memory usage over time
watch -n 2 'free -h'
```

#### Step 3: Check for Memory Leaks
```bash
# Track a process's memory growth over time
while true; do
    ps -o pid,rss,vsz,comm -p <PID>
    sleep 60
done >> /tmp/mem_tracking.log

# If RSS grows continuously without bound → memory leak

# For developer debugging:
valgrind --tool=memcheck --leak-check=full ./application
```

#### Step 4: Apply the Fix

| Solution | How |
|---|---|
| **Add more RAM** | Physical hardware upgrade; most effective long-term solution |
| **Add swap space** | Create a swap file (see Chapter 4 of Linux notes) |
| **Limit per-process memory** | Use cgroups: `echo 2G > /sys/fs/cgroup/memory/mygroup/memory.limit_in_bytes` |
| **Tune OOM score** | Protect critical processes: `echo -1000 > /proc/<PID>/oom_score_adj` |
| **Fix memory leaks** | Update the leaking application; report to vendor; restart as stopgap |
| **Drop caches** (temporary) | `echo 3 > /proc/sys/vm/drop_caches` (frees pagecache, dentries, inodes) |
| **Tune swappiness** | `sysctl vm.swappiness=10` (less aggressive swapping) |
| **Overcommit policy** | `sysctl vm.overcommit_memory=2` (strict accounting, prevents OOM) |

---

## Scenario 4: File System Corruption Recovery

### The Problem
- Error messages: "Structure needs cleaning", "Input/output error", "Read-only file system"
- The system boots into emergency mode
- Files or directories are inaccessible
- `dmesg` shows EXT4/XFS errors

### Step-by-Step Diagnostic Procedure

#### Step 1: Identify the Issue
```bash
# Check kernel messages for filesystem errors
dmesg | grep -i "ext4\|xfs\|error\|corrupt\|i/o error"

# Check if filesystem is mounted read-only (sign of detected corruption)
mount | grep "ro,"

# Check filesystem status
sudo tune2fs -l /dev/sda1 | grep "Filesystem state"
# "clean" = OK, "errors detected" = corruption
```

#### Step 2: Unmount and Run fsck
**⚠ CRITICAL: NEVER run fsck on a mounted filesystem. This can cause catastrophic data loss.**

```bash
# For non-root filesystems:
sudo umount /dev/sdb1
sudo fsck -y /dev/sdb1       # -y = auto-answer yes to all repairs

# For the root filesystem (cannot unmount while running):
# Method 1: Boot from a live USB/CD, then run fsck
# Method 2: Force fsck on next reboot:
sudo touch /forcefsck
sudo reboot

# For ext4 specifically:
sudo e2fsck -f -y /dev/sda1

# For XFS:
sudo xfs_repair /dev/sdb1
# If xfs_repair fails: sudo xfs_repair -L /dev/sdb1  (loses log, last resort)
```

#### Step 3: Check Disk Health
```bash
# S.M.A.R.T. disk health check
sudo smartctl -H /dev/sda        # Quick health status
sudo smartctl -a /dev/sda        # Full SMART data
sudo smartctl -t long /dev/sda   # Run extended self-test

# Check for bad blocks
sudo badblocks -sv /dev/sda1     # Read-only scan (safe)
# sudo badblocks -wsv /dev/sda1  # DESTRUCTIVE write test (wipes data!)
```

#### Step 4: Recover Data
```bash
# If the filesystem is severely corrupted, don't write to it!
# Clone the disk first:
sudo ddrescue /dev/sda /dev/sdb rescue.log

# Attempt file recovery:
sudo testdisk /dev/sda           # Interactive partition/file recovery
sudo photorec /dev/sda           # File carving (recovers by file type)

# For deleted files on ext4:
sudo extundelete --restore-all /dev/sda1
```

#### Step 5: Repair Boot Failures
```bash
# If /etc/fstab has wrong UUIDs (common after disk replacement):
# 1. Boot from live USB
# 2. Find correct UUIDs:
sudo blkid

# 3. Mount the root filesystem:
sudo mount /dev/sda2 /mnt

# 4. Edit fstab:
sudo nano /mnt/etc/fstab
# Update UUIDs to match blkid output

# Regenerate GRUB (if boot issues persist):
sudo mount --bind /dev /mnt/dev
sudo mount --bind /proc /mnt/proc
sudo mount --bind /sys /mnt/sys
sudo chroot /mnt
grub-install /dev/sda
update-grub
exit
sudo umount -R /mnt
sudo reboot
```

---

## Scenario 5: Device Driver Failures

### The Problem
- A hardware device is not detected or not functioning (no network, no display, no sound)
- `dmesg` shows driver errors, firmware loading failures, or timeout messages
- The device is not listed in `lspci` or `lsusb` output

### Step-by-Step Diagnostic Procedure

#### Step 1: Identify the Hardware
```bash
# List PCI devices (network cards, GPUs, storage controllers)
lspci -v
lspci -nn          # Show vendor/device IDs (useful for finding drivers)

# List USB devices
lsusb -v

# Check kernel messages for device detection
dmesg | grep -i "eth\|wlan\|nvidia\|error\|firmware"

# Check if the driver module is loaded
lsmod | grep <driver_name>
```

#### Step 2: Load or Reload the Driver
```bash
# Load a kernel module manually
sudo modprobe <module_name>        # e.g., sudo modprobe iwlwifi

# If loading fails, check for errors
sudo modprobe <module_name> 2>&1
dmesg | tail -20

# Remove and reload a driver
sudo modprobe -r <module_name>
sudo modprobe <module_name>
```

#### Step 3: Install Missing Firmware
Many hardware devices require proprietary firmware blobs:
```bash
# Check for firmware errors in dmesg
dmesg | grep -i "firmware"
# Example: "iwlwifi: failed to load firmware iwlwifi-cc-a0-77.ucode"

# Install firmware packages:
# Debian/Ubuntu:
sudo apt install linux-firmware firmware-misc-nonfree

# RHEL/Fedora:
sudo dnf install linux-firmware

# After installing firmware, reload the driver:
sudo modprobe -r iwlwifi && sudo modprobe iwlwifi
```

#### Step 4: GPU/Display Driver Issues
```bash
# For NVIDIA GPUs:
# Check current driver
nvidia-smi                    # If NVIDIA driver is installed
lspci -k | grep -A 3 VGA     # Show GPU and kernel driver in use

# If using nouveau (open-source) and need proprietary:
# Ubuntu:
sudo ubuntu-drivers autoinstall
# Or manually:
sudo apt install nvidia-driver-535

# If display doesn't start (black screen after driver change):
# Boot to recovery mode → root shell
# Purge NVIDIA drivers:
sudo apt purge nvidia*
sudo apt autoremove
sudo reboot       # Falls back to nouveau

# For AMD GPUs:
# The open-source amdgpu driver is usually sufficient
# Check: lsmod | grep amdgpu
```

#### Step 5: Blacklist Problematic Drivers
```bash
# If a driver causes issues, blacklist it:
echo "blacklist <module_name>" | sudo tee /etc/modprobe.d/blacklist-<module>.conf
sudo update-initramfs -u     # Debian/Ubuntu
sudo dracut -f               # RHEL/Fedora

# Example: Blacklist nouveau to use NVIDIA proprietary driver
echo "blacklist nouveau" | sudo tee /etc/modprobe.d/blacklist-nouveau.conf
echo "options nouveau modeset=0" | sudo tee -a /etc/modprobe.d/blacklist-nouveau.conf
sudo update-initramfs -u
sudo reboot
```

---

## Scenario 6: Permission and Security Issues

### The Problem
- "Permission denied" when running commands or accessing files
- A service cannot start due to SELinux denials
- SSH access is rejected despite correct credentials
- Scripts are not executable

### Step-by-Step Diagnostic Procedure

#### Step 1: Check File Permissions
```bash
# View permissions
ls -la /path/to/file

# Common issues:
# Script not executable:
chmod +x script.sh

# File owned by root, user can't write:
sudo chown vinay:vinay file.txt

# Check effective permissions
namei -l /path/to/file       # Shows permissions along the entire path
# (A "permission denied" might be on a PARENT directory, not the file itself!)
```

#### Step 2: Check SELinux Denials (RHEL/CentOS/Fedora)
```bash
# Check SELinux mode
getenforce

# View recent denials
sudo ausearch -m AVC -ts recent
sudo sealert -a /var/log/audit/audit.log    # Friendly explanation of denials

# Quick fix: set correct SELinux context
sudo restorecon -Rv /path/to/file_or_directory

# If a custom path needs a specific context:
sudo semanage fcontext -a -t httpd_sys_content_t '/web/content(/.*)?'
sudo restorecon -Rv /web/content

# Temporary: set SELinux to Permissive mode (logs but doesn't block)
sudo setenforce 0
# Test if the issue goes away — if yes, SELinux is the cause
# Then fix the policy and set back to:
sudo setenforce 1
```

#### Step 3: Check AppArmor (Ubuntu/SUSE)
```bash
# Check AppArmor status
sudo aa-status

# Check for denials in logs
sudo dmesg | grep "apparmor"
journalctl -k | grep "apparmor"

# Set a profile to complain mode (logs but doesn't block)
sudo aa-complain /etc/apparmor.d/usr.sbin.nginx

# After fixing, re-enable enforcement:
sudo aa-enforce /etc/apparmor.d/usr.sbin.nginx
```

#### Step 4: SSH Access Issues
```bash
# Check SSH server logs
sudo journalctl -u sshd -n 50
sudo tail -50 /var/log/auth.log          # Debian/Ubuntu
sudo tail -50 /var/log/secure            # RHEL/CentOS

# Common issues:
# 1. Wrong permissions on ~/.ssh files:
chmod 700 ~/.ssh
chmod 600 ~/.ssh/authorized_keys
chmod 600 ~/.ssh/id_rsa              # Private key
chmod 644 ~/.ssh/id_rsa.pub          # Public key

# 2. SELinux blocking SSH to non-standard home dir:
sudo restorecon -Rv /home/vinay/.ssh

# 3. SSH config disallowing root login:
grep "PermitRootLogin" /etc/ssh/sshd_config
# Set to: PermitRootLogin prohibit-password (allow key-based only)

# 4. Firewall blocking port 22:
sudo firewall-cmd --list-all          # RHEL
sudo ufw status                       # Ubuntu
```

#### Step 5: sudo Access Issues
```bash
# Check if user is in the correct group
groups vinay

# On Ubuntu: user must be in 'sudo' group
sudo usermod -aG sudo vinay

# On RHEL: user must be in 'wheel' group
sudo usermod -aG wheel vinay

# Check sudoers configuration
sudo visudo
# Ensure the line exists:
# %sudo ALL=(ALL:ALL) ALL        (Ubuntu)
# %wheel ALL=(ALL:ALL) ALL       (RHEL)
```

---

## Scenario 7: Service/Daemon Failures

### The Problem
A critical service (nginx, MySQL, sshd, etc.) fails to start or crashes repeatedly.

### Step-by-Step Diagnostic Procedure

```bash
# Step 1: Check service status
sudo systemctl status nginx
# Look at:
# - Active: failed (Result: exit-code/signal)
# - Recent log lines shown at the bottom

# Step 2: Read detailed logs
sudo journalctl -u nginx -n 100 --no-pager
sudo journalctl -u nginx --since "10 minutes ago"

# Step 3: Check configuration syntax
nginx -t                    # NGINX config test
apachectl configtest        # Apache config test
named-checkconf             # BIND DNS config test
mysqld --validate-config    # MySQL config validation

# Step 4: Check port conflicts
sudo ss -tulnp | grep :80
# If another process is using the port, the service can't bind to it

# Step 5: Check file permissions
ls -la /var/log/nginx/       # Can the service write logs?
ls -la /etc/nginx/           # Can the service read its config?
ls -la /var/run/             # Can the service create its PID file?

# Step 6: Check resource limits
sudo systemctl show nginx | grep Limit
# Compare with: ulimit -a (file descriptors, max processes, etc.)

# Step 7: Run in foreground for debugging
sudo nginx -g 'daemon off;'    # Run nginx in foreground to see errors directly
```

---

## Scenario 8: Network Connectivity Failures

### The Problem
- Cannot reach external hosts or services
- DNS resolution fails
- Network interface is down or has no IP address

### Step-by-Step Diagnostic Procedure

```bash
# Step 1: Check interface status
ip link show                     # Is the interface UP?
ip addr show                     # Does it have an IP address?

# Step 2: Layered diagnosis
# Layer 1 - Physical/Link:
ethtool eth0                     # Link speed, duplex, link detected?
ip link set eth0 up              # Bring interface up if down

# Layer 2 - IP:
ip addr show eth0                # Has an IP been assigned?
sudo dhclient eth0               # Request IP via DHCP (if missing)

# Layer 3 - Routing:
ip route show                    # Default gateway present?
ping -c 4 <gateway_ip>           # Can we reach the gateway?

# Layer 4 - External connectivity:
ping -c 4 8.8.8.8               # Can we reach the Internet?

# Layer 5 - DNS:
cat /etc/resolv.conf             # DNS server configured?
dig google.com                   # Does DNS resolution work?
ping -c 4 google.com             # Can we reach by hostname?

# Step 3: Check firewall
sudo iptables -L -n -v           # List iptables rules
sudo nft list ruleset            # List nftables rules
sudo ufw status                  # Ubuntu firewall
sudo firewall-cmd --list-all     # RHEL/CentOS firewall

# Step 4: Trace the path
traceroute 8.8.8.8               # Where does the path break?
mtr 8.8.8.8                      # Continuous traceroute with stats

# Step 5: Check for DNS issues
dig @8.8.8.8 google.com          # Test with Google's DNS directly
# If this works but normal resolution doesn't → local DNS misconfigured
sudo systemd-resolve --flush-caches   # Flush DNS cache (systemd)
```

---

## Scenario 9: Disk Space Full — "No space left on device"

### The Problem
Commands fail with `"No space left on device"`, applications crash, and services refuse to write log files. The system may become unresponsive or refuse SSH connections. This is one of the most common emergencies in Linux system administration.

### Understanding the Cause (Beginner-Friendly)
Linux has two independent resources that can run out:
1. **Disk space (blocks):** The physical storage capacity is full — no more bytes can be written.
2. **Inodes:** Even with free disk space, if all inodes (file metadata entries) are consumed by millions of tiny files, no new files can be created.

Common causes of sudden disk exhaustion:
- **Unrotated log files:** A service dumps gigabytes of logs into `/var/log/`.
- **Core dumps:** Crashing processes generate multi-gigabyte core files.
- **Deleted files still held open:** A large file was deleted but the process holding it open still occupies the space.
- **Docker/container images:** Unused images and containers accumulate in `/var/lib/docker`.

### Step-by-Step Diagnostic Procedure

#### Step 1: Check Disk Space and Inodes
```bash
# Check disk space usage per filesystem
df -hT
# Look for filesystems at 100% Use%

# Check inode usage (separate from disk space!)
df -i
# If IUse% is 100%, no new files can be created even with free space
```

#### Step 2: Find the Largest Files and Directories
```bash
# Find the top 10 largest directories under root
du -h --max-depth=1 / 2>/dev/null | sort -hr | head -10

# Find the 20 largest individual files on the system
find / -type f -size +100M -exec ls -lh {} \; 2>/dev/null | sort -k5 -hr | head -20

# Common culprits:
# /var/log/         — Log files (syslog, journal, application logs)
# /var/lib/docker/  — Docker images and containers
# /tmp/             — Temporary files
# /home/            — User data
# /var/crash/       — Crash dumps
```

#### Step 3: Check for Deleted Files Still Occupying Space
A file that was deleted with `rm` but is still held open by a running process continues to occupy disk space until the process releases it:
```bash
# Find deleted files still consuming space
sudo lsof +L1 | grep deleted
# Output example:
# mysqld  12345  mysql  4u  REG  252,1  18GB  0 /var/log/mysql/slow.log (deleted)

# The file is gone from the filesystem but still held open by PID 12345
# Fix: Restart the process to release the space
sudo systemctl restart mysqld
```

#### Step 4: Emergency Cleanup
```bash
# Clear systemd journal logs (keep only last 2 days)
sudo journalctl --vacuum-time=2d

# Clear old package manager cache
# Debian/Ubuntu:
sudo apt clean
# RHEL/Fedora:
sudo dnf clean all

# Remove old kernels (keep only the latest 2)
# Ubuntu:
sudo apt autoremove --purge

# Find and delete core dump files
sudo find / -name "core.*" -o -name "core" -type f 2>/dev/null | head -20

# Clear /tmp (safe — designed for temporary data)
sudo rm -rf /tmp/*
```

#### Step 5: Fix Inode Exhaustion
If inodes are full (100% IUse% in `df -i`), find directories with millions of tiny files:
```bash
# Count files per directory (top consumers)
find / -xdev -printf '%h\n' 2>/dev/null | sort | uniq -c | sort -rn | head -10
# A directory with millions of files (e.g., old session cache or mail queue) is the culprit
```

---

## Scenario 10: Slow Boot & systemd Analysis

### The Problem
A Linux server takes an unusually long time to boot. SSH becomes available minutes after power-on, and system services start late. Understanding *what* is slow during boot is key to fixing it.

### Step-by-Step Diagnostic Procedure

#### Step 1: Measure Total Boot Time
```bash
# Show total boot time breakdown
systemd-analyze
# Output:
# Startup finished in 2.200s (kernel) + 45.100s (userspace) = 47.300s
# If userspace time is high, services are the bottleneck

# Show timeline of the boot process
systemd-analyze plot > /tmp/boot-chart.svg
# Open the SVG in a browser for a visual timeline
```

#### Step 2: Identify the Slowest Services
```bash
# List services by startup time (slowest first)
systemd-analyze blame | head -20
# Output:
#   32.105s NetworkManager-wait-online.service
#    8.201s cloud-init.service
#    4.512s lvm2-monitor.service
#    3.100s systemd-fsck@dev-sda2.service

# Show the critical chain (which services blocked boot)
systemd-analyze critical-chain
```

#### Step 3: Fix Common Slow Boot Causes

| Slow Service | Root Cause | Fix |
|---|---|---|
| **`NetworkManager-wait-online`** | Waits for network; times out if no DHCP | Disable if not needed: `systemctl disable NetworkManager-wait-online` |
| **`systemd-fsck`** | Disk check running on every boot | Check if filesystem has errors; run `tune2fs -l /dev/sda2` to see last check date |
| **`cloud-init`** | Cloud initialization (unnecessary on bare metal) | Disable on non-cloud: `sudo touch /etc/cloud/cloud-init.disabled` |
| **`plymouth`** | Boot splash screen animation | Disable: `systemctl disable plymouth-quit-wait` |
| **`fstab` NFS/CIFS mounts** | Waiting for unreachable NFS server | Add `nofail,x-systemd.device-timeout=5s` options to `/etc/fstab` |

---

## Scenario 11: Cron Job Failures — Silent Task Failures

### The Problem
A scheduled cron job that was working yesterday has stopped producing output, sending emails, or writing to its log file. There is no error visible on the terminal because cron runs in the background. This is particularly dangerous for backup scripts, report generators, and cleanup tasks.

### Understanding the Cause (Beginner-Friendly)
**Cron** is a time-based scheduler that runs commands automatically at configured intervals. Cron jobs fail silently because they don't run in your terminal — they run in a separate, minimal environment. Common failure reasons:
- **Path issues:** Cron uses a very minimal `PATH` (usually just `/usr/bin:/bin`). Commands like `python3`, `aws`, or `kubectl` may not be found.
- **Environment variables missing:** Variables you set in `~/.bashrc` are not loaded by cron.
- **Permission denied:** The script or its output file is not writable by the cron user.
- **Cron service not running:** The crond daemon itself may be stopped.

### Step-by-Step Diagnostic Procedure

#### Step 1: Verify the Cron Daemon is Running
```bash
systemctl status cron        # Debian/Ubuntu
systemctl status crond       # RHEL/CentOS
```

#### Step 2: Check Cron Logs
```bash
# View cron execution logs
grep CRON /var/log/syslog          # Debian/Ubuntu
grep CRON /var/log/cron            # RHEL/CentOS
journalctl -u cron --since "1 hour ago"

# Look for entries like:
# CRON[12345]: (vinay) CMD (/home/vinay/backup.sh)
# If you see the CMD entry but no output, the job ran but likely failed internally
```

#### Step 3: Test the Cron Job Manually
```bash
# Simulate cron's minimal environment and run the script:
env -i HOME=$HOME SHELL=/bin/bash PATH=/usr/bin:/bin /home/vinay/backup.sh
# If this fails but running normally works, the script depends on environment variables
```

#### Step 4: Common Fixes

| Problem | Diagnostic Clue | Fix |
|---|---|---|
| **Command not found** | Works in terminal but not in cron | Use absolute paths: `/usr/bin/python3` instead of `python3` |
| **No output / no email** | Cron sends output to email by default (if mail is configured) | Redirect output in crontab: `*/5 * * * * /script.sh >> /var/log/myjob.log 2>&1` |
| **Permission denied** | Script missing execute bit | `chmod +x /home/vinay/backup.sh` |
| **Environment variables** | Script uses `$HOME` or custom vars | Set variables at the top of the crontab file: `PATH=/usr/local/bin:/usr/bin:/bin` |
| **Wrong user** | Job running as root instead of the app user (or vice versa) | Check which user's crontab: `crontab -l` vs. `sudo crontab -u appuser -l` |

---

## Scenario 12: Package Manager Broken Dependencies

### The Problem
Installing or updating software fails with error messages like:
- `"Unmet dependencies. Try 'apt --fix-broken install'"`
- `"Error: Package conflicts with ..."`
- `"dpkg was interrupted, you must manually run 'dpkg --configure -a'"`
- `"Problem: conflicting requests"` (DNF/YUM on RHEL/Fedora)

### Step-by-Step Diagnostic Procedure

#### Step 1: Identify the Error
```bash
# Debian/Ubuntu: Check for broken packages
sudo apt update
sudo apt check

# RHEL/Fedora: Check for conflicts
sudo dnf check
```

#### Step 2: Fix Common Issues

##### On Debian/Ubuntu (APT):
```bash
# Fix interrupted dpkg operations
sudo dpkg --configure -a

# Fix broken dependencies
sudo apt --fix-broken install

# If that doesn't work, force removal of the problematic package
sudo dpkg --remove --force-remove-reinstreq <package_name>
sudo apt update
sudo apt install -f

# Clear package cache and retry
sudo apt clean
sudo apt update
```

##### On RHEL/Fedora (DNF/YUM):
```bash
# Clean cache and rebuild
sudo dnf clean all
sudo dnf makecache

# Check for duplicate packages
sudo dnf repoquery --duplicates

# Fix broken transactions
sudo dnf history undo last

# Remove conflicting packages
sudo dnf remove <conflicting_package>
sudo dnf install <desired_package>
```

#### Step 3: Last Resort — Rebuild Package Database
```bash
# Debian: Rebuild dpkg database
sudo mv /var/lib/dpkg/available /var/lib/dpkg/available.bak
sudo touch /var/lib/dpkg/available
sudo apt update

# RHEL: Rebuild RPM database
sudo rpm --rebuilddb
```

---

## Scenario 13: Log Management — Disk Filled by Log Files

### The Problem
The `/var/log` partition (or root filesystem) fills up because a service is writing massive amounts of log data. Common culprits: Apache/Nginx access logs on high-traffic sites, failed authentication attempts filling `auth.log`, or a misbehaving application writing errors in a tight loop.

### Step-by-Step Diagnostic Procedure

#### Step 1: Find the Largest Log Files
```bash
# Find large log files
sudo find /var/log -type f -size +50M -exec ls -lh {} \; | sort -k5 -hr

# Check overall /var/log usage
sudo du -sh /var/log/*/ | sort -hr | head -10
```

#### Step 2: Check systemd Journal Size
```bash
# Check how much space the journal is using
journalctl --disk-usage
# Output: Archived and active journals take up 4.5G on disk.

# Reduce journal size immediately
sudo journalctl --vacuum-size=500M   # Keep only 500 MB
sudo journalctl --vacuum-time=7d     # Keep only last 7 days
```

#### Step 3: Configure Log Rotation
**Logrotate** automatically compresses, rotates, and deletes old log files. Verify it's configured:

```bash
# Check logrotate configuration
cat /etc/logrotate.conf
ls /etc/logrotate.d/

# Test logrotate configuration (dry run)
sudo logrotate -d /etc/logrotate.conf

# Force immediate rotation
sudo logrotate -f /etc/logrotate.conf
```

Example logrotate configuration for a custom application:
```bash
# Create: /etc/logrotate.d/myapp
/var/log/myapp/*.log {
    daily
    missingok
    rotate 7
    compress
    delaycompress
    notifempty
    create 0640 appuser appgroup
    postrotate
        systemctl reload myapp > /dev/null 2>&1 || true
    endscript
}
```

#### Step 4: Configure Persistent Journal Limits
Edit `/etc/systemd/journald.conf`:
```ini
[Journal]
SystemMaxUse=500M
SystemMaxFileSize=50M
MaxRetentionSec=7day
```
Then reload: `sudo systemctl restart systemd-journald`

---

## Scenario 14: NTP / Time Synchronization Issues

### The Problem
The system clock is wrong — it may be minutes, hours, or even days off. This causes:
- **Kerberos authentication failures** (Active Directory requires clocks within 5 minutes).
- **TLS certificate validation errors** (certificates appear expired or not-yet-valid).
- **Log timestamp confusion** (logs from multiple servers can't be correlated).
- **Database replication issues** (timestamp-based replication breaks).
- **Cron job timing problems** (jobs run at wrong times).

### Understanding the Cause (Beginner-Friendly)
Computers have a hardware clock (battery-backed RTC) that drifts over time — typically several seconds per day. **NTP (Network Time Protocol)** keeps the clock accurate by periodically synchronizing with highly precise time servers on the Internet. If NTP is misconfigured, blocked by a firewall, or the NTP service isn't running, the clock drifts.

### Step-by-Step Diagnostic Procedure

#### Step 1: Check Current Time and Synchronization Status
```bash
# Check current system time and NTP sync status
timedatectl
# Key output:
#   Local time: Sun 2026-10-18 17:54:57 IST
#   NTP service: active              <-- Should be "active"
#   System clock synchronized: yes    <-- Should be "yes"

# Check time offset from NTP server
chronyc tracking           # If using chrony (default on RHEL/Fedora)
ntpq -p                    # If using ntpd (older systems)
```

#### Step 2: Identify Why Synchronization Fails
```bash
# Check if the NTP service is running
systemctl status chronyd          # RHEL/Fedora
systemctl status systemd-timesyncd  # Ubuntu/Debian

# Check NTP server sources and their status
chronyc sources -v
# Look for:
# ^* = current sync source (good)
# ^? = unreachable source (problem!)

# Test if NTP port (UDP 123) is blocked
sudo ss -ulnp | grep 123

# Test NTP server reachability manually
chronyd -Q 'server pool.ntp.org iburst'
```

#### Step 3: Fix Time Synchronization
```bash
# Force immediate time sync
sudo chronyc makestep    # Chrony: step the clock immediately

# Or with timedatectl
sudo timedatectl set-ntp true

# If the clock is very far off (>1000 seconds), chrony may refuse to adjust
# Force a manual set first:
sudo timedatectl set-time "2026-10-18 17:55:00"
sudo systemctl restart chronyd
```

#### Step 4: Configure NTP Servers
Edit `/etc/chrony.conf` (or `/etc/systemd/timesyncd.conf`):
```bash
# Example /etc/chrony.conf
server 0.pool.ntp.org iburst
server 1.pool.ntp.org iburst
server time.google.com iburst
```
Restart: `sudo systemctl restart chronyd`

---

## Scenario 15: Linux Boots into Emergency Mode or Fails Before the Login Prompt

### The Problem
After an update, disk change, power interruption, or configuration edit, Linux stops at an **emergency mode** shell, displays **“Dependency failed for /…”**, reports a missing UUID, or never reaches the graphical/login screen.

### Understanding the Cause (Beginner-Friendly)
The boot process is a chain: firmware starts the bootloader, the bootloader starts the kernel, the kernel mounts the root filesystem, and `systemd` starts required mounts and services. A failure at one link can stop later links. A common beginner trap is treating every boot problem as a broken operating system; often one unavailable data disk or an incorrect line in `/etc/fstab` is the only issue.

> **Data-safety rule:** Do not run `fsck`, `xfs_repair`, `mkfs`, or a destructive disk command against a mounted filesystem. First identify the device and filesystem, back up important data if possible, and use the filesystem-specific recovery procedure.

### Step-by-Step Diagnostic Procedure

#### Step 1: Capture the First Meaningful Error

Photograph or record the first error, unit name, device UUID, and timestamp. Then read the current boot journal:

```bash
# Current boot, including detailed errors
journalctl -xb

# Only failed systemd units
systemctl --failed

# Previous boot, useful after a reboot loop
journalctl -b -1 -p warning..alert
```

Do not focus on every red line. Start with the first failed unit that blocks the target, often a `.mount`, `cryptsetup`, `network`, or application service.

#### Step 2: Check Mounts and `/etc/fstab`

An unavailable optional disk can block boot if its `/etc/fstab` entry is marked as required.

```bash
# View the configured persistent mounts
cat /etc/fstab

# View devices and their current UUIDs/filesystems
lsblk -f
blkid

# Validate fstab syntax and sources without editing it
findmnt --verify --verbose
```

| Finding | Meaning | Safe next action |
|---|---|---|
| UUID in `/etc/fstab` is absent from `lsblk -f` | Disk replaced, disconnected, or UUID changed | Restore the correct device/UUID; do not invent one |
| Non-essential data disk is unavailable | Boot waits for a disk that is not needed to start | After backup and change approval, use the correct `nofail`/automount policy |
| Root filesystem has errors or is read-only | Potential storage or filesystem problem | Use the file-system recovery scenario from rescue media |
| `findmnt --verify` reports syntax error | Configuration typo | Correct only the identified line, preserve a backup, and retest |

#### Step 3: Check Capacity and the Root Filesystem

```bash
df -hT
df -i
mount | grep ' on / '
dmesg -T | tail -n 80
```

A full root filesystem or no free inodes can prevent services, logs, and user sessions from starting. Kernel I/O errors, remounts as read-only, or SMART warnings are escalation signals; protect data before cleanup.

#### Step 4: Isolate the Failing Service

If the system reaches a console, check the named service rather than disabling broad groups of services:

```bash
systemctl status name-of-failed.service --no-pager
journalctl -u name-of-failed.service -b --no-pager
systemctl cat name-of-failed.service
```

Compare the service configuration with the last known-good version and check the log for a missing secret, certificate, port, permission, or dependency. Use the **Service/Daemon Failures** scenario for detailed service recovery.

#### Step 5: Use Rescue Media When the Root Filesystem Cannot Start

If the root filesystem cannot be mounted safely, boot compatible recovery media, identify the disks with `lsblk -f`, mount only what you need to copy important data, and follow the filesystem-specific repair instructions. Bootloader repair, encrypted-volume recovery, and RAID/LVM reconstruction are change-controlled tasks; capture disk identifiers and logs before proceeding.

#### Step 6: Verify a Complete Boot

After the approved fix, reboot once, then confirm:

```bash
systemctl is-system-running
systemctl --failed
findmnt --verify
```

The system should be `running` or a documented expected state, with no unexpected failed units. Confirm that required applications and mounted data are available before closing the incident.

---

## Quick Reference: Linux Diagnostic Command Cheat Sheet

| Area | Command | Purpose |
|---|---|---|
| **System Overview** | `uptime` | Load averages and uptime |
| **System Overview** | `uname -a` | Kernel version |
| **System Overview** | `hostnamectl` | OS and kernel info |
| **CPU** | `top` / `htop` | Real-time process monitor |
| **CPU** | `mpstat -P ALL 1` | Per-core CPU statistics |
| **Memory** | `free -h` | RAM and swap usage |
| **Memory** | `vmstat 1` | Virtual memory stats |
| **Disk** | `df -hT` | Filesystem usage |
| **Disk** | `df -i` | Inode usage |
| **Disk** | `iostat -xz 1` | Disk I/O statistics |
| **Disk** | `iotop` | Per-process I/O |
| **Disk** | `du -h --max-depth=1 /` | Directory size breakdown |
| **Disk** | `lsof +L1` | Deleted files still occupying space |
| **Network** | `ip addr` | IP addresses |
| **Network** | `ss -tulnp` | Listening ports |
| **Network** | `tcpdump -i eth0` | Packet capture |
| **Logs** | `journalctl -xe` | Recent systemd logs |
| **Logs** | `journalctl --disk-usage` | Journal storage consumption |
| **Logs** | `dmesg -T` | Kernel messages with timestamps |
| **Logs** | `tail -f /var/log/syslog` | Follow system log |
| **Hardware** | `lspci` / `lsusb` | PCI and USB devices |
| **Hardware** | `sensors` | Temperature monitoring |
| **Hardware** | `smartctl -a /dev/sda` | Disk health |
| **Security** | `last` / `lastb` | Login history / failed logins |
| **Security** | `who` / `w` | Currently logged-in users |
| **Files** | `lsof` | List open files |
| **Files** | `strace -p PID` | Trace system calls of process |
| **Boot** | `systemd-analyze blame` | Slowest boot services |
| **Boot** | `systemd-analyze critical-chain` | Boot dependency chain |
| **Cron** | `grep CRON /var/log/syslog` | Cron job execution log |
| **Packages** | `apt --fix-broken install` / `dnf check` | Fix broken dependencies |
| **Time** | `timedatectl` | NTP sync status and clock info |
| **Log Rotation** | `logrotate -d /etc/logrotate.conf` | Test log rotation config |
| **Emergency Boot** | `journalctl -xb`, `systemctl --failed`, `findmnt --verify` | Find the first failed unit or broken mount safely |

---

*End of Linux Troubleshooting Guide*
