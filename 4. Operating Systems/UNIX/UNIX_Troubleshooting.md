# UNIX Troubleshooting — Real-World Scenarios & Diagnostic Procedures

> **"In UNIX, everything is designed to be inspected, understood, and repaired. The operating system does not hide behind abstraction layers; it hands you the tools to inspect every kernel data structure, every file system block, and every running thread."**

**New to troubleshooting?** Begin with the shared [Troubleshooting Foundations field guide](../../1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) for safe first checks, data-protection warnings, and an escalation checklist.

**Scenario convention:** Follow the [Troubleshooting Documentation Standard](../../Troubleshooting_Standards.md) for levels, safety labels, verification, and escalation evidence.

---

## Scenario 1: Kernel Panic & System Crash Dump Analysis

### The Problem
A production enterprise UNIX server (Solaris/illumos, FreeBSD, or AIX) suddenly reboots, freezes, or halts with a kernel panic message displayed on the serial management console:
```text
panic: page fault
cpuid = 3
KDB: stack backtrace:
#0 0xffffffff80b72a9b at kdb_backtrace+0x5b
#1 0xffffffff80b2a0c6 at vpanic+0x176
#2 0xffffffff80b29f43 at panic+0x43
#3 0xffffffff80fa4c67 at trap_fatal+0x387
#4 0xffffffff80fa4cbf at trap_pfault+0x4f
Uptime: 142d18h22m11s
Dumping 4096 MB: 4012 3910 3808 ... 102 0
Dump complete. Automatic reboot in 15 seconds.
```

### Understanding the Cause
A **kernel panic** is an unrecoverable condition detected by the kernel code running in Ring 0. When an assertion fails, an invalid memory dereference occurs (NULL pointer or unmapped page), or physical hardware signals an uncorrectable machine check error, the kernel deliberately halts execution to prevent data corruption.

Common root causes in UNIX environments:
- **Defective Hardware:** ECC uncorrectable memory errors, failing CPU cores, or bad storage backplanes.
- **Third-Party Kernel Modules:** Out-of-tree device drivers (SAN controllers, proprietary network cards) violating kernel memory safety.
- **Race Conditions / Deadlocks:** Kernel locks (mutexes, rwlocks) acquired in the wrong order under extreme multiprocessing contention.
- **ZFS / UFS Metadata Corruption:** Structural inconsistencies encountered during disk read operations.

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Verify Crash Dump Infrastructure & Settings
Different UNIX flavors configure kernel crash dumps through distinct subsystems:

##### On FreeBSD:
Verify `/etc/rc.conf` has crash dumps enabled to a designated swap partition:
```sh
# Verify dump device configured
dumpon -l
# Output example: /dev/ada0p3

# Check crash dump configuration in /etc/rc.conf
grep dump /etc/rc.conf
# Expected:
# dumpdev="AUTO"      # or dumpdev="/dev/ada0p3"
# savecore_flags="-m 3 -z" # compress and keep last 3 cores
```

##### On Solaris / illumos:
Inspect dump configuration using `dumpadm`:
```sh
dumpadm
# Output:
#   Dump content: default (kernel pages)
#   Dump device: /dev/zvol/dsk/rpool/dump (dedicated ZFS volume)
#   Savecore directory: /var/crash/hostname
#   Savecore enabled: yes
#   Save compressed: on
```

##### On AIX:
Inspect the dump destination and history:
```sh
sysdumpdev -l
# Primary dump device: /dev/lg_dumplv
sysdumpdev -L
# Shows time, status, and size of the most recent dump
```

---

#### Step 2: Post-Mortem Crash Analysis

##### Post-Mortem on FreeBSD using `kgdb`:
When FreeBSD reboots, `savecore(8)` writes the crash dump and kernel symbol table to `/var/crash/vmcore.X` and `/var/crash/kernel.X`.
```sh
# Examine the automated crash report
cat /var/crash/crashinfo.last

# Launch the Kernel GDB debugger against the dump
kgdb /boot/kernel/kernel /var/crash/vmcore.0

# Inside kgdb:
(kgdb) bt
# Displays the complete C stack backtrace with function names and line numbers

(kgdb) thread apply all bt
# Shows what every CPU thread in the kernel was executing at the panic moment

(kgdb) print panicstr
# Prints the exact panic error string (e.g., "page fault in kernel space")

(kgdb) print *td->td_proc
# Inspects the process structure that was active when the trap occurred
```

