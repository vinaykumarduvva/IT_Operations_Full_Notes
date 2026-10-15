# Linux Troubleshooting — Real-World Scenarios & Diagnostic Procedures

> **"When something breaks in Linux, the system itself gives you the tools to figure out why. You just need to know where to look."**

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
| **Disk** | `iostat -xz 1` | Disk I/O statistics |
| **Disk** | `iotop` | Per-process I/O |
| **Network** | `ip addr` | IP addresses |
| **Network** | `ss -tulnp` | Listening ports |
| **Network** | `tcpdump -i eth0` | Packet capture |
| **Logs** | `journalctl -xe` | Recent systemd logs |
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

---

*End of Linux Troubleshooting Guide*