##### Post-Mortem on Solaris / illumos using `mdb` (Modular Debugger):
```sh
# Open the crash dump with mdb
mdb -k /var/crash/$(uname -n)/unix.0 /var/crash/$(uname -n)/vmcore.0

# Inside mdb:
> ::status
# Prints OS version, panic string, panic CPU, and time of crash

> $C
# Prints call stack backtrace with frame pointers and arguments

> ::panicinfo
# Provides exhaustive panic parameters and faulting register values

> ::stack
# Shows clean symbolic stack trace

> ::threads
# Lists all active kernel threads and their lock states
```

##### Post-Mortem on AIX using `errpt` and `kdb`:
```sh
# Check system error log for crash summary
errpt -a | head -100

# Open AIX kernel debugger
kdb /var/adm/ras/vmcore.0 /usr/lib/boot/unix
(0)> stat
(0)> f
(0)> th *
```

---

#### Step 3: Identify the Faulting Module or Subsystem
1. Look at the top 3-5 frames of the backtrace:
   - If the crash is in `zfs_read()`, `spa_sync()`, or `vdev_*`, inspect ZFS disk pools.
   - If the crash is in `igb_intr()`, `mlx5_*`, or `mfi_*`, an Ethernet or RAID driver crashed.
   - If the crash is in `vm_fault()` or `pmap_enter()`, suspect physical RAM or paging structures.
2. Cross-reference the faulting instruction pointer with module addresses:
   - FreeBSD: `kldstat` inside kgdb.
   - Solaris: `::modctl` inside mdb.

#### Step 4: Remediation & Prevention
| Root Cause | Remediation Procedure |
|---|---|
| **Faulty Kernel Module** | Unload or disable module in `/boot/loader.conf` (FreeBSD) or `/etc/system` (Solaris). |
| **Defective Memory (RAM)** | Run platform hardware diagnostics (IPMI/BMC logs, Sun ILOM, IBM HMC) and replace ECC DIMM. |
| **Outdated Driver Bug** | Boot into single-user mode, mount root filesystem read-write, and upgrade driver package. |
| **Kernel Bug** | Apply official OS patch bundle or security errata update. |

---

## Scenario 2: Severe CPU Starvation & Process Contention

### The Problem
A multi-tenant UNIX server experiences extreme latency. SSH terminal sessions lag, scheduled cron jobs fail to run on time, and the 1-minute, 5-minute, and 15-minute load averages spike far beyond the physical thread count:
```text
$ uptime
 14:22:10 up 62 days,  3:14,  18 users,  load average: 84.32, 61.10, 35.40
```
On a server with 16 physical cores and 32 hardware threads, a load average of 84 means an average of 52 processes are constantly queued waiting for CPU time.

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Determine if Load is CPU-Bound or I/O-Bound
In UNIX, the load average metric reflects both threads actively computing and threads waiting for uninterruptible disk/network I/O.

Run `vmstat` to observe system state in 1-second intervals:
```sh
vmstat 1 5
```
Output analysis:
```text
 procs      memory        page                    disks     faults         cpu
 r  b  w    avm    fre   flt  re  pi  po  fr  de   da0 da1   in   sy   cs  us sy id
48  2  0  32941  14201   120   0   0   0   0   0     2   0  820 45200 98000 88 12  0
```
- **`r` (Run queue):** 48 runnable processes waiting for CPU time.
- **`b` (Blocked):** Only 2 processes blocked in disk wait.
- **`us` (User CPU):** 88% — Applications are actively burning cycles.
- **`sy` (System CPU):** 12% — Moderate kernel overhead.
- **`id` (Idle):** 0% — CPUs are 100% saturated.
- **Conclusion:** This is a **pure CPU saturation** scenario, not I/O wait.

---

#### Step 2: Pinpoint Offending Processes and Threads

##### On FreeBSD:
```sh
# View processes sorted by CPU utilization
top -s 1 -o cpu

# View individual threads (LWP) and their running CPU
top -H -o cpu

# Display complete process tree with thread count and runtime
ps -axH -o pid,tid,user,%cpu,time,comm | sort -k4 -n -r | head -20
```

##### On Solaris / illumos:
```sh
# Interactive process status with per-user rollups
prstat -c 1 5

# Inspect microstate accounting by thread
prstat -L -p <PID> 1

# Check CPU multi-core distribution
mpstat 1 5
```

##### On AIX:
```sh
topas
ps -e -o pid,ppid,user,pcpu,pmem,args --sort=-pcpu | head -20
```

---

#### Step 3: Diagnose Thread Spin & Infinite Loops using Tracing Tools
If a process is consuming 100% of a core, determine what code it is executing.

##### Using DTrace (Solaris, FreeBSD, macOS):
DTrace allows non-disruptive inspection of running production binaries without restarting them:
```sh
# Sample user-space call stacks of the runaway PID every 1001 Hertz
dtrace -n 'profile-1001 /pid == 14820/ { @[ustack()] = count(); }' -c 'sleep 5'
```
The resulting stack trace histogram immediately identifies the exact function and shared library spinning in an infinite loop.

##### Inspecting System Calls using `truss`:
UNIX systems provide `truss` (the UNIX ancestor of Linux `strace`):
```sh
# Attach truss to the high-CPU process to see if it is trapped in rapid syscalls
truss -p 14820

# Count system calls and time spent per syscall
truss -c -p 14820
```

---

#### Step 4: Immediate Remediation & Fair Share Scheduling
1. **Throttle or Demote the Process Priority:**
   ```sh
   # Lower priority dynamically (highest niceness = 20)
   renice 19 -p 14820
   ```
2. **Bind or Restrict to Specific CPU Cores:**
   ```sh
   # On FreeBSD: Bind process to CPU cores 0 and 1 only
   cpuset -l 0-1 -p 14820

   # On Solaris: Use Processor Sets (psrset) or Resource Pools
   psrset -create 0 1
   psrset -bind <PSRSET_ID> 14820
   ```
3. **Terminate Gracefully, Then Forcefully:**
   ```sh
   kill -15 14820     # SIGTERM (clean shutdown)
   sleep 5
   kill -9 14820      # SIGKILL (kernel forcibly destroys process)
   ```

---

## Scenario 3: Memory Exhaustion, Swap Thrashing & Paging Storms

### The Problem
A UNIX database or application server becomes completely unresponsive over network connections. Disk activity LEDs flash solidly, interactive commands take minutes to return, and the system console logs memory warnings:
```text
swap_pager: out of swap space
swap_pager_getswapspace(16): failed
kernel: pid 4821 (postgres), uid 70, was killed: out of swap space
```

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Distinguish Paging from Swapping
In true UNIX memory terminology:
- **Paging:** Individual 4KB pages of inactive memory are pushed to storage (`po` / page out) or retrieved (`pi` / page in). Moderate paging is normal.
- **Swapping:** When physical memory is severely depleted, the kernel's scheduler deactivates **entire processes**, writing their complete working sets to disk. This is known as **swap thrashing** and destroys system responsiveness.

Inspect paging metrics:
```sh
# Check paging activity across 2-second windows
vmstat -w 2 5
```
Watch the `pi` (pages paged in) and `po` (pages paged out) columns. Continuous non-zero values in `po` alongside high `cs` (context switches) indicate acute thrashing.

---

#### Step 2: Inspect Swap Space Allocation

##### On FreeBSD:
```sh
# Check swap usage per device
swapinfo -h
# Output:
# Device          1K-blocks     Used    Avail Capacity
# /dev/ada0p3       8388608  8120400   268208    97%
```

##### On Solaris:
```sh
# Display physical and virtual swap reservations
swap -s
# total: 32410884k bytes allocated + 8140220k reserved = 40551104k used, 120400k available

# List active swap files/partitions
swap -l
```

##### On AIX:
```sh
lsps -a
# Shows percentage of paging space used per volume
```

---

#### Step 3: Analyze ZFS ARC Cache vs. Application Memory (if using ZFS)
ZFS utilizes an Adaptive Replacement Cache (ARC) that can consume up to 90% of physical RAM by default. Under normal conditions, ZFS releases ARC pages when user processes request memory; however, rapid allocations can cause brief memory pressure before ARC eviction completes.

```sh
# On FreeBSD: Inspect ARC sizing and hit rates
top -b | grep -i arc
# Or using sysctl:
sysctl kstat.zfs.misc.arcstats.size
sysctl kstat.zfs.misc.arcstats.c_max

# On Solaris / illumos:
kstat -p zfs:0:arcstats:size
```

If ARC is consuming too much RAM, cap the maximum ARC size dynamically:
```sh
# On FreeBSD: Restrict ARC max to 16GB
sysctl vfs.zfs.arc.max=17179869184

# In /boot/loader.conf (to persist across reboots):
vfs.zfs.arc.max="17179869184"
```

---

#### Step 4: Trace Application Memory Leaks using DTrace
Identify which process is repeatedly requesting memory allocations without freeing them:
```sh
# Track user-space malloc size by process name over 10 seconds
dtrace -n 'pid$target::malloc:entry { @[execname] = sum(arg0); }' -p 4821 -c 'sleep 10'
```

#### Step 5: Emergency Remediation (Adding Swap On-The-Fly)
If physical swap partition is full, create an emergency swap file without rebooting:

##### On FreeBSD:
```sh
# Create a 4GB swap file in /usr/swap
dd if=/dev/zero of=/usr/swap bs=1M count=4096 status=progress
chmod 0600 /usr/swap

# Configure md (memory/vnode disk) device
mdconfig -a -t vnode -f /usr/swap -u 99
swapon /dev/md99

# Verify swap expanded
swapinfo -h
```

##### On Solaris:
```sh
# Create 4GB swap file
mkfile 4g /var/swapfile
swap -a /var/swapfile
swap -l
```

---

## Scenario 4: File System Corruption & Storage Recovery

### The Problem
During boot, the operating system halts into single-user maintenance mode:
```text
Mounting local filesystems:.
/dev/ada0p2: UNEXPECTED INCONSISTENCY; RUN fsck MANUALLY.
Automatic file system check failed; help!
ERROR: /bin/sh on /etc/rc terminated abnormally, going to single user mode
Enter full pathname of shell or RETURN for /bin/sh:
```
Alternatively, in a modern ZFS deployment, data pool status transitions to `DEGRADED` or `FAULTED` with checksum errors reported.

---

### Step-by-Step Diagnostic Procedure

### Part A: Traditional UFS / FFS File System Repair

#### Step 1: Understand the Inconsistency
Traditional UNIX File Systems (UFS2 on FreeBSD/NetBSD, UFS on Solaris) use metadata structures (cylinders, inodes, indirect blocks, free-block bitmaps). An unclean power interruption or disk head crash leaves unlinked inodes or mismatched allocation counts.

#### Step 2: Execute Manual `fsck`
Never run `fsck` on a file system mounted read-write!

```sh
# In single-user shell, ensure root filesystem is mounted read-only
mount -o ro /

# Run interactive fsck against the failing slice
fsck -y /dev/ada0p2
```
What `fsck` phases perform:
1. **Phase 1: Check Blocks and Sizes:** Validates inode format, sizes, and block pointers.
2. **Phase 2: Check Pathnames:** Traverses directory hierarchy from root `/` downwards.
3. **Phase 3: Check Connectivity:** Detects orphaned files and links them into `/lost+found`.
4. **Phase 4: Check Reference Counts:** Corrects link counts in inodes.
5. **Phase 5: Check Cylinder Groups:** Rebuilds free-block and free-inode maps.

#### Step 3: Recovering from Corrupted Primary Superblock
If `fsck` errors with `CANNOT READ BLUSTER OR SUPERBLOCK`:
```sh
# Locate backup superblocks stored across cylinder groups
newfs -N /dev/ada0p2
# Look for output lines: "super-block backups (for fsck -b #) at: 32, 160, 288, 416..."

# Instruct fsck to use the first alternate superblock
fsck -b 32 /dev/ada0p2
```

---

### Part B: ZFS Storage Pool Corruption & Recovery

ZFS is transactional and copy-on-write, rendering traditional `fsck` obsolete. However, disk failures, hardware transport corruption, or missing top-level vdevs require structured diagnosis.

```sh
# Step 1: Examine pool health details
zpool status -v tank
```
Example Output:
```text
  pool: tank
 state: DEGRADED
status: One or more devices has experienced an unrecoverable error.
action: Correct the problem and replace the device with 'zpool replace'.
   see: https://openzfs.github.io/openzfs-docs/msg/ZFS-8000-D3
  scan: scrub repaired 0B in 04:12:30 with 0 errors on Sun Oct 11 04:12:30 2026
config:
        NAME                      STATE     READ WRITE CKSUM
        tank                      DEGRADED     0     0     0
          raidz2-0                DEGRADED     0     0     0
            da1                   ONLINE       0     0     0
            da2                   ONLINE       0     0     0
            da3                   FAULTED     14     2     0  too many errors
            da4                   ONLINE       0     0     0
errors: Permanent errors have been detected in the following files:
        tank/data/vm_images:<0x421>
```

#### Step 2: Replace Failed Physical Drive
```sh
# Offline failing disk
zpool offline tank da3

# Physically swap hardware disk drive

# Replace disk in pool
zpool replace tank da3 /dev/da5

# Monitor resilvering progress
zpool status tank
```

#### Step 3: Responding to Inode Exhaustion (ENOSPC with Free Disk Space)
On classic UFS filesystems:
```sh
# Check inode percentage
df -i
# Filesystem     Size    Used   Avail Capacity iused    ifree %iused  Mounted on
# /dev/ada0p2     50G     22G     24G    48% 6553600        0   100%  /var

# Inodes are 100% full! No new files can be written despite 24GB free disk space.
```
Identify directory with millions of tiny files (often mail spool or session caches):
```sh
find /var -type d -exec sh -c 'echo $(ls -1 "$1" | wc -l) "$1"' _ {} \; | sort -n -r | head -10
# Delete or archive the excess files to free up inodes
```

---

## Scenario 5: Device Driver & Hardware Subsystem Failures

### The Problem
A UNIX host fails to detect a newly inserted PCIe network adapter, Fibre Channel HBA, or NVMe storage module; or an existing device driver begins dropping I/O with continuous bus reset messages in the kernel ring buffer:
```text
(da2:mps0:0:4:0): Retrying command
(da2:mps0:0:4:0): WRITE(10). CDB: 2a 00 12 34 56 78 00 00 20 00
(da2:mps0:0:4:0): CAM status: SCSI Status Error
(da2:mps0:0:4:0): SCSI status: Check Condition
(da2:mps0:0:4:0): Sense Key: MEDIUM ERROR
mps0: mps_wait_command: Device timeout on handle 0x0010
```

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Inspect Hardware Bus Detection

##### On FreeBSD:
```sh
# List all PCI hardware devices detected by ACPI/firmware
pciconf -lv

# Identify devices without an attached driver (look for 'noneX' devices):
pciconf -lv | grep -B 3 "none"
# Output example:
# none1@pci0:3:0:0: class=0x020000 rev=0x01 hdr=0x00 vendor=0x15b3 device=0x1015
# Vendor 0x15b3 is Mellanox; driver module 'mlx5en' is missing or not loaded!

# Check kernel probe messages
dmesg | grep -i pci
```

##### On Solaris / illumos:
Solaris represents all physical devices as a tree structure under `/devices`:
```sh
# Check system configuration tree
prtconf -D

# View physical devices with driver bindings
prtconf -v | grep -A 2 "driver name"

# Inspect dynamically configurable hardware adapters
cfgadm -al
```

---

#### Step 2: Kernel Module (Driver) Management

##### On FreeBSD:
```sh
# List currently loaded kernel modules (KLDs)
kldstat

# Manually load the missing driver module
kldload mlx5en

# Verify the device node was created in the network subsystem
ifconfig -l

# Make permanent across reboots by editing /boot/loader.conf
echo 'mlx5en_load="YES"' >> /boot/loader.conf
```

##### On Solaris / illumos:
```sh
# Force re-scan of hardware device tree and create nodes in /dev
devfsadm -v

# Clean up broken device links
devfsadm -C -v

# Check module status
modinfo | grep -i hba
```

---

#### Step 3: SCSI / CAM Subsystem Diagnostics (Storage Controller Handoff)
On FreeBSD, CAM (Common Access Method) controls all SCSI, ATA, and NVMe transfers:
```sh
# List all CAM attached storage targets
camcontrol devlist

# Run SCSI inquiry against specific target
camcontrol inquiry da2

# Inspect SCSI defects and S.M.A.R.T. health directly
camcontrol smap da2
smartctl -a /dev/da2
```

---

## Scenario 6: File Permissions, Security Flags & MAC Frameworks

### The Problem
Even as the `root` superuser, an administrator is unable to modify, overwrite, or delete a critical system file:
```text
# rm -f /etc/resolv.conf
rm: /etc/resolv.conf: Operation not permitted
```
Traditional UNIX permissions show `rwxr-xr-x` owned by `root:wheel`, yet all modifications fail immediately.

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Check BSD File Flags (`chflags`)
FreeBSD and macOS Darwin implement BSD file flags in addition to standard POSIX permissions.

Inspect file flags using `ls -lo`:
```sh
ls -lo /etc/resolv.conf
# Output:
# -rw-r--r--  1 root wheel schg 42 Oct 10 12:00 /etc/resolv.conf
```
Notice the flag **`schg`** (System Immutable Flag).

##### BSD Flags Reference:
| Flag | Name | Permitted Modifier | Behavior |
|---|---|---|---|
| **`uchg`** | User Immutable | File owner or root | Cannot be deleted, renamed, or modified |
| **`schg`** | System Immutable | Root only (when securelevel ≤ 0) | File cannot be modified even by root |
| **`sappnd`** | System Append-Only | Root only | Data may only be appended; cannot overwrite |
| **`uappend`** | User Append-Only | Owner or root | Append-only mode |

##### Resolution:
```sh
# Clear the system immutable flag
chflags noschg /etc/resolv.conf

# Now modifications succeed
rm /etc/resolv.conf
```

*Note on Securelevel:* If the kernel security level (`sysctl kern.securelevel`) is `1` or higher, the kernel strictly forbids clearing `schg` flags until the machine boots down into single-user mode.

---

#### Step 2: Inspect POSIX.1e & NFSv4 Extended Access Control Lists (ACLs)
Modern UNIX platforms support granular ACLs that override standard 3-digit octal permissions:

```sh
# Check ACLs on FreeBSD / ZFS
getfacl /data/secure_docs/
# Output:
# # file: /data/secure_docs/
# # owner: root
# # group: wheel
# user::rwx
# user:jdoe:---:deny
# group::r-x
# mask::r-x
# other::---

# Remove the explicit deny ACE for jdoe
setfacl -x u:jdoe /data/secure_docs/
```

---

#### Step 3: Solaris RBAC (Role-Based Access Control)
In Solaris, administrative power is divided into authorizations and execution profiles rather than granting blank `sudo` access:
```sh
# Check authorizations assigned to user
auths jdoe

# Check execution profiles
profiles jdoe

# Check user role mapping in /etc/user_attr
grep jdoe /etc/user_attr
# Output: jdoe::::type=normal;roles=netadmin,secadmin
```

---

## Scenario 7: Service Initialization & Daemon Management Failures

### The Problem
A vital network service (e.g., PostgreSQL, BIND DNS, Apache) fails to start at boot or repeatedly terminates immediately upon launch without writing entries to standard application logfiles.

---

### Step-by-Step Diagnostic Procedure

### Part A: Solaris / illumos SMF (Service Management Facility)
SMF replaces traditional init scripts with a robust fault-managed state engine.

#### Step 1: Inspect Failing Service State
```sh
# View all degraded or faulted SMF services
svcs -xv
```
Output:
```text
svc:/network/dns/server:default (BIND DNS Server)
 State: maintenance since Mon Oct 12 09:15:20 2026
Reason: Start method failed repeatedly, exited with status 1.
   See: http://illumos.org/msg/SMF-8000-KS
   See: /var/svc/log/network-dns-server:default.log
Impact: This service is not running.
```

#### Step 2: Read SMF Method Log
```sh
# Examine the exact stdout/stderr of the start method
cat /var/svc/log/network-dns-server:default.log
```
Common findings: Missing configuration syntax error or wrong file ownership on configuration files.

#### Step 3: Clear Maintenance State
After fixing the underlying configuration error:
```sh
# Clear fault and instruct SMF restarter to re-evaluate service
svcadm clear svc:/network/dns/server:default

# Verify service transitions to 'online'
svcs svc:/network/dns/server:default
```

---

### Part B: FreeBSD `rc.d` System Initialization

#### Step 1: Test Service Configuration and Syntax
FreeBSD services utilize modular shell scripts under `/etc/rc.d/` and `/usr/local/etc/rc.d/`.

```sh
# Check if the service is enabled in /etc/rc.conf
service named rcvar
# Output:
# # named
# named_enable="NO"

# Enable service properly
sysrc named_enable="YES"
```

#### Step 2: Run Daemon in Foreground Debug Mode
If the service crashes silently upon invocation:
```sh
# Run rc script with full shell execution tracing (-x)
sh -x /usr/local/etc/rc.d/named start
```
This prints every command, variable assignment, and permission check executed by the init script right up to the exact line of failure.

---

## Scenario 8: Network Stack, Routing & Socket Exhaustion

### The Problem
A busy UNIX API gateway or web proxy stops accepting incoming TCP connections. Clients report `Connection timed out` or `Connection refused`. Existing connections remain responsive, but new handshakes are dropped.

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Diagnose Listen Queue (Syn Queue & Accept Queue) Overflows
When incoming connection requests arrive faster than the user-space daemon can invoke `accept()`, the kernel listen backlog overflows and incoming SYNs are dropped.

##### On FreeBSD:
```sh
# Inspect TCP listen queue lengths (-L)
netstat -Lan
```
Output:
```text
Current listen queue sizes (qlen/incqlen/maxqlen)
Proto Listen         Local Address          
tcp4  1024/0/1024    *.80                   
tcp4  128/0/128      *.443                  
```
- **`qlen`:** Current pending connections waiting for application `accept()`.
- **`maxqlen`:** Maximum queue depth allowed by the socket backlog parameter.
- **Analysis:** `qlen` equals `maxqlen` (1024/0/1024)! The accept queue is 100% full.

Check dropped connection statistics:
```sh
netstat -s -p tcp | grep "listen queue"
# Output:
#   184209 listen queue overflows
```

##### Remediation:
Increase global socket listen limit in `/etc/sysctl.conf`:
```sh
# Increase kernel maximum backlog limit
sysctl kern.ipc.somaxconn=4096
echo 'kern.ipc.somaxconn=4096' >> /etc/sysctl.conf
```
Then configure the application (e.g., Nginx `backlog=4096` in the listen directive) and reload.

---

#### Step 2: Diagnose Ephemeral Port Exhaustion & TIME_WAIT Accumulation
High-traffic reverse proxies can exhaust all outbound ephemeral client ports:
```sh
# Count connections by state
netstat -an -f inet | awk '/^tcp/ {++S[$6]} END {for(a in S) print a, S[a]}'
# Output:
# LISTEN 12
# ESTABLISHED 2450
# TIME_WAIT 62800
```
Over 60,000 sockets are lingering in `TIME_WAIT`!

##### Remediation:
1. Enable TCP timestamp extensions and tune socket recycling:
   ```sh
   # On FreeBSD:
   sysctl net.inet.tcp.maxtcptw=120000
   sysctl net.inet.ip.portrange.first=1024
   sysctl net.inet.ip.portrange.last=65535
   ```
2. Enable keepalive connections to upstream backends to avoid frequent connect/disconnect churn.

---

#### Step 3: Inspect Packet Filter (PF) State Table Limits
FreeBSD, OpenBSD, and macOS utilize the **PF (Packet Filter)** firewall. When firewall state tables fill up, all subsequent new connections are blocked:
```sh
# Check PF state table utilization
pfctl -si | grep -A 4 "State Table"
# Output:
# State Table                          current        half-dead         limit
#   states                               100000                0        100000
#   searches                          149204012
#   inserts                             2890124
#   removals                            2790124
```
The state table is at its hard limit (100,000 states).

##### Remediation:
Double the state table capacity immediately without dropping firewall protection:
```sh
pfctl -e -m states 200000

# Update /etc/pf.conf:
# set limit states 200000
pfctl -f /etc/pf.conf
```

---

## Scenario 9: Remote SSH Access Fails While the UNIX Host Is Otherwise Reachable

### The Problem
An administrator receives **“Connection refused,” “Connection timed out,” “Permission denied (publickey),”** or a host-key warning when connecting to a FreeBSD, Solaris/illumos, or AIX server. The server may still answer monitoring checks or console access.

### Understanding the Cause (Beginner-Friendly)
Remote access passes through separate gates: network path, firewall, SSH service, account authorization, and key/host trust. The error identifies the first gate that failed:

| Error | Usually means |
|---|---|
| `Connection timed out` | Packets are not reaching the server or the reply is blocked |
| `Connection refused` | Host is reachable but no service is listening on the target port |
| `Permission denied` | SSH reached the server, but the account, key, or policy was rejected |
| Host-key changed warning | Identity key changed; treat it as a possible security event until verified |

### Step-by-Step Diagnostic Procedure

#### Step 1: Test the Path from a Permitted Client

```bash
# Substitute the approved hostname and port.
ping server.example.net
nc -zvw 3 server.example.net 22
ssh -vvv user@server.example.net
```

`ssh -vvv` shows the stage at which the client stops. Share only the relevant error lines; redact usernames, addresses, and key material as required.

#### Step 2: Confirm That SSH Is Running and Listening

Use console or out-of-band access rather than weakening firewall rules remotely.

| Platform | Service check | Listening-port check |
|---|---|---|
| FreeBSD | `service sshd status` | `sockstat -4 -l -P tcp -p 22` |
| Solaris / illumos | `svcs -xv svc:/network/ssh:default` | `netstat -an \| grep '\\.22 '` |
| AIX | `lssrc -s sshd` | `netstat -an \| grep '\\.22 '` |

If SSH is not running, read its service log and configuration before starting or restarting it. A failed start commonly indicates a syntax error, missing host key, full filesystem, or unavailable dependency.

#### Step 3: Validate the Server-Side Account and Key Permissions

Check that the intended account exists, is not locked or expired, has a valid shell, and has the correct home directory ownership. For key-based access, SSH normally rejects overly permissive settings:

```bash
# Run as the affected user or an authorized administrator.
ls -ld "$HOME" "$HOME/.ssh"
ls -l "$HOME/.ssh/authorized_keys"

# Typical secure permissions for OpenSSH key authentication
chmod 700 "$HOME/.ssh"
chmod 600 "$HOME/.ssh/authorized_keys"
```

Do not copy a private key to the server. The server should hold only the user’s public key in `authorized_keys`. Also avoid enabling direct root login as a quick workaround; use a named administrative account and the platform’s approved privilege process.

#### Step 4: Check Firewall and Access Policy

Confirm that the source network, destination address, port, and protocol are authorized in the host firewall and network firewall. Check SSH allow/deny lists and, on Solaris/illumos, service properties; on AIX, check TCP wrappers or local policy where used. Make the smallest approved rule change and document it.

#### Step 5: Treat Host-Key Warnings as a Security Check

An SSH host-key warning can occur after a legitimate rebuild, but it can also indicate that traffic is being intercepted. Verify the new fingerprint using a trusted console, asset record, or administrator before updating `known_hosts`. Never bypass verification simply to suppress the warning.

---

## UNIX Diagnostics Quick-Reference Cheat Sheet

| Task | FreeBSD / BSD | Solaris / illumos | AIX |
|---|---|---|---|
| **System Crash Analysis** | `kgdb /boot/kernel/kernel vmcore.X` | `mdb -k unix.X vmcore.X` | `kdb vmcore.X /usr/lib/boot/unix` |
| **Real-time CPU & Threads** | `top -H`, `ps -axH` | `prstat -L`, `mpstat 1` | `topas`, `ps -emo THREAD` |
| **System Tracing** | `dtrace`, `truss -p <PID>` | `dtrace`, `truss -p <PID>` | `trace`, `truss -p <PID>` |
| **Memory & Paging** | `vmstat -w 1`, `swapinfo -h` | `vmstat 1`, `swap -l`, `swap -s` | `vmstat 1`, `lsps -a` |
| **ZFS Storage Health** | `zpool status -v tank` | `zpool status -v tank` | N/A (JFS2: `fsck -y /dev/hdX`) |
| **Hardware Device Tree** | `pciconf -lv`, `camcontrol devlist` | `prtconf -D`, `cfgadm -al` | `lsdev -C`, `lscfg -vp` |
| **Kernel Modules** | `kldstat`, `kldload <mod>` | `modinfo`, `modload <mod>` | `genkex` |
| **File Attributes / ACLs** | `ls -lo`, `chflags`, `getfacl` | `ls -v`, `getfacl`, `setfacl` | `aclget <file>`, `aclput` |
| **Service Control** | `service <name> status/restart` | `svcs -xv`, `svcadm restart` | `lssrc -a`, `startsrc -s <name>` |
| **Socket & Network Queue** | `netstat -Lan`, `sockstat -4` | `netstat -an`, `ipadm show-addr` | `netstat -v`, `netstat -an` |
| **SSH Access** | `service sshd status`, `sockstat` | `svcs -xv`, `netstat` | `lssrc -s sshd`, `netstat` |
