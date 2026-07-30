# 🚀 Complete Mastery Curriculum: Cloud Infrastructure, SRE & DevOps

> **From Absolute Zero to Production-Ready Cloud Engineer**
> A comprehensive, mentor-guided training program covering every critical topic.

---

## How to Use This Curriculum

This curriculum is designed as a **progressive learning path**. Each section builds upon the previous one. Topics are organized into three major phases:

| Phase | Focus Area | Duration (Estimate) |
|-------|-----------|---------------------|
| **Phase 1** | Core Engineering Fundamentals | 8–12 weeks |
| **Phase 2** | Cloud & IT Infrastructure | 16–24 weeks |
| **Phase 3** | Advanced Engineering Methodologies (SRE + DevOps) | 12–16 weeks |

> [!TIP]
> Don't rush. Depth of understanding matters more than speed. Each section includes hands-on exercises — **do every single one**.

---

# PHASE 1: CORE ENGINEERING FUNDAMENTALS

---

# 1. Computer Fundamentals & System Components

## 1.1 What is a Computer?

A computer is an **electronic device** that accepts data (input), processes it according to a set of instructions (program), and produces results (output). At its core, every computer — from a Raspberry Pi to a hyperscale data center node — follows the same fundamental architecture.

### The Von Neumann Architecture

All modern computers are based on the **Von Neumann Architecture** (1945), which defines five key components:

```
┌─────────────────────────────────────────────────────┐
│                   COMPUTER SYSTEM                    │
│                                                     │
│  ┌──────────┐    ┌──────────────────┐               │
│  │  INPUT   │───▶│                  │               │
│  │ DEVICES  │    │   CENTRAL        │  ┌──────────┐ │
│  └──────────┘    │   PROCESSING     │──│  MEMORY  │ │
│                  │   UNIT (CPU)     │──│  (RAM)   │ │
│  ┌──────────┐    │                  │  └──────────┘ │
│  │  OUTPUT  │◀───│  ┌────┐ ┌─────┐ │               │
│  │ DEVICES  │    │  │ALU │ │ CU  │ │  ┌──────────┐ │
│  └──────────┘    │  └────┘ └─────┘ │──│ STORAGE  │ │
│                  └──────────────────┘  └──────────┘ │
└─────────────────────────────────────────────────────┘
```

- **Input Unit**: Receives data from the outside world (keyboard, mouse, network interface, sensors)
- **Output Unit**: Sends processed data to the outside world (monitor, printer, network interface)
- **Central Processing Unit (CPU)**: The "brain" — performs all calculations and logic
  - **ALU (Arithmetic Logic Unit)**: Performs mathematical and logical operations
  - **CU (Control Unit)**: Directs the flow of data between CPU, memory, and I/O devices
- **Memory (Primary Storage / RAM)**: Temporary, fast storage for actively used data and instructions
- **Storage (Secondary Storage)**: Persistent storage for data (HDD, SSD, NVMe)

### Key Concepts

| Concept | Description |
|---------|-------------|
| **Binary System** | Computers operate in binary (0s and 1s). Each 0 or 1 is a **bit**. 8 bits = 1 **byte**. |
| **Instruction Cycle** | Fetch → Decode → Execute → Store (the fundamental CPU loop) |
| **Clock Speed** | Measured in GHz; indicates how many instruction cycles per second |
| **Word Size** | 32-bit vs 64-bit determines how much data the CPU can process per cycle |

---

## 1.2 System Components — Deep Dive

### 1.2.1 The Central Processing Unit (CPU)

The CPU is the most critical component. Understanding it is essential for capacity planning in cloud environments.

**Key CPU Concepts:**

| Term | Explanation | Cloud Relevance |
|------|------------|-----------------|
| **Cores** | Independent processing units within a single CPU chip | Cloud vCPUs map to physical cores or hyperthreads |
| **Threads** | Virtual execution paths; hyperthreading allows 2 threads per core | AWS vCPU = 1 hyperthread typically |
| **Cache (L1/L2/L3)** | Ultra-fast memory on the CPU die. L1 is fastest but smallest | Affects performance of compute-intensive workloads |
| **Clock Speed (GHz)** | Cycles per second. Higher = faster individual operations | High-frequency instances (e.g., AWS z1d) for latency-sensitive apps |
| **Instruction Set (ISA)** | x86_64 (Intel/AMD) vs ARM (AWS Graviton, Ampere Altra) | ARM instances are cheaper and more power-efficient in cloud |
| **TDP (Thermal Design Power)** | Heat output in watts; indicates power consumption | Critical for data center design and sustainability |

**CPU Architectures in Cloud:**

| Architecture | Examples | Used In |
|-------------|----------|---------|
| x86_64 | Intel Xeon, AMD EPYC | Most cloud instances (AWS m5, GCP n2, Azure Dv5) |
| ARM64 (AArch64) | AWS Graviton3/4, Ampere Altra | AWS t4g/m7g, GCP Tau T2A, Azure Cobalt 100 |
| GPU | NVIDIA A100/H100/B200 | ML training, rendering (AWS p5, GCP a3, Azure ND) |
| Custom ASICs | Google TPU, AWS Inferentia/Trainium | ML inference and training |

### 1.2.2 Memory (RAM — Random Access Memory)

RAM is **volatile** (data is lost when power is removed) and provides **fast** access to data the CPU is actively using.

**Key Memory Concepts:**

| Term | Description |
|------|-------------|
| **DRAM** | Dynamic RAM — the standard type used in servers. Requires constant refresh. |
| **DDR4/DDR5** | Double Data Rate generations. DDR5 offers higher bandwidth and lower power. |
| **ECC Memory** | Error-Correcting Code memory — detects and corrects single-bit errors. **Mandatory in servers.** |
| **Memory Channels** | More channels = higher bandwidth. Server CPUs support 6-12 channels. |
| **Memory Bandwidth** | GB/s of data transfer. Critical for HPC and ML workloads. |
| **NUMA** | Non-Uniform Memory Access — memory access time depends on which CPU socket "owns" the memory. |

**Why Memory Matters for Cloud:**
- **Insufficient RAM** → swapping to disk → catastrophic performance degradation
- **Memory-optimized instances** (AWS r6g, GCP m2, Azure Ev5) exist for in-memory databases (Redis, SAP HANA)
- **Over-provisioning** wastes money; **under-provisioning** causes OOM (Out of Memory) kills
- Container memory limits (`cgroup` limits) are how Kubernetes enforces memory quotas

### 1.2.3 Storage

Storage is **non-volatile** (persists without power). Understanding storage types is critical for cloud architecture.

**Storage Hierarchy (Speed vs Cost vs Persistence):**

```
Speed ▲
      │  CPU Registers (< 1ns)
      │  L1 Cache (~1ns, ~64KB)
      │  L2 Cache (~4ns, ~256KB)
      │  L3 Cache (~12ns, ~32MB)
      │  RAM (~100ns, 16-512GB+)
      │  NVMe SSD (~20μs, TB scale)
      │  SATA SSD (~100μs, TB scale)
      │  HDD (~10ms, TB-PB scale)
      │  Tape / Archive (seconds-hours, PB+ scale)
      ▼
Cost per GB ──────────────────────────────────▶
```

**Storage Types in Detail:**

| Type | Technology | Speed | Durability | Use Case |
|------|-----------|-------|------------|----------|
| **HDD** | Spinning magnetic platters | ~100-200 MB/s | High | Bulk storage, backups, archives |
| **SATA SSD** | NAND flash via SATA interface | ~500 MB/s | Very High | General workloads, boot drives |
| **NVMe SSD** | NAND flash via PCIe bus | 3-7 GB/s (PCIe 4/5) | Very High | Databases, high-IOPS workloads |
| **Optane / Persistent Memory** | 3D XPoint | Near-RAM speed | Non-volatile | In-memory databases, caching |

**Cloud Storage Mapping:**

| On-Premises | AWS | GCP | Azure |
|-------------|-----|-----|-------|
| Local SSD | Instance Store (ephemeral) | Local SSD | Temp disk |
| SAN/NAS (Block) | EBS (gp3, io2) | Persistent Disk (pd-ssd, pd-balanced) | Managed Disk (Premium SSD v2) |
| NFS / File Share | EFS, FSx | Filestore | Azure Files, Azure NetApp Files |
| Object Storage | S3 | Cloud Storage (GCS) | Blob Storage |
| Archive / Tape | S3 Glacier Deep Archive | Archive Storage | Archive tier |

**Key Storage Metrics:**

| Metric | What It Measures | Why It Matters |
|--------|-----------------|----------------|
| **IOPS** | Input/Output Operations Per Second | Database transaction throughput |
| **Throughput** | MB/s or GB/s of data transfer | Large file reads/writes, streaming |
| **Latency** | Time for a single I/O operation | User-facing application responsiveness |
| **Durability** | Probability of data survival (e.g., 99.999999999% for S3) | Data loss risk |

### 1.2.4 Motherboard & Bus Architecture

The motherboard connects all components via **buses** (data highways).

**Key Bus Concepts:**

| Bus | Purpose | Relevance |
|-----|---------|-----------|
| **PCIe** (Peripheral Component Interconnect Express) | Connects GPUs, NVMe SSDs, NICs to CPU | PCIe gen and lane count determine device bandwidth |
| **DMI** (Direct Media Interface) | Connects CPU to chipset/southbridge | Bandwidth bottleneck for I/O heavy workloads |
| **Memory Bus** | Connects CPU to RAM | DDR4 vs DDR5, channel count |
| **QPI / UPI** (Intel) or **Infinity Fabric** (AMD) | Connects multiple CPU sockets | NUMA topology, inter-socket bandwidth |

### 1.2.5 Network Interface Cards (NICs)

NICs connect the computer to a network. In cloud and data center contexts, networking performance is paramount.

| NIC Speed | Common Name | Typical Use |
|-----------|------------|-------------|
| 1 Gbps | 1GbE | Legacy, small workloads |
| 10 Gbps | 10GbE | Standard for modern servers |
| 25 Gbps | 25GbE | Current baseline in hyperscale DCs |
| 100 Gbps | 100GbE | High-performance, inter-rack/spine |
| 200/400 Gbps | 200/400GbE | AI/ML clusters, storage fabrics |

**Advanced NIC Features:**
- **SR-IOV** (Single Root I/O Virtualization): Allows a physical NIC to present as multiple virtual NICs, bypassing the hypervisor for near-bare-metal performance. Used by AWS ENA, GCP Virtio, Azure Accelerated Networking.
- **DPDK** (Data Plane Development Kit): User-space networking for extreme packet processing performance.
- **RDMA** (Remote Direct Memory Access): Direct memory-to-memory data transfer over network without CPU involvement. Used in HPC and ML training (InfiniBand, RoCE).
- **SmartNICs / DPUs**: Offload networking, security, and storage functions from the CPU (AWS Nitro, Azure FPGA SmartNICs, NVIDIA BlueField).

### 1.2.6 Power Supply, Cooling, and Physical Infrastructure

> [!NOTE]
> You might think this is irrelevant for cloud engineers, but understanding physical infrastructure helps you understand **availability zones, redundancy, and failure domains** in cloud architectures.

| Component | Description | Cloud Relevance |
|-----------|------------|-----------------|
| **PSU (Power Supply Unit)** | Converts AC to DC power. Servers use redundant PSUs. | Power redundancy = uptime. Cloud AZs have independent power. |
| **UPS (Uninterruptible Power Supply)** | Battery backup during power outage | Data centers have massive UPS + diesel generators |
| **Cooling** | Air cooling, liquid cooling, immersion cooling | Cooling is ~40% of DC energy cost. Affects where DCs are built. |
| **Rack** | Standard 19-inch server rack (measured in "U" units, 1U = 1.75") | Cloud providers measure capacity in racks per AZ |
| **PDU (Power Distribution Unit)** | Distributes power within a rack | Redundant (A+B) power feeds |

---

## 1.3 Operating Systems Fundamentals

### What is an Operating System?

An **Operating System (OS)** is system software that manages hardware resources and provides services for application software. It acts as the intermediary between users/applications and the computer hardware.

```
┌───────────────────────────────┐
│        Applications           │
│  (Web servers, databases,     │
│   containers, user programs)  │
├───────────────────────────────┤
│     Operating System          │
│  ┌─────────┬────────────────┐ │
│  │ Kernel  │ System Services│ │
│  │(core OS)│ (init, cron,   │ │
│  │         │  logging, etc) │ │
│  └─────────┴────────────────┘ │
├───────────────────────────────┤
│        Hardware               │
│  (CPU, RAM, Disk, NIC, GPU)   │
└───────────────────────────────┘
```

### 1.3.1 The Kernel

The **kernel** is the core of the OS. It has complete control over the hardware.

**Key Kernel Responsibilities:**

| Function | Description |
|----------|-------------|
| **Process Management** | Creating, scheduling, and terminating processes. Manages CPU time slices. |
| **Memory Management** | Virtual memory, paging, swapping, memory protection between processes. |
| **File System Management** | Organizing data on disk (ext4, XFS, ZFS, NTFS, Btrfs). |
| **Device Management** | Communicating with hardware via device drivers. |
| **Networking** | TCP/IP stack, socket management, packet routing. |
| **Security** | User permissions, access control, namespaces, cgroups. |

**Kernel Types:**

| Type | Description | Example |
|------|-------------|---------|
| **Monolithic** | Entire OS runs in kernel space. Fast but large attack surface. | Linux |
| **Microkernel** | Minimal kernel; services run in user space. Secure but slower. | MINIX, QNX |
| **Hybrid** | Mix of monolithic and microkernel approaches. | Windows NT, macOS (XNU) |

### 1.3.2 Linux — The Cloud OS

> [!IMPORTANT]
> **Linux runs over 90% of cloud workloads.** Mastering Linux is non-negotiable for any cloud/SRE/DevOps role.

**Why Linux Dominates the Cloud:**
- **Open source**: No licensing costs at scale
- **Stability**: Uptimes measured in years
- **Security**: Frequent patches, strong permissions model, SELinux/AppArmor
- **Performance**: Kernel is highly optimized for server workloads
- **Flexibility**: Runs on everything from IoT to supercomputers
- **Container-native**: Docker, Kubernetes, containerd all built on Linux primitives (namespaces, cgroups)

**Key Linux Distributions for Cloud/SRE:**

| Distribution | Use Case | Notes |
|-------------|----------|-------|
| **Ubuntu Server (LTS)** | General purpose, most popular in cloud | 5-year support. Huge community. Default on many cloud platforms. |
| **Amazon Linux 2023** | AWS-optimized | Tuned for AWS, long-term support, dnf-based |
| **RHEL (Red Hat Enterprise Linux)** | Enterprise, compliance-heavy environments | Paid support, certifications (RHCSA/RHCE). Basis for CentOS Stream. |
| **Rocky Linux / AlmaLinux** | RHEL-compatible, free | Community successors to CentOS |
| **Debian** | Stability-focused | Foundation for Ubuntu. Very conservative updates. |
| **Alpine Linux** | Minimal container base images | ~5MB base image. Uses musl libc instead of glibc. |
| **Fedora CoreOS** | Immutable, container-optimized OS | Auto-updates, designed for Kubernetes nodes |
| **Bottlerocket (AWS)** | Container-optimized OS by AWS | Minimal, secure, purpose-built for containers |
| **Google Container-Optimized OS (cos)** | GKE node OS | Minimal, auto-updated, secure |

### 1.3.3 Essential Linux Commands & Concepts

**File System Hierarchy (FHS):**

```
/                   Root directory
├── bin/            Essential user commands (ls, cp, mv)
├── boot/           Boot loader files (kernel, initramfs)
├── dev/            Device files (sda, tty, null, random)
├── etc/            System configuration files
├── home/           User home directories
├── lib/            Shared libraries
├── mnt/ & media/   Mount points for external storage
├── opt/            Optional/third-party software
├── proc/           Virtual filesystem for process/kernel info
├── root/           Root user's home directory
├── sbin/           System administration commands
├── sys/            Virtual filesystem for kernel/hardware info
├── tmp/            Temporary files (cleared on reboot)
├── usr/            User programs, libraries, documentation
│   ├── bin/        User commands
│   ├── lib/        Libraries
│   ├── local/      Locally installed software
│   └── share/      Shared data (man pages, etc.)
└── var/            Variable data (logs, caches, spool)
    ├── log/        System and application logs
    ├── lib/        Variable state data
    └── tmp/        Temporary files preserved across reboots
```

**Critical Command Categories:**

**Navigation & File Operations:**
```bash
pwd                     # Print working directory
ls -la                  # List all files with details (permissions, size, owner)
cd /path/to/dir         # Change directory
mkdir -p a/b/c          # Create nested directories
cp -r source/ dest/     # Copy recursively
mv old new              # Move/rename
rm -rf directory/       # Remove recursively (DANGEROUS — be careful!)
find / -name "*.log" -mtime +7    # Find log files older than 7 days
locate filename         # Fast file search (uses updatedb index)
tree -L 2               # Show directory tree, 2 levels deep
```

**File Viewing & Editing:**
```bash
cat file.txt            # Display entire file
less file.txt           # Paginated viewing (press q to quit)
head -n 20 file.txt     # First 20 lines
tail -f /var/log/syslog # Follow log file in real-time (essential for debugging!)
vim file.txt            # Terminal text editor (learn at least basics)
nano file.txt           # Simpler terminal editor
grep -rn "pattern" .    # Search for pattern recursively with line numbers
awk '{print $1, $3}'    # Column-based text processing
sed 's/old/new/g'       # Stream editor for text substitution
wc -l file.txt          # Count lines
diff file1 file2        # Compare files
```

**User & Permission Management:**
```bash
whoami                  # Current user
id                      # User ID, group ID, groups
sudo command            # Run as root
useradd -m username     # Create user with home directory
usermod -aG group user  # Add user to group
passwd username         # Set/change password
chmod 755 file          # Change permissions (rwxr-xr-x)
chmod u+x script.sh     # Add execute for owner
chown user:group file   # Change ownership
```

**Permission Notation Explained:**
```
-rwxr-xr--  1  owner  group  size  date  filename
│├─┤├─┤├─┤
│ │   │  │
│ │   │  └── Other: r-- (read only)
│ │   └───── Group: r-x (read + execute)
│ └───────── Owner: rwx (read + write + execute)
└─────────── Type: - (file), d (directory), l (symlink)

Numeric: r=4, w=2, x=1
755 = rwx(7) r-x(5) r-x(5)
644 = rw-(6) r--(4) r--(4)
```

**Process Management:**
```bash
ps aux                  # List all processes
top / htop              # Real-time process monitor
kill PID                # Send SIGTERM (graceful shutdown)
kill -9 PID             # Send SIGKILL (force kill — last resort!)
kill -HUP PID           # Send SIGHUP (reload config for many daemons)
nohup command &         # Run in background, persist after logout
jobs / fg / bg          # Job control
nice -n 10 command      # Run with lower priority
renice -n -5 -p PID     # Change priority of running process
systemctl status nginx  # Check service status (systemd)
systemctl restart nginx # Restart service
journalctl -u nginx -f  # Follow service logs (systemd)
```

**Disk & Storage:**
```bash
df -h                   # Disk space usage (human-readable)
du -sh /var/log/        # Size of directory
lsblk                   # List block devices
fdisk -l                # List disk partitions
mount /dev/sdb1 /mnt    # Mount filesystem
umount /mnt             # Unmount
blkid                   # Show UUIDs of block devices
cat /etc/fstab          # Persistent mount configuration
iostat -x 1             # Disk I/O statistics (from sysstat)
```

**Network Commands (Preview — Deep dive in Networking section):**
```bash
ip addr show            # Show IP addresses (modern replacement for ifconfig)
ip route show           # Show routing table
ss -tulnp               # Show listening ports (modern replacement for netstat)
curl -v https://example.com  # HTTP request with verbose output
dig example.com         # DNS lookup
traceroute example.com  # Trace network path
ping -c 4 host          # Test connectivity
nmap -sV host           # Port scanning and service detection
tcpdump -i eth0 port 80 # Packet capture
```

**System Information:**
```bash
uname -a                # Kernel version, architecture
cat /etc/os-release     # OS distribution info
lscpu                   # CPU information
free -h                 # Memory usage
uptime                  # System uptime and load averages
dmesg                   # Kernel ring buffer messages
lspci                   # PCI devices (NICs, GPUs, etc.)
lsusb                   # USB devices
```

### 1.3.4 Package Management

| Distribution Family | Package Manager | Commands |
|---------------------|----------------|----------|
| Debian/Ubuntu | `apt` (APT) | `apt update`, `apt install pkg`, `apt remove pkg`, `apt upgrade` |
| RHEL/CentOS/Fedora | `dnf` (YUM successor) | `dnf install pkg`, `dnf remove pkg`, `dnf update` |
| Alpine | `apk` | `apk add pkg`, `apk del pkg`, `apk update` |
| Arch | `pacman` | `pacman -S pkg`, `pacman -R pkg`, `pacman -Syu` |

### 1.3.5 Systemd — The Modern Init System

`systemd` is the init system and service manager for most modern Linux distributions. It manages the entire lifecycle of services (daemons).

**Key systemd Concepts:**

| Concept | Description |
|---------|-------------|
| **Unit** | A resource systemd manages (service, socket, timer, mount, etc.) |
| **Service Unit (.service)** | Defines how to start/stop a daemon |
| **Target** | A group of units (similar to runlevels). E.g., `multi-user.target` |
| **Journal** | systemd's logging system, accessed via `journalctl` |

**Example Service Unit File** (`/etc/systemd/system/myapp.service`):
```ini
[Unit]
Description=My Application Server
After=network.target postgresql.service
Wants=postgresql.service

[Service]
Type=simple
User=appuser
Group=appuser
WorkingDirectory=/opt/myapp
ExecStart=/opt/myapp/bin/server --config /etc/myapp/config.yaml
ExecReload=/bin/kill -HUP $MAINPID
Restart=on-failure
RestartSec=5
LimitNOFILE=65536
Environment=NODE_ENV=production

[Install]
WantedBy=multi-user.target
```

**Essential systemctl Commands:**
```bash
systemctl start myapp           # Start service
systemctl stop myapp            # Stop service
systemctl restart myapp         # Restart service
systemctl reload myapp          # Reload config (if supported)
systemctl enable myapp          # Start on boot
systemctl disable myapp         # Don't start on boot
systemctl status myapp          # Check status
systemctl daemon-reload         # Reload unit files after editing
systemctl list-units --failed   # Show failed services
```

### 1.3.6 Virtualization Fundamentals

> [!IMPORTANT]
> Virtualization is the **foundation of cloud computing**. Every cloud instance you launch is a virtual machine (or runs on virtualization technology).

**Types of Virtualization:**

```
┌─────────────────────────────────────────────────────────┐
│              TYPE 1 (Bare-Metal) HYPERVISOR              │
│                                                         │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐                 │
│  │  VM 1   │  │  VM 2   │  │  VM 3   │                 │
│  │ (Linux) │  │(Windows)│  │ (Linux) │                 │
│  │ App+OS  │  │ App+OS  │  │ App+OS  │                 │
│  └────┬────┘  └────┬────┘  └────┬────┘                 │
│       └────────────┼────────────┘                       │
│              ┌─────┴──────┐                             │
│              │ Hypervisor │  (KVM, Xen, VMware ESXi,   │
│              │ (Type 1)   │   Microsoft Hyper-V)        │
│              └─────┬──────┘                             │
│              ┌─────┴──────┐                             │
│              │  Hardware  │                             │
│              └────────────┘                             │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│             TYPE 2 (Hosted) HYPERVISOR                   │
│                                                         │
│  ┌─────────┐  ┌─────────┐                               │
│  │  VM 1   │  │  VM 2   │                               │
│  └────┬────┘  └────┬────┘                               │
│       └──────┬─────┘                                    │
│        ┌─────┴──────┐                                   │
│        │ Hypervisor │  (VirtualBox, VMware Workstation, │
│        │ (Type 2)   │   Parallels, QEMU)                │
│        └─────┬──────┘                                   │
│        ┌─────┴──────┐                                   │
│        │  Host OS   │  (Windows, macOS, Linux)          │
│        └─────┬──────┘                                   │
│        ┌─────┴──────┐                                   │
│        │  Hardware  │                                   │
│        └────────────┘                                   │
└─────────────────────────────────────────────────────────┘
```

**Cloud Provider Hypervisors:**

| Provider | Hypervisor | Notes |
|----------|-----------|-------|
| **AWS** | **Nitro** (based on KVM) | Custom hardware (Nitro Cards) offloads networking, storage, security |
| **GCP** | **KVM** | Heavily modified KVM with custom Titanium security chip |
| **Azure** | **Hyper-V** (modified) | Microsoft's hypervisor, customized for Azure |

**Hardware-Assisted Virtualization:**
- **Intel VT-x / AMD-V**: CPU extensions that allow the hypervisor to run VMs with near-native performance
- **Intel VT-d / AMD-Vi**: I/O virtualization (IOMMU) for direct device assignment (passthrough)
- **Intel EPT / AMD RVI**: Nested page tables for efficient memory virtualization

### 1.3.7 Containers — The Next Evolution

Containers are **not virtual machines**. They share the host kernel but provide **isolated user-space environments** using Linux kernel features.

```
┌──────────────────────────────────────────┐
│              CONTAINERS                  │
│                                          │
│  ┌────────┐ ┌────────┐ ┌────────┐       │
│  │Container│ │Container│ │Container│     │
│  │  App A  │ │  App B  │ │  App C  │     │
│  │  Libs   │ │  Libs   │ │  Libs   │     │
│  └───┬─────┘ └───┬─────┘ └───┬─────┘    │
│      └───────────┼───────────┘           │
│           ┌──────┴───────┐               │
│           │Container     │               │
│           │Runtime       │  (containerd, │
│           │              │   CRI-O)      │
│           └──────┬───────┘               │
│           ┌──────┴───────┐               │
│           │  Host OS     │               │
│           │  (Shared     │               │
│           │   Kernel)    │               │
│           └──────┬───────┘               │
│           ┌──────┴───────┐               │
│           │  Hardware    │               │
│           └──────────────┘               │
└──────────────────────────────────────────┘
```

**Linux Kernel Features Enabling Containers:**

| Feature | Purpose |
|---------|---------|
| **Namespaces** | Isolation: PID, Network, Mount, UTS (hostname), User, IPC, Cgroup |
| **cgroups (Control Groups)** | Resource limits: CPU, memory, I/O, network bandwidth |
| **Union Filesystems** | Layered filesystems (OverlayFS) for efficient image storage |
| **seccomp** | System call filtering (security) |
| **AppArmor / SELinux** | Mandatory Access Control (MAC) for additional security |
| **Capabilities** | Fine-grained root privilege decomposition |

**VM vs Container Comparison:**

| Aspect | Virtual Machine | Container |
|--------|----------------|-----------|
| **Isolation** | Full (separate kernel) | Process-level (shared kernel) |
| **Startup Time** | Minutes | Seconds (or milliseconds) |
| **Size** | GBs (full OS) | MBs (just app + dependencies) |
| **Performance** | Near-native (with hardware virt) | Native (no hypervisor overhead) |
| **Security** | Stronger isolation | Weaker isolation (shared kernel attack surface) |
| **Density** | 10-100 VMs per host | 100-1000+ containers per host |
| **Use Case** | Legacy apps, Windows, strong isolation needs | Microservices, CI/CD, stateless workloads |

---

## 1.4 Data Representation & Number Systems

### Binary, Octal, Decimal, Hexadecimal

| System | Base | Digits | Example | Use Case |
|--------|------|--------|---------|----------|
| **Binary** | 2 | 0, 1 | `11001010` | How computers store everything |
| **Octal** | 8 | 0-7 | `312` | Linux file permissions (`chmod 755`) |
| **Decimal** | 10 | 0-9 | `202` | Human-readable numbers |
| **Hexadecimal** | 16 | 0-9, A-F | `CA` | Memory addresses, MAC addresses, colors, IPv6 |

**Data Size Units:**

| Unit | Bytes | Example |
|------|-------|---------|
| Byte (B) | 1 | A single ASCII character |
| Kilobyte (KB) | 1,000 | A short email |
| Megabyte (MB) | 1,000,000 | A high-res photo |
| Gigabyte (GB) | 10⁹ | A movie |
| Terabyte (TB) | 10¹² | A small database |
| Petabyte (PB) | 10¹⁵ | Large enterprise data warehouse |
| Exabyte (EB) | 10¹⁸ | Global internet traffic per day (approx) |

> [!NOTE]
> **KiB vs KB**: In computing, 1 KiB (kibibyte) = 1,024 bytes (binary), while 1 KB (kilobyte) = 1,000 bytes (decimal). Cloud providers typically use decimal (1 TB = 10¹² bytes), while operating systems often use binary (showing ~931 GiB for a 1 TB drive).

---

# 2. NETWORKING — From Basics to Advanced

> [!IMPORTANT]
> Networking is the **single most important foundational skill** for cloud engineering. Every cloud service communicates over a network. Misunderstanding networking is the #1 cause of cloud deployment failures.

---

## 2.1 BASIC NETWORKING

### 2.1.1 What is a Network?

A **network** is a collection of interconnected devices (nodes) that can communicate and share resources. Networks enable everything from loading a web page to running distributed microservices across continents.

**Network Classifications by Size:**

| Type | Full Name | Scope | Example |
|------|-----------|-------|---------|
| **PAN** | Personal Area Network | ~10m | Bluetooth devices, USB connections |
| **LAN** | Local Area Network | Building/campus | Office network, home Wi-Fi |
| **MAN** | Metropolitan Area Network | City | City-wide fiber network |
| **WAN** | Wide Area Network | Country/Global | The Internet, MPLS networks |
| **SAN** | Storage Area Network | Data center | Fibre Channel or iSCSI storage network |

### 2.1.2 The OSI Model — The Universal Framework

The **Open Systems Interconnection (OSI)** model is a conceptual framework that standardizes network communication into **7 layers**. Every network conversation can be understood through this model.

```
┌────────┬──────────────────┬────────────────────┬───────────────────────┐
│ Layer  │ Name             │ Protocol Data Unit │ Key Protocols         │
├────────┼──────────────────┼────────────────────┼───────────────────────┤
│   7    │ Application      │ Data               │ HTTP, HTTPS, DNS,     │
│        │                  │                    │ FTP, SMTP, SSH, SNMP  │
├────────┼──────────────────┼────────────────────┼───────────────────────┤
│   6    │ Presentation     │ Data               │ SSL/TLS, JPEG, ASCII, │
│        │                  │                    │ encryption, compression│
├────────┼──────────────────┼────────────────────┼───────────────────────┤
│   5    │ Session          │ Data               │ NetBIOS, RPC,         │
│        │                  │                    │ PPTP, session mgmt    │
├────────┼──────────────────┼────────────────────┼───────────────────────┤
│   4    │ Transport        │ Segment/Datagram   │ TCP, UDP, QUIC, SCTP  │
├────────┼──────────────────┼────────────────────┼───────────────────────┤
│   3    │ Network          │ Packet             │ IP (v4/v6), ICMP,     │
│        │                  │                    │ OSPF, BGP, IPSec      │
├────────┼──────────────────┼────────────────────┼───────────────────────┤
│   2    │ Data Link        │ Frame              │ Ethernet, Wi-Fi       │
│        │                  │                    │ (802.11), ARP, VLAN   │
├────────┼──────────────────┼────────────────────┼───────────────────────┤
│   1    │ Physical         │ Bit                │ Cables, fiber optic,  │
│        │                  │                    │ radio waves, hubs     │
└────────┴──────────────────┴────────────────────┴───────────────────────┘
```

**How to Remember the Layers:**
- Top-down: **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing (7→1)
- Bottom-up: **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way (1→7)

**How Data Flows Through the OSI Model (Encapsulation):**

```
Sending Side:                          Receiving Side:
                                       
Application  [Data]                    Application  [Data]
    ↓ add header                           ↑ remove header
Transport    [TCP Hdr][Data]           Transport    [TCP Hdr][Data]
    ↓ add header                           ↑ remove header
Network      [IP Hdr][TCP][Data]       Network      [IP Hdr][TCP][Data]
    ↓ add header+trailer                   ↑ remove header+trailer
Data Link    [Eth Hdr][IP][TCP][Data][FCS]  Data Link  [Eth Hdr][IP][TCP][Data][FCS]
    ↓ convert to signals                   ↑ convert from signals
Physical     101010101010110...        Physical     101010101010110...
                    |                          ↑
                    └──────── Network ─────────┘
```

### 2.1.3 The TCP/IP Model — The Practical Model

While OSI is the theoretical framework, the **TCP/IP model** is what the internet actually uses. It condenses 7 layers into 4 (or 5):

| TCP/IP Layer | OSI Equivalent | Protocols |
|-------------|---------------|-----------|
| **Application** | Application + Presentation + Session | HTTP, DNS, SSH, TLS |
| **Transport** | Transport | TCP, UDP, QUIC |
| **Internet** | Network | IPv4, IPv6, ICMP, IGMP |
| **Network Access (Link)** | Data Link + Physical | Ethernet, Wi-Fi, ARP |

### 2.1.4 Layer 1 — Physical Layer

The physical layer deals with the actual transmission of raw bits over a physical medium.

**Transmission Media:**

| Medium | Speed | Distance | Use Case |
|--------|-------|----------|----------|
| **Cat5e (Copper)** | 1 Gbps | 100m | Office LAN |
| **Cat6/6a (Copper)** | 10 Gbps | 55-100m | Data center ToR |
| **Single-mode Fiber** | 100+ Gbps | 80+ km | Long-haul, WAN, inter-DC |
| **Multi-mode Fiber** | 100 Gbps | 300-550m | Intra-DC |
| **Wi-Fi 6/6E/7** | 1-40 Gbps (theoretical) | ~100m | Wireless LAN |

**Physical Network Devices:**

| Device | OSI Layer | Function |
|--------|-----------|----------|
| **Hub** | Layer 1 | Broadcasts all traffic to all ports (obsolete) |
| **Repeater** | Layer 1 | Regenerates signal to extend range |
| **Modem** | Layer 1 | Modulates/demodulates signals (analog ↔ digital) |

### 2.1.5 Layer 2 — Data Link Layer

Responsible for **node-to-node** data transfer within the same network segment.

**MAC Addresses:**
- **48-bit** hardware address burned into the NIC
- Format: `AA:BB:CC:DD:EE:FF` (6 octets in hexadecimal)
- First 3 octets = **OUI** (Organizationally Unique Identifier) — identifies the manufacturer
- Last 3 octets = Device-specific identifier
- `FF:FF:FF:FF:FF:FF` = Broadcast address (reaches all devices on the LAN)

**Ethernet Frame Structure:**
```
┌──────────┬───────────┬───────────┬──────┬─────────────┬─────┐
│ Preamble │ Dest MAC  │ Src MAC   │ Type │   Payload   │ FCS │
│ (8 bytes)│ (6 bytes) │ (6 bytes) │(2 B) │(46-1500 B)  │(4 B)│
└──────────┴───────────┴───────────┴──────┴─────────────┴─────┘
                                     │
                              0x0800 = IPv4
                              0x0806 = ARP
                              0x86DD = IPv6
```

**Key Layer 2 Devices:**

| Device | Function |
|--------|----------|
| **Switch** | Forwards frames based on MAC address table (CAM table). Each port is a separate collision domain. |
| **Bridge** | Connects two network segments (mostly replaced by switches) |
| **Wireless AP** | Bridge between wired and wireless networks |

**ARP (Address Resolution Protocol):**
- Maps **IP addresses → MAC addresses** on a local network
- Process: "Who has 192.168.1.1? Tell 192.168.1.100" → "192.168.1.1 is at AA:BB:CC:DD:EE:FF"
- ARP table: cached mappings (`arp -a` or `ip neigh show`)
- **ARP spoofing/poisoning** is a common Layer 2 attack

**VLANs (Virtual LANs):**
- Logically segment a physical switch into multiple broadcast domains
- Tagged using **IEEE 802.1Q** (adds 4-byte VLAN tag to Ethernet frame)
- VLAN IDs: 1-4094
- **Trunk ports** carry traffic for multiple VLANs (tagged)
- **Access ports** are assigned to a single VLAN (untagged)
- **Cloud equivalent**: Subnets within a VPC

### 2.1.6 Layer 3 — Network Layer

Responsible for **end-to-end** packet delivery across different networks (routing).

**IPv4 Addressing:**

An IPv4 address is a **32-bit** number, written as 4 octets in decimal (dotted notation):

```
   192  .  168  .    1  .  100
┌────────┬────────┬────────┬────────┐
│11000000│10101000│00000001│01100100│
└────────┴────────┴────────┴────────┘
   8 bits   8 bits   8 bits   8 bits = 32 bits total
```

**Subnet Masks and CIDR:**

A subnet mask determines which part of an IP address is the **network portion** and which is the **host portion**.

```
IP Address:    192.168.1.100    = 11000000.10101000.00000001.01100100
Subnet Mask:   255.255.255.0   = 11111111.11111111.11111111.00000000
                                  ├── Network (24 bits)──┤├─Hosts──┤
CIDR Notation: 192.168.1.0/24

Network Address: 192.168.1.0     (all host bits = 0)
Broadcast:       192.168.1.255   (all host bits = 1)
Usable Hosts:    192.168.1.1 - 192.168.1.254 (254 hosts)
```

**Common CIDR Blocks:**

| CIDR | Subnet Mask | Total IPs | Usable Hosts | Cloud Use |
|------|------------|-----------|--------------|-----------|
| /32 | 255.255.255.255 | 1 | 1 (single host) | Host route, security group rules |
| /28 | 255.255.255.240 | 16 | 14 | Smallest recommended cloud subnet |
| /24 | 255.255.255.0 | 256 | 254 | Standard subnet size |
| /20 | 255.255.240.0 | 4,096 | 4,094 | Large subnet (Kubernetes nodes) |
| /16 | 255.255.0.0 | 65,536 | 65,534 | Default VPC in some cloud providers |
| /8 | 255.0.0.0 | 16,777,216 | 16,777,214 | Class A network |

**Private IP Address Ranges (RFC 1918):**

| Range | CIDR | Class | Typical Use |
|-------|------|-------|-------------|
| 10.0.0.0 – 10.255.255.255 | 10.0.0.0/8 | Class A | Large enterprise, cloud VPCs |
| 172.16.0.0 – 172.31.255.255 | 172.16.0.0/12 | Class B | Medium networks, Docker default |
| 192.168.0.0 – 192.168.255.255 | 192.168.0.0/16 | Class C | Home/small office networks |

> [!TIP]
> **Cloud VPC best practice**: Use `10.x.0.0/16` for VPCs to maximize address space. Avoid `172.16-31.x.x` as it overlaps with Docker's default bridge network (`172.17.0.0/16`).

**Special IP Addresses:**

| Address | Purpose |
|---------|---------|
| `127.0.0.1` | Loopback (localhost) |
| `0.0.0.0` | "Any" address / default route |
| `169.254.x.x` | Link-local (APIPA — no DHCP response) |
| `169.254.169.254` | **Cloud metadata service** (critical for IAM, instance identity) |
| `224.0.0.0/4` | Multicast |
| `255.255.255.255` | Broadcast |

**IPv4 Header:**
```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|Version|  IHL  |    DSCP   |ECN|          Total Length         |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         Identification        |Flags|      Fragment Offset    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  Time to Live |    Protocol   |         Header Checksum       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                       Source Address                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Destination Address                        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options (if IHL > 5)                       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

Key fields:
- **TTL (Time to Live)**: Decremented by 1 at each router. Packet dropped when TTL=0. Prevents routing loops. (`traceroute` works by incrementing TTL from 1)
- **Protocol**: 1=ICMP, 6=TCP, 17=UDP
- **Source/Destination Address**: 32-bit IP addresses

**Routing:**

A **router** is a Layer 3 device that forwards packets between different networks based on a **routing table**.

```bash
# View routing table on Linux
$ ip route show
default via 10.0.0.1 dev eth0              # Default gateway
10.0.0.0/24 dev eth0 proto kernel scope link # Directly connected
10.0.1.0/24 via 10.0.0.254 dev eth0        # Static route
```

**Routing Table Decision Process:**
1. Check for **longest prefix match** (most specific route)
2. If no specific route, use the **default route** (0.0.0.0/0)
3. If no default route, drop packet and send ICMP "Destination Unreachable"

**Types of Routing:**

| Type | Description | Use Case |
|------|-------------|----------|
| **Static** | Manually configured routes | Small networks, specific overrides |
| **Dynamic** | Routes learned automatically via protocols | Enterprise, ISP, cloud backbone |
| **Default** | Catch-all route (0.0.0.0/0) | Points to internet gateway |

**ICMP (Internet Control Message Protocol):**
- Used for network diagnostics and error reporting
- `ping` uses ICMP Echo Request/Reply
- `traceroute` uses ICMP Time Exceeded messages
- ICMP types: Echo (8/0), Destination Unreachable (3), Time Exceeded (11), Redirect (5)

### 2.1.7 Layer 4 — Transport Layer

Provides **end-to-end communication** between applications on different hosts.

**TCP (Transmission Control Protocol):**

- **Connection-oriented**: Requires handshake before data transfer
- **Reliable**: Guarantees delivery, ordering, and error detection
- **Flow control**: Sliding window mechanism
- **Congestion control**: Slow start, congestion avoidance, fast retransmit

**TCP Three-Way Handshake:**
```
Client                    Server
  │                         │
  │─── SYN (seq=x) ───────▶│   1. Client initiates
  │                         │
  │◀── SYN-ACK ────────────│   2. Server acknowledges + initiates
  │    (seq=y, ack=x+1)    │
  │                         │
  │─── ACK (ack=y+1) ─────▶│   3. Client acknowledges
  │                         │
  │◀═══ Data Transfer ═════▶│   Connection established!
  │                         │
  │─── FIN ────────────────▶│   4. Client initiates close
  │◀── ACK ────────────────│   5. Server acknowledges
  │◀── FIN ────────────────│   6. Server initiates close
  │─── ACK ────────────────▶│   7. Client acknowledges
  │                         │
```

**TCP Header (20-60 bytes):**

| Field | Size | Purpose |
|-------|------|---------|
| Source Port | 16 bits | Sender's port (0-65535) |
| Destination Port | 16 bits | Receiver's port |
| Sequence Number | 32 bits | Byte position in stream |
| Acknowledgment Number | 32 bits | Next expected byte |
| Flags | 6 bits | SYN, ACK, FIN, RST, PSH, URG |
| Window Size | 16 bits | Flow control (receive buffer) |
| Checksum | 16 bits | Error detection |

**UDP (User Datagram Protocol):**

- **Connectionless**: No handshake
- **Unreliable**: No guaranteed delivery or ordering
- **Fast**: Minimal overhead (8-byte header)
- **Use cases**: DNS queries, video streaming, gaming, VoIP, DHCP

**TCP vs UDP:**

| Feature | TCP | UDP |
|---------|-----|-----|
| Connection | Connection-oriented | Connectionless |
| Reliability | Guaranteed delivery | Best-effort |
| Ordering | In-order delivery | No ordering |
| Speed | Slower (overhead) | Faster (minimal overhead) |
| Header Size | 20-60 bytes | 8 bytes |
| Use Cases | HTTP, SSH, databases, email | DNS, streaming, gaming, QUIC |

**QUIC Protocol:**
- Built on UDP, provides TCP-like reliability with lower latency
- Built-in TLS 1.3 encryption
- Multiplexed streams without head-of-line blocking
- Used by HTTP/3
- Connection migration (survives IP address changes)

**Common Port Numbers:**

| Port | Protocol | Service |
|------|----------|---------|
| 20/21 | TCP | FTP (data/control) |
| 22 | TCP | SSH |
| 23 | TCP | Telnet (insecure — never use!) |
| 25 | TCP | SMTP (email sending) |
| 53 | TCP/UDP | DNS |
| 67/68 | UDP | DHCP (server/client) |
| 80 | TCP | HTTP |
| 110 | TCP | POP3 |
| 143 | TCP | IMAP |
| 443 | TCP/UDP | HTTPS (TCP) / HTTP/3 (QUIC/UDP) |
| 465/587 | TCP | SMTP with TLS |
| 993 | TCP | IMAPS |
| 995 | TCP | POP3S |
| 3306 | TCP | MySQL |
| 3389 | TCP/UDP | RDP (Remote Desktop) |
| 5432 | TCP | PostgreSQL |
| 6379 | TCP | Redis |
| 8080 | TCP | HTTP alternative |
| 8443 | TCP | HTTPS alternative |
| 27017 | TCP | MongoDB |

> [!TIP]
> Ports 0-1023 are **well-known ports** (require root to bind). Ports 1024-49151 are **registered ports**. Ports 49152-65535 are **ephemeral ports** (used for outgoing connections).

### 2.1.8 Layer 7 — Application Layer Protocols

**DNS (Domain Name System) — The Internet's Phone Book:**

DNS translates human-readable domain names to IP addresses.

```
User types: www.example.com

Browser  →  Local DNS Cache  →  Recursive Resolver  →  Root DNS (.com)
                                         ↓
                                   TLD Server (.com)
                                         ↓
                               Authoritative DNS (example.com)
                                         ↓
                                   Returns: 93.184.216.34
```

**DNS Record Types:**

| Record | Purpose | Example |
|--------|---------|---------|
| **A** | Domain → IPv4 address | `example.com → 93.184.216.34` |
| **AAAA** | Domain → IPv6 address | `example.com → 2606:2800:220:1:...` |
| **CNAME** | Alias to another domain | `www.example.com → example.com` |
| **MX** | Mail server for domain | `example.com → mail.example.com (priority 10)` |
| **NS** | Authoritative name servers | `example.com → ns1.example.com` |
| **TXT** | Arbitrary text (SPF, DKIM, verification) | `"v=spf1 include:_spf.google.com ~all"` |
| **SRV** | Service location (port + host) | `_http._tcp.example.com → 80 web.example.com` |
| **PTR** | Reverse DNS (IP → domain) | `34.216.184.93 → example.com` |
| **SOA** | Start of Authority (zone metadata) | Serial number, refresh interval, TTL |
| **CAA** | Certificate Authority Authorization | Which CAs can issue certs for this domain |

**DNS in Cloud:**
- **AWS**: Route 53
- **GCP**: Cloud DNS
- **Azure**: Azure DNS
- All support **alias/ANAME records** pointing to load balancers without fixed IPs

**HTTP/HTTPS:**

**HTTP Methods:**

| Method | Purpose | Idempotent | Safe |
|--------|---------|------------|------|
| **GET** | Retrieve resource | Yes | Yes |
| **POST** | Create resource / submit data | No | No |
| **PUT** | Replace resource entirely | Yes | No |
| **PATCH** | Partial update | No | No |
| **DELETE** | Remove resource | Yes | No |
| **HEAD** | GET without body (headers only) | Yes | Yes |
| **OPTIONS** | Discover allowed methods (CORS preflight) | Yes | Yes |

**HTTP Status Codes:**

| Range | Category | Common Codes |
|-------|----------|-------------|
| **1xx** | Informational | 100 Continue, 101 Switching Protocols |
| **2xx** | Success | 200 OK, 201 Created, 204 No Content |
| **3xx** | Redirection | 301 Moved Permanently, 302 Found, 304 Not Modified |
| **4xx** | Client Error | 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 429 Too Many Requests |
| **5xx** | Server Error | 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable, 504 Gateway Timeout |

**HTTP Versions:**

| Version | Year | Key Feature |
|---------|------|-------------|
| HTTP/1.0 | 1996 | One request per connection |
| HTTP/1.1 | 1997 | Keep-alive, pipelining, chunked transfer |
| HTTP/2 | 2015 | Multiplexing, header compression, server push, binary protocol |
| HTTP/3 | 2022 | QUIC (UDP-based), zero-RTT connection, connection migration |

**DHCP (Dynamic Host Configuration Protocol):**

Automatically assigns IP addresses and network configuration to devices.

```
Client                    DHCP Server
  │                          │
  │── DISCOVER (broadcast) ─▶│  "I need an IP!"
  │◀── OFFER ────────────────│  "How about 192.168.1.50?"
  │── REQUEST ──────────────▶│  "Yes, I'll take it!"
  │◀── ACKNOWLEDGE ──────────│  "It's yours for 24 hours"
  │                          │
```

DHCP provides: IP address, subnet mask, default gateway, DNS servers, lease duration.

**NAT (Network Address Translation):**

Translates private IP addresses to public IP addresses, enabling multiple devices to share a single public IP.

```
Private Network              NAT Router              Internet
192.168.1.10 ─┐                                    
192.168.1.11 ─┤──▶ [NAT: translate src IP] ──▶  203.0.113.5
192.168.1.12 ─┘    to public IP + unique port
```

**NAT Types:**

| Type | Description | Use |
|------|-------------|-----|
| **SNAT** (Source NAT) | Changes source IP (private → public) | Outbound internet access |
| **DNAT** (Destination NAT) | Changes destination IP (public → private) | Port forwarding, load balancing |
| **PAT** (Port Address Translation) | Many-to-one NAT using different ports | Most common (home routers) |
| **1:1 NAT** | Maps one private IP to one public IP | Elastic IPs in cloud |

**NAT in Cloud:**
- **AWS**: NAT Gateway, Internet Gateway
- **GCP**: Cloud NAT
- **Azure**: NAT Gateway
- All provide managed, highly available NAT for VPC/VNet outbound traffic

---

## 2.2 INTERMEDIATE NETWORKING

### 2.2.1 Subnetting — Mastery Guide

Subnetting is the art of dividing a network into smaller, manageable sub-networks.

**Subnetting Example — Step by Step:**

Given: `10.0.0.0/16`, create 4 subnets.

1. Original: `/16` = 16 bits for network → `10.0.0.0/16` (65,536 IPs)
2. Need 4 subnets → need 2 extra bits (2² = 4)
3. New prefix: `/16 + 2 = /18`
4. Each subnet: 2^(32-18) = 2^14 = 16,384 IPs

| Subnet | Range | CIDR |
|--------|-------|------|
| Subnet 1 | 10.0.0.0 – 10.0.63.255 | 10.0.0.0/18 |
| Subnet 2 | 10.0.64.0 – 10.0.127.255 | 10.0.64.0/18 |
| Subnet 3 | 10.0.128.0 – 10.0.191.255 | 10.0.128.0/18 |
| Subnet 4 | 10.0.192.0 – 10.0.255.255 | 10.0.192.0/18 |

**Cloud Subnetting Best Practices:**

| Rule | Rationale |
|------|-----------|
| Use `/16` for VPCs | Maximum flexibility for subnet allocation |
| Use `/24` for most subnets | 254 usable IPs, simple to manage |
| Use `/20` for Kubernetes subnets | Need many pod IPs (4,094 per subnet) |
| Reserve IPs per cloud provider rules | AWS reserves 5 per subnet, GCP reserves 4, Azure reserves 5 |
| Don't overlap CIDR blocks | Prevents VPC peering and VPN connectivity |
| Plan for multi-region / multi-account | Assign non-overlapping ranges per region/account |

**Example Cloud VPC Design:**
```
VPC: 10.0.0.0/16 (65,536 IPs)
│
├── AZ-a Public Subnet:   10.0.0.0/24   (251 usable) — Load balancers, NAT GW
├── AZ-a Private Subnet:  10.0.10.0/24  (251 usable) — Application servers
├── AZ-a Data Subnet:     10.0.20.0/24  (251 usable) — Databases, caches
│
├── AZ-b Public Subnet:   10.0.1.0/24   (251 usable)
├── AZ-b Private Subnet:  10.0.11.0/24  (251 usable)
├── AZ-b Data Subnet:     10.0.21.0/24  (251 usable)
│
├── AZ-c Public Subnet:   10.0.2.0/24   (251 usable)
├── AZ-c Private Subnet:  10.0.12.0/24  (251 usable)
├── AZ-c Data Subnet:     10.0.22.0/24  (251 usable)
│
└── Reserved:             10.0.100.0/22 (1,022 usable) — Kubernetes pod CIDR
```

### 2.2.2 IPv6 — The Future (and Present)

IPv4 has ~4.3 billion addresses (2³²). IPv6 has ~340 undecillion (2¹²⁸).

**IPv6 Address Format:**
```
Full:       2001:0db8:85a3:0000:0000:8a2e:0370:7334
Shortened:  2001:db8:85a3::8a2e:370:7334
            (leading zeros removed, consecutive zero groups replaced with ::)

128 bits = 8 groups of 4 hex digits (16 bits each)
```

**Key IPv6 Addresses:**

| Address | Purpose |
|---------|---------|
| `::1` | Loopback (equivalent to 127.0.0.1) |
| `::` | Unspecified (equivalent to 0.0.0.0) |
| `fe80::/10` | Link-local (auto-configured, non-routable) |
| `fc00::/7` | Unique Local Address (ULA — like RFC 1918) |
| `2000::/3` | Global Unicast (public, routable) |
| `ff00::/8` | Multicast |

**IPv6 Key Differences from IPv4:**
- No NAT needed (every device gets a public address)
- No broadcast (replaced by multicast)
- No ARP (replaced by NDP — Neighbor Discovery Protocol)
- IPSec is built-in (optional but native)
- Auto-configuration via SLAAC (Stateless Address Autoconfiguration)
- Simplified header (no checksum, no fragmentation by routers)

**IPv6 in Cloud:**
- All three major cloud providers support **dual-stack** (IPv4 + IPv6) VPCs
- Many cloud services now support IPv6-only deployments
- IPv6 is required for reaching the growing number of IPv6-only clients

### 2.2.3 Firewalls and Network Security

**Firewall Types:**

| Type | Layer | How It Works |
|------|-------|-------------|
| **Packet Filter** | L3-L4 | Examines IP/port headers, allows/denies based on rules |
| **Stateful Firewall** | L3-L4 | Tracks connection state (new, established, related) |
| **Application Firewall (WAF)** | L7 | Inspects HTTP content (SQL injection, XSS, etc.) |
| **Next-Gen Firewall (NGFW)** | L3-L7 | Deep packet inspection, IDS/IPS, application awareness |

**Cloud Firewall Equivalents:**

| Concept | AWS | GCP | Azure |
|---------|-----|-----|-------|
| Instance-level firewall | Security Groups (stateful) | Firewall Rules (applied via tags/SA) | NSG (Network Security Group) |
| Subnet-level firewall | NACLs (stateless) | VPC Firewall Rules (with target tags) | NSG (can attach to subnets) |
| WAF | AWS WAF | Cloud Armor | Azure WAF |
| DDoS Protection | AWS Shield | Cloud Armor (DDoS) | Azure DDoS Protection |

**iptables / nftables (Linux Firewall):**

```bash
# iptables chains: INPUT, OUTPUT, FORWARD
# Default policy: ACCEPT or DROP

# Allow SSH
iptables -A INPUT -p tcp --dport 22 -j ACCEPT

# Allow established connections
iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT

# Drop all other inbound
iptables -A INPUT -j DROP

# Allow outbound
iptables -A OUTPUT -j ACCEPT

# View rules
iptables -L -n -v

# Save rules (varies by distro)
iptables-save > /etc/iptables/rules.v4
```

> [!NOTE]
> Modern Linux distros are migrating from `iptables` to `nftables`. Kubernetes still uses iptables extensively (or eBPF with Cilium).

### 2.2.4 Load Balancing

Load balancers distribute traffic across multiple servers to ensure high availability and performance.

**Load Balancing Algorithms:**

| Algorithm | How It Works | Best For |
|-----------|-------------|----------|
| **Round Robin** | Each server gets requests in turn | Equal-capacity servers |
| **Weighted Round Robin** | Servers get proportional share based on weight | Heterogeneous servers |
| **Least Connections** | Routes to server with fewest active connections | Varying request duration |
| **IP Hash** | Client IP determines server (consistent hashing) | Session affinity |
| **Least Response Time** | Routes to fastest responding server | Performance-sensitive apps |
| **Random** | Random server selection | Simple, surprisingly effective |

**Types of Load Balancers:**

| Type | OSI Layer | Routes Based On | Examples |
|------|-----------|-----------------|---------|
| **L4 (Network/Transport)** | Layer 4 | IP + Port (TCP/UDP) | AWS NLB, GCP TCP/UDP LB, Azure LB |
| **L7 (Application)** | Layer 7 | URL path, headers, cookies, hostname | AWS ALB, GCP HTTP(S) LB, Azure App GW |
| **DNS-based** | DNS | Geographic location, latency | AWS Route 53, GCP Cloud DNS, Azure Traffic Manager |
| **Global** | Anycast/L7 | Nearest PoP, then L7 routing | GCP Global LB, AWS CloudFront, Azure Front Door |

**Health Checks:**
- Load balancers continuously check backend health
- **TCP health check**: Can I open a connection to port 80?
- **HTTP health check**: Does `/health` return 200 OK?
- **gRPC health check**: Does the gRPC health service respond?
- Unhealthy backends are removed from rotation automatically

### 2.2.5 Proxy Servers

**Forward Proxy:**
- Sits between **clients** and the internet
- Clients send requests to the proxy, proxy fetches from the internet
- Uses: Caching, content filtering, anonymity, access control
- Example: Corporate proxy server, Squid

**Reverse Proxy:**
- Sits between the **internet** and backend servers
- Clients think they're talking to the proxy, but it forwards to backends
- Uses: Load balancing, SSL termination, caching, security, compression
- Examples: **NGINX**, **HAProxy**, **Envoy**, **Traefik**, **Caddy**

```
Forward Proxy:                    Reverse Proxy:
                                  
Client ──▶ [Proxy] ──▶ Internet  Internet ──▶ [Reverse Proxy] ──▶ Backend Servers
Client ──▶ [Proxy] ──▶ Internet                                ──▶ Backend Servers
                                                                ──▶ Backend Servers
```

### 2.2.6 TLS/SSL — Encryption in Transit

**TLS (Transport Layer Security)** encrypts data between client and server. **SSL is deprecated** — always say TLS.

**TLS 1.3 Handshake (1-RTT):**
```
Client                          Server
  │                               │
  │── ClientHello ───────────────▶│  (supported cipher suites, key share)
  │                               │
  │◀── ServerHello ──────────────│  (chosen cipher, key share, certificate,
  │    + Certificate              │   finished)
  │    + Finished                 │
  │                               │
  │── Finished ─────────────────▶│  
  │                               │
  │◀═══ Encrypted Data ═════════▶│  (1 round trip to start encryption!)
```

**Certificate Chain of Trust:**
```
Root CA (e.g., DigiCert, Let's Encrypt)
    └── Intermediate CA
            └── Server Certificate (your domain)
```

**Key TLS Concepts:**

| Concept | Description |
|---------|-------------|
| **Certificate (X.509)** | Contains public key + domain + CA signature |
| **Private Key** | Secret key for decryption (NEVER share!) |
| **CA (Certificate Authority)** | Trusted third party that signs certificates |
| **Let's Encrypt** | Free, automated CA (ACME protocol) |
| **SNI** | Server Name Indication — allows multiple TLS certs on one IP |
| **mTLS** | Mutual TLS — both client and server present certificates |
| **Certificate Pinning** | Client validates specific cert, not just chain |

**TLS in Cloud:**
- **AWS**: ACM (AWS Certificate Manager) — free public certificates
- **GCP**: Google-managed SSL certificates
- **Azure**: Azure App Service Managed Certificates
- All integrate with their load balancers for SSL termination

---

## 2.3 ADVANCED NETWORKING

### 2.3.1 Dynamic Routing Protocols

**Interior Gateway Protocols (IGP) — Within an Autonomous System:**

| Protocol | Type | Metric | Use Case |
|----------|------|--------|----------|
| **OSPF** (Open Shortest Path First) | Link-state | Cost (bandwidth) | Enterprise, data center, cloud backbone |
| **IS-IS** (Intermediate System to IS) | Link-state | Cost | ISP backbones, large DCs |
| **EIGRP** (Cisco proprietary) | Advanced distance-vector | Composite (bandwidth, delay) | Cisco environments |
| **RIP** (Routing Information Protocol) | Distance-vector | Hop count (max 15) | Legacy, small networks (don't use) |

**Exterior Gateway Protocol (EGP) — Between Autonomous Systems:**

| Protocol | Use |
|----------|-----|
| **BGP** (Border Gateway Protocol) | **The routing protocol of the Internet.** Every ISP, cloud provider, and large enterprise uses BGP. |

**BGP Deep Dive:**
- **AS (Autonomous System)**: A network under a single administrative domain, identified by an ASN (Autonomous System Number)
- BGP routers exchange **routes** (network prefixes + attributes)
- Uses **TCP port 179** for reliable communication between peers
- **eBGP**: Between different ASes (internet routing)
- **iBGP**: Within the same AS (internal distribution)
- Path selection based on: AS path length, local preference, MED, origin type, etc.

**BGP in Cloud:**
- **AWS**: Direct Connect uses BGP for route exchange with on-premises
- **GCP**: Cloud Router runs BGP for Cloud VPN and Interconnect
- **Azure**: ExpressRoute uses BGP for hybrid connectivity

### 2.3.2 Software-Defined Networking (SDN)

SDN separates the **control plane** (decision-making) from the **data plane** (packet forwarding).

```
┌────────────────────────────────┐
│       SDN Controller           │  Control Plane
│  (centralized brain)           │  (OpenFlow, gRPC, REST API)
└───────┬────────┬───────┬───────┘
        │        │       │
   ┌────┴──┐ ┌───┴──┐ ┌──┴───┐
   │Switch │ │Switch│ │Switch│    Data Plane
   │  1    │ │  2   │ │  3   │    (forwards packets per controller rules)
   └───────┘ └──────┘ └──────┘
```

**SDN in Cloud:**
- **Every cloud VPC is SDN**. There are no physical switches per customer.
- GCP's **Andromeda** is their SDN for VPC networking
- AWS's **Nitro** handles SDN via Nitro cards
- Azure uses **Virtual Filtering Platform (VFP)** on SmartNICs

### 2.3.3 VPN (Virtual Private Network)

Creates encrypted tunnels over public networks.

**VPN Types:**

| Type | Use Case | Protocol |
|------|----------|----------|
| **Site-to-Site VPN** | Connect on-prem DC to cloud VPC | IPSec (IKEv2) |
| **Client VPN** | Remote user access to private network | OpenVPN, WireGuard, IPSec |
| **Point-to-Point** | Direct link between two specific hosts | WireGuard, SSH tunnel |

**IPSec Components:**

| Component | Purpose |
|-----------|---------|
| **IKE (Internet Key Exchange)** | Negotiates encryption keys (IKEv2 preferred) |
| **ESP (Encapsulating Security Payload)** | Encrypts and authenticates packet data |
| **AH (Authentication Header)** | Authenticates only (no encryption, rarely used) |
| **SA (Security Association)** | Defines encryption algorithm, keys, lifetime |

**VPN in Cloud:**

| Feature | AWS | GCP | Azure |
|---------|-----|-----|-------|
| Managed VPN | Site-to-Site VPN | Cloud VPN (Classic/HA) | VPN Gateway |
| Client VPN | Client VPN | IAP Tunneling / BeyondCorp | Point-to-Site VPN |
| HA VPN | 2 tunnels per connection | HA VPN (99.99% SLA) | Active-Active VPN |

### 2.3.4 Direct/Dedicated Connectivity

For production workloads, VPN over the internet may not provide sufficient bandwidth or reliability. Direct connections bypass the internet entirely.

| Feature | AWS | GCP | Azure |
|---------|-----|-----|-------|
| Dedicated Connection | Direct Connect (1/10/100 Gbps) | Dedicated Interconnect (10/100 Gbps) | ExpressRoute (50 Mbps – 100 Gbps) |
| Partner Connection | Direct Connect via partners | Partner Interconnect (50 Mbps – 50 Gbps) | ExpressRoute via partners |
| Cross-Cloud Connect | — | Cross-Cloud Interconnect (to AWS, Azure, Oracle) | — |

### 2.3.5 Service Mesh and Modern Networking

A **service mesh** provides networking capabilities for microservice-to-microservice communication.

**What a Service Mesh Provides:**
- **Traffic management**: Routing rules, retries, timeouts, circuit breaking
- **Security**: mTLS encryption between services, authorization policies
- **Observability**: Distributed tracing, metrics, access logs
- **Resiliency**: Load balancing, health checks, fault injection

**Popular Service Meshes:**

| Mesh | Data Plane Proxy | Control Plane | Notes |
|------|-----------------|--------------|-------|
| **Istio** | Envoy | istiod | Most feature-rich, complex |
| **Linkerd** | linkerd2-proxy (Rust) | linkerd-control-plane | Simpler, faster, CNCF graduated |
| **Consul Connect** | Envoy or built-in | Consul server | HashiCorp, works outside K8s too |
| **AWS App Mesh** | Envoy | AWS managed | AWS-native |
| **GCP Traffic Director** | Envoy | GCP managed | GCP-native service mesh |
| **Anthos Service Mesh** | Envoy (Istio-based) | GCP managed | GKE-native |

### 2.3.6 Content Delivery Networks (CDN)

CDNs cache content at **Points of Presence (PoPs)** around the world, reducing latency for end users.

**How CDN Works:**
```
User in Tokyo                    Origin Server in US-East
     │                                    │
     │── Request ──▶ [CDN PoP Tokyo] ──▶──│ (first request: cache miss)
     │◀── Response ──│ (cached for TTL)   │
     │               │                    │
     │── Request ──▶ [CDN PoP Tokyo]      │
     │◀── Response ──│ (cache HIT — served from edge, ~5ms vs ~200ms!)
```

**CDN Providers:**

| Cloud CDN | Provider |
|-----------|----------|
| AWS CloudFront | 600+ PoPs globally |
| GCP Cloud CDN | Uses Google's global edge network |
| Azure CDN / Front Door | Microsoft's global network |
| **Third-party**: Cloudflare, Akamai, Fastly | Often used alongside cloud CDNs |

### 2.3.7 Network Troubleshooting Methodology

When something's not working, follow this systematic approach:

```
1. Layer 1 (Physical)
   └── Is the cable connected? Is the link light on?
   └── ip link show (is interface UP?)

2. Layer 2 (Data Link)
   └── arp -a / ip neigh show (can I see neighbors?)
   └── Check VLAN configuration

3. Layer 3 (Network)
   └── ip addr show (do I have an IP?)
   └── ping gateway (can I reach my gateway?)
   └── ping external IP (can I route to internet?)
   └── traceroute (where does the path break?)
   └── ip route show (is my routing table correct?)

4. Layer 4 (Transport)
   └── ss -tulnp (is the service listening on the right port?)
   └── telnet/nc host port (can I establish a TCP connection?)
   └── Check firewall rules (iptables -L, security groups, NACLs)

5. Layer 7 (Application)
   └── curl -v http://host (does the application respond?)
   └── dig domain (does DNS resolve correctly?)
   └── Check application logs
   └── openssl s_client (TLS certificate issues?)
```

**Essential Troubleshooting Tools:**

| Tool | Purpose | Example |
|------|---------|---------|
| `ping` | Test reachability (ICMP) | `ping -c 4 8.8.8.8` |
| `traceroute`/`mtr` | Trace network path | `mtr --report google.com` |
| `dig`/`nslookup` | DNS queries | `dig +short example.com A` |
| `curl` | HTTP requests | `curl -vvv https://api.example.com/health` |
| `ss`/`netstat` | Socket/connection info | `ss -tulnp` (listening ports) |
| `tcpdump` | Packet capture | `tcpdump -i eth0 -nn port 443 -w capture.pcap` |
| `Wireshark` | GUI packet analyzer | Analyze `.pcap` files graphically |
| `nmap` | Port scanning | `nmap -sV -p 1-1000 target` |
| `iperf3` | Bandwidth testing | `iperf3 -c server -t 30` |
| `openssl` | TLS debugging | `openssl s_client -connect host:443` |
| `ip` | Interface/route management | `ip addr`, `ip route`, `ip link` |

---

# PHASE 2: CLOUD & IT INFRASTRUCTURE

---

# 3. IT Infrastructure Core Concepts

## 3.1 Data Center Architecture

### Physical Infrastructure

```
┌─────────────────────────────────────────────────────────────┐
│                     DATA CENTER                              │
│                                                             │
│  ┌─── Row ─────────────────────────────────────────────┐    │
│  │  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐     │    │
│  │  │ Rack │ │ Rack │ │ Rack │ │ Rack │ │ Rack │     │    │
│  │  │  1   │ │  2   │ │  3   │ │  4   │ │  5   │     │    │
│  │  │ 42U  │ │ 42U  │ │ 42U  │ │ 42U  │ │ 42U  │     │    │
│  │  │      │ │      │ │      │ │      │ │      │     │    │
│  │  │ TOR  │ │ TOR  │ │ TOR  │ │ TOR  │ │ TOR  │     │    │
│  │  │Switch│ │Switch│ │Switch│ │Switch│ │Switch│     │    │
│  │  └──┬───┘ └──┬───┘ └──┬───┘ └──┬───┘ └──┬───┘     │    │
│  │     └────────┼────────┼────────┼────────┘          │    │
│  │              └────────┼────────┘                    │    │
│  └──────────────────┬────┘                             │    │
│                     │                                   │    │
│              ┌──────┴──────┐                            │    │
│              │Aggregation/ │                            │    │
│              │ Leaf Switch │                            │    │
│              └──────┬──────┘                            │    │
│                     │                                   │    │
│              ┌──────┴──────┐                            │    │
│              │ Spine/Core  │                            │    │
│              │   Switch    │                            │    │
│              └──────┬──────┘                            │    │
│                     │                                   │    │
│              ┌──────┴──────┐                            │    │
│              │  Border     │──── Internet/WAN           │    │
│              │  Router     │                            │    │
│              └─────────────┘                            │    │
└─────────────────────────────────────────────────────────────┘
```

**Clos/Spine-Leaf Topology:**
Modern data centers use a **Spine-Leaf** (Clos) network topology:
- **Leaf switches**: Every server connects to a leaf (Top-of-Rack) switch
- **Spine switches**: Every leaf connects to every spine
- Benefits: Equal bandwidth between any two servers, predictable latency, easy horizontal scaling

### Data Center Tiers (Uptime Institute)

| Tier | Uptime | Downtime/Year | Redundancy | Example |
|------|--------|---------------|------------|---------|
| **Tier I** | 99.671% | 28.8 hours | No redundancy | Small business |
| **Tier II** | 99.741% | 22 hours | Partial redundancy | Medium business |
| **Tier III** | 99.982% | 1.6 hours | N+1 redundancy, concurrently maintainable | Enterprise, most cloud DCs |
| **Tier IV** | 99.995% | 26 minutes | 2N redundancy, fault tolerant | Financial, government |

### Cloud Provider Global Infrastructure

**AWS:**
- **Regions**: 34+ geographic areas (e.g., us-east-1, eu-west-1, ap-south-1)
- **Availability Zones (AZs)**: 2-6 per region, each is one or more data centers
- **Local Zones**: Extensions of regions for ultra-low latency
- **Edge Locations**: 600+ CDN PoPs for CloudFront
- **Wavelength Zones**: Inside telecom provider 5G networks

**GCP:**
- **Regions**: 40+ (e.g., us-central1, europe-west1, asia-south1)
- **Zones**: 3+ per region (e.g., us-central1-a, us-central1-b, us-central1-c)
- **Edge PoPs**: 187+ for Cloud CDN and interconnects
- **Multi-Region**: Automatic data replication across multiple regions (e.g., US multi-region for GCS)

**Azure:**
- **Regions**: 60+ (e.g., East US, West Europe, Central India)
- **Availability Zones**: 3 per region (where available)
- **Edge Zones**: For low-latency scenarios
- **Paired Regions**: Each region has a "pair" for disaster recovery (e.g., East US ↔ West US)

## 3.2 High Availability, Fault Tolerance & Disaster Recovery

**Availability = Uptime / (Uptime + Downtime)**

| Availability | "Nines" | Downtime/Year | Downtime/Month |
|-------------|---------|---------------|----------------|
| 99% | Two nines | 3.65 days | 7.31 hours |
| 99.9% | Three nines | 8.77 hours | 43.83 minutes |
| 99.95% | Three and a half | 4.38 hours | 21.92 minutes |
| 99.99% | Four nines | 52.60 minutes | 4.38 minutes |
| 99.999% | Five nines | 5.26 minutes | 26.30 seconds |
| 99.9999% | Six nines | 31.56 seconds | 2.63 seconds |

**Key Concepts:**

| Concept | Definition |
|---------|------------|
| **HA (High Availability)** | System remains accessible during component failures |
| **FT (Fault Tolerance)** | System continues operating correctly despite faults |
| **DR (Disaster Recovery)** | Process of restoring systems after a catastrophic failure |
| **RPO (Recovery Point Objective)** | Maximum acceptable data loss (measured in time) |
| **RTO (Recovery Time Objective)** | Maximum acceptable downtime |
| **MTTR (Mean Time to Recovery)** | Average time to restore service |
| **MTBF (Mean Time Between Failures)** | Average time between system failures |
| **SLA (Service Level Agreement)** | Contractual uptime guarantee |
| **SLO (Service Level Objective)** | Target uptime (usually stricter than SLA) |
| **SLI (Service Level Indicator)** | Actual measured metric (latency, error rate, availability) |

**DR Strategies (by RTO, from longest to shortest):**

| Strategy | RTO | Cost | Description |
|----------|-----|------|-------------|
| **Backup & Restore** | Hours-Days | $ | Backup data to another region, restore when needed |
| **Pilot Light** | 10s of minutes | $$ | Core systems always running minimally in DR region |
| **Warm Standby** | Minutes | $$$ | Scaled-down copy of production always running |
| **Multi-Site Active-Active** | Near-zero | $$$$ | Full capacity in multiple regions simultaneously |

## 3.3 Identity & Access Management (IAM) — Cross-Cloud Concepts

**Core IAM Concepts (Universal):**

| Concept | Description |
|---------|-------------|
| **Authentication (AuthN)** | "Who are you?" — Proving identity (password, MFA, certificate) |
| **Authorization (AuthZ)** | "What can you do?" — Permissions to perform actions |
| **Principal** | Entity that can authenticate (user, service account, role) |
| **Policy** | Document defining permissions (allow/deny actions on resources) |
| **Role** | Collection of permissions that can be assumed/assigned |
| **MFA** | Multi-Factor Authentication — something you know + something you have |
| **Least Privilege** | Grant only the minimum permissions required |
| **Federation** | Trusting external identity providers (SAML, OIDC) |

**IAM Across Cloud Providers:**

| Concept | AWS | GCP | Azure |
|---------|-----|-----|-------|
| Root Account | Root user (email + password) | Organization (domain) | Global Admin |
| Users | IAM Users | Cloud Identity / Workspace users | Entra ID (Azure AD) users |
| Groups | IAM Groups | Google Groups | Entra ID Groups |
| Service Identity | IAM Roles (assumed by services) | Service Accounts | Managed Identities |
| Policy Model | Identity-based + Resource-based JSON policies | Role bindings (IAM roles on resources) | RBAC (role assignments on scopes) |
| Org Structure | Organizations → OUs → Accounts | Organization → Folders → Projects | Management Groups → Subscriptions → Resource Groups |
| SSO | AWS IAM Identity Center | Google Workspace / Cloud Identity | Entra ID (Azure AD) |
| Permission Boundaries | Permission Boundaries, SCPs | Organization Policies, IAM Conditions | Azure Policy, Blueprints |

---

# 4. Amazon Web Services (AWS) — Comprehensive Guide

## 4.1 AWS Account & Organization Structure

```
┌────────────────────────────────────────────────┐
│              AWS Organization                   │
│  (Management/Payer Account)                     │
│                                                │
│  ┌──── Organization Units (OUs) ─────────────┐ │
│  │                                            │ │
│  │  ┌── Security OU ───┐  ┌── Prod OU ─────┐ │ │
│  │  │ Log Archive Acct │  │ Prod Acct 1    │ │ │
│  │  │ Security Acct    │  │ Prod Acct 2    │ │ │
│  │  └──────────────────┘  └────────────────┘ │ │
│  │                                            │ │
│  │  ┌── Dev OU ────────┐  ┌── Sandbox OU ──┐ │ │
│  │  │ Dev Acct 1       │  │ Individual     │ │ │
│  │  │ Dev Acct 2       │  │ sandbox accts  │ │ │
│  │  └──────────────────┘  └────────────────┘ │ │
│  └────────────────────────────────────────────┘ │
└────────────────────────────────────────────────┘
```

**Best Practice: Multi-Account Strategy** (AWS Control Tower)
- Separate accounts per environment (dev, staging, prod)
- Dedicated security and logging accounts
- **SCPs (Service Control Policies)** to enforce guardrails across the org

## 4.2 AWS Core Services — Compute

### EC2 (Elastic Compute Cloud)

**Instance Naming Convention:**
```
m5.xlarge
│ │  │
│ │  └── Size: nano, micro, small, medium, large, xlarge, 2xlarge...
│ └──── Generation: 5th generation
└───── Family: m = General Purpose
```

**Instance Families:**

| Family | Purpose | Example Types | Use Case |
|--------|---------|---------------|----------|
| **M** (General) | Balanced CPU/Memory | m7g, m7i, m7a | Web servers, app servers, small DBs |
| **C** (Compute) | High CPU-to-memory ratio | c7g, c7i, c7a | Batch processing, HPC, gaming, ML inference |
| **R** (Memory) | High memory-to-CPU ratio | r7g, r7i, r7a | In-memory DBs (Redis, Memcached), SAP HANA |
| **T** (Burstable) | Burstable CPU (credits) | t4g, t3 | Dev/test, micro-services, low-traffic sites |
| **I** (Storage) | High local NVMe storage | i4i, i3en | NoSQL DBs (Cassandra), data warehousing |
| **P/G** (GPU) | GPU compute | p5, g6 | ML training, rendering, video encoding |
| **Inf/Trn** (ML) | AWS custom ML chips | inf2, trn1 | ML inference / training |
| **HPC** | High Performance Compute | hpc7g | Tightly coupled HPC workloads |

**Suffixes:**
- `g` = AWS Graviton (ARM) — 20-40% better price-performance
- `a` = AMD EPYC — cheaper than Intel
- `i` = Intel Xeon
- `d` = Local NVMe storage
- `n` = Enhanced networking
- `z` = High frequency (single-thread performance)

**EC2 Purchasing Options:**

| Option | Discount | Commitment | Best For |
|--------|----------|------------|----------|
| **On-Demand** | 0% (baseline) | None | Variable workloads, testing |
| **Reserved Instances** | Up to 72% | 1 or 3 years | Steady-state workloads |
| **Savings Plans** | Up to 72% | 1 or 3 years | Flexible across instance types |
| **Spot Instances** | Up to 90% | None (can be reclaimed with 2-min notice) | Fault-tolerant batch, CI/CD, ML training |
| **Dedicated Hosts** | Varies | Per-host pricing | Licensing (Oracle, Windows Server), compliance |
| **Capacity Reservations** | 0% | None (pay for capacity) | Guaranteed capacity in an AZ |

### Lambda (Serverless Compute)

- Run code without provisioning servers
- Pay per invocation + duration (100ms increments)
- Supports: Python, Node.js, Java, Go, .NET, Ruby, custom runtimes
- Max execution: 15 minutes
- Memory: 128 MB – 10 GB
- Triggers: API Gateway, S3, SQS, EventBridge, DynamoDB Streams, etc.
- Cold start consideration for latency-sensitive applications

### ECS & EKS (Container Orchestration)

| Service | Description | Engine |
|---------|-------------|--------|
| **ECS** (Elastic Container Service) | AWS-native container orchestrator | AWS proprietary |
| **EKS** (Elastic Kubernetes Service) | Managed Kubernetes | Kubernetes |
| **Fargate** | Serverless container runtime (no EC2 management) | Works with ECS & EKS |
| **ECR** (Elastic Container Registry) | Container image registry | Docker/OCI |
| **App Runner** | Simplified container deployment (PaaS) | AWS managed |

### Auto Scaling

**Components:**
- **Launch Template**: Defines instance configuration (AMI, type, security groups, user data)
- **Auto Scaling Group (ASG)**: Manages group of instances (min, max, desired capacity)
- **Scaling Policies**:
  - **Target Tracking**: Maintain metric at target (e.g., CPU at 60%)
  - **Step Scaling**: Add/remove instances based on metric thresholds
  - **Scheduled**: Scale at specific times (e.g., business hours)
  - **Predictive**: ML-based forecasting of demand

## 4.3 AWS Core Services — Networking

### VPC (Virtual Private Cloud)

```
┌──────────────────── VPC: 10.0.0.0/16 ─────────────────────────────┐
│                                                                     │
│  ┌──── AZ: us-east-1a ─────┐    ┌──── AZ: us-east-1b ──────┐     │
│  │                          │    │                           │     │
│  │  ┌── Public Subnet ───┐ │    │  ┌── Public Subnet ────┐ │     │
│  │  │   10.0.1.0/24      │ │    │  │   10.0.2.0/24       │ │     │
│  │  │  ┌─────┐ ┌──────┐  │ │    │  │  ┌─────┐ ┌──────┐  │ │     │
│  │  │  │ ALB │ │NAT GW│  │ │    │  │  │ ALB │ │NAT GW│  │ │     │
│  │  │  └─────┘ └──────┘  │ │    │  │  └─────┘ └──────┘  │ │     │
│  │  └─────────────────────┘ │    │  └────────────────────┘ │     │
│  │                          │    │                           │     │
│  │  ┌── Private Subnet ──┐ │    │  ┌── Private Subnet ───┐ │     │
│  │  │   10.0.11.0/24     │ │    │  │   10.0.12.0/24      │ │     │
│  │  │  ┌──────┐ ┌──────┐ │ │    │  │  ┌──────┐ ┌──────┐ │ │     │
│  │  │  │ EC2  │ │ EC2  │ │ │    │  │  │ EC2  │ │ EC2  │ │ │     │
│  │  │  └──────┘ └──────┘ │ │    │  │  └──────┘ └──────┘ │ │     │
│  │  └─────────────────────┘ │    │  └────────────────────┘ │     │
│  │                          │    │                           │     │
│  │  ┌── Data Subnet ─────┐ │    │  ┌── Data Subnet ──────┐ │     │
│  │  │   10.0.21.0/24     │ │    │  │   10.0.22.0/24      │ │     │
│  │  │  ┌──────┐ ┌──────┐ │ │    │  │  ┌──────┐ ┌──────┐ │ │     │
│  │  │  │ RDS  │ │ Redis│ │ │    │  │  │ RDS  │ │ Redis│ │ │     │
│  │  │  │(Primary)│     │ │ │    │  │  │(Standby)│      │ │ │     │
│  │  │  └──────┘ └──────┘ │ │    │  │  └──────┘ └──────┘ │ │     │
│  │  └─────────────────────┘ │    │  └────────────────────┘ │     │
│  └──────────────────────────┘    └───────────────────────────┘     │
│                                                                     │
│  ┌── Internet Gateway ──┐   ┌── VPC Endpoints ──┐                  │
│  │  (IGW — 1 per VPC)   │   │  S3, DynamoDB,    │                  │
│  └───────────────────────┘   │  ECR, STS, etc.  │                  │
│                              └───────────────────┘                  │
└─────────────────────────────────────────────────────────────────────┘
```

**VPC Components:**

| Component | Purpose |
|-----------|---------|
| **VPC** | Isolated virtual network (CIDR block, e.g., 10.0.0.0/16) |
| **Subnet** | Segment of VPC in a single AZ |
| **Route Table** | Rules for directing traffic |
| **Internet Gateway (IGW)** | Enables internet access for public subnets |
| **NAT Gateway** | Enables outbound internet for private subnets |
| **Security Group** | Instance-level stateful firewall (allow rules only) |
| **NACL** | Subnet-level stateless firewall (allow + deny rules) |
| **VPC Endpoint** | Private access to AWS services without internet |
| **VPC Peering** | Connect two VPCs (non-transitive) |
| **Transit Gateway** | Hub for connecting multiple VPCs, VPNs, Direct Connect |
| **PrivateLink** | Expose services privately across VPCs/accounts |

**Security Groups vs NACLs:**

| Feature | Security Group | NACL |
|---------|---------------|------|
| Level | Instance (ENI) | Subnet |
| State | Stateful (return traffic auto-allowed) | Stateless (must allow both directions) |
| Rules | Allow only | Allow + Deny |
| Evaluation | All rules evaluated | Rules evaluated in order (by number) |
| Default | Deny all inbound, Allow all outbound | Allow all |

### Route 53 (DNS)

**Routing Policies:**

| Policy | Description | Use Case |
|--------|-------------|----------|
| **Simple** | Single resource | Basic DNS resolution |
| **Weighted** | Distribute by weight | Blue/green, A/B testing |
| **Latency** | Route to lowest latency region | Multi-region deployments |
| **Failover** | Primary/secondary with health checks | Active-passive DR |
| **Geolocation** | Route by client's geography | Compliance, content localization |
| **Geoproximity** | Route by geographic distance with bias | Fine-tuned geographic routing |
| **Multivalue Answer** | Return multiple IPs with health checks | Simple load balancing |

### Elastic Load Balancing (ELB)

| Type | Layer | Protocol | Use Case |
|------|-------|----------|----------|
| **ALB** (Application LB) | L7 | HTTP, HTTPS, gRPC, WebSocket | Web apps, microservices, path-based routing |
| **NLB** (Network LB) | L4 | TCP, UDP, TLS | Ultra-low latency, static IP, millions of RPS |
| **GWLB** (Gateway LB) | L3 | IP | Third-party virtual appliances (firewalls, IDS) |
| ~~CLB~~ (Classic LB) | L4/L7 | — | Legacy (don't use for new deployments) |

## 4.4 AWS Core Services — Storage

| Service | Type | Durability | Use Case |
|---------|------|------------|----------|
| **S3** | Object | 99.999999999% (11 9's) | Any unstructured data, backups, data lakes, static websites |
| **EBS** | Block | 99.999% | Boot volumes, databases, file systems attached to EC2 |
| **EFS** | File (NFS) | Multi-AZ | Shared file storage across EC2 instances |
| **FSx** | File (managed) | Multi-AZ | Windows (SMB), Lustre (HPC), NetApp ONTAP, OpenZFS |
| **S3 Glacier** | Archive | 11 9's | Long-term archive (minutes to hours retrieval) |
| **Storage Gateway** | Hybrid | — | On-prem ↔ cloud storage integration |

**S3 Storage Classes:**

| Class | Access Pattern | Cost | Retrieval |
|-------|---------------|------|-----------|
| **S3 Standard** | Frequent | $$$ | Instant |
| **S3 Intelligent-Tiering** | Changing/unknown | Auto-optimized | Instant |
| **S3 Standard-IA** | Infrequent (≥30 days) | $$ | Instant (per-GB retrieval fee) |
| **S3 One Zone-IA** | Infrequent, non-critical | $ | Instant (single AZ only) |
| **S3 Glacier Instant Retrieval** | Quarterly access | $ | Milliseconds |
| **S3 Glacier Flexible Retrieval** | 1-2x per year | ¢ | 1-12 hours |
| **S3 Glacier Deep Archive** | Rarely, compliance | ¢ | 12-48 hours |

## 4.5 AWS Core Services — Database

| Service | Type | Engine | Best For |
|---------|------|--------|----------|
| **RDS** | Relational (managed) | MySQL, PostgreSQL, MariaDB, Oracle, SQL Server | Traditional RDBMS workloads |
| **Aurora** | Relational (cloud-native) | MySQL/PostgreSQL compatible | High-performance relational, up to 5x MySQL throughput |
| **DynamoDB** | NoSQL (key-value/document) | AWS proprietary | Serverless, single-digit ms latency at any scale |
| **ElastiCache** | In-memory cache | Redis, Memcached | Session store, caching, real-time leaderboards |
| **DocumentDB** | Document DB | MongoDB compatible | MongoDB workloads on AWS |
| **Neptune** | Graph DB | — | Social networks, fraud detection, knowledge graphs |
| **Redshift** | Data warehouse | Columnar (PostgreSQL-based) | Analytics, BI, large-scale queries |
| **Keyspaces** | Wide-column | Cassandra compatible | Cassandra workloads |
| **Timestream** | Time-series | — | IoT, DevOps metrics, application telemetry |
| **MemoryDB** | Durable in-memory | Redis compatible | Redis with durability (no cache-aside needed) |

## 4.6 AWS Core Services — Security & Identity

| Service | Purpose |
|---------|---------|
| **IAM** | Users, groups, roles, policies |
| **IAM Identity Center** | Single sign-on (SSO) for multi-account |
| **Organizations** | Multi-account management with SCPs |
| **KMS** | Key management for encryption |
| **Secrets Manager** | Rotate and manage secrets (API keys, DB passwords) |
| **ACM** | SSL/TLS certificate management |
| **WAF** | Web Application Firewall (L7 protection) |
| **Shield** | DDoS protection (Standard free, Advanced paid) |
| **GuardDuty** | Threat detection (intelligent monitoring) |
| **Security Hub** | Centralized security findings aggregator |
| **Macie** | Discover and protect sensitive data in S3 |
| **Inspector** | Vulnerability scanning for EC2 and containers |
| **CloudTrail** | API activity logging (who did what, when) |
| **Config** | Resource configuration tracking and compliance |

## 4.7 AWS Core Services — Monitoring & Management

| Service | Purpose |
|---------|---------|
| **CloudWatch** | Metrics, logs, alarms, dashboards |
| **CloudWatch Logs** | Centralized log collection and analysis |
| **CloudWatch Alarms** | Alert based on metric thresholds |
| **X-Ray** | Distributed tracing for microservices |
| **CloudTrail** | API audit logging |
| **Systems Manager** | Operational management (patching, parameter store, run command) |
| **Trusted Advisor** | Best practice recommendations (cost, security, performance) |
| **Cost Explorer** | Cost analysis and forecasting |

## 4.8 AWS Core Services — Application Integration

| Service | Purpose | Use Case |
|---------|---------|----------|
| **SQS** (Simple Queue Service) | Managed message queue | Decoupling microservices, work queues |
| **SNS** (Simple Notification Service) | Pub/sub messaging | Fanout notifications, alerts |
| **EventBridge** | Event bus | Event-driven architectures, SaaS integrations |
| **Step Functions** | Workflow orchestration | Complex multi-step serverless workflows |
| **API Gateway** | Managed REST/WebSocket/HTTP API | Serverless API frontend for Lambda, ECS |
| **SES** | Email service | Transactional emails |
| **Kinesis** | Real-time streaming | Log aggregation, clickstream, IoT |

---

# 5. Google Cloud Platform (GCP) — Comprehensive Guide

## 5.1 GCP Resource Hierarchy

```
┌────────────────────────────────────────────┐
│           Organization                      │
│  (tied to Google Workspace/Cloud Identity)  │
│                                            │
│  ┌── Folder: Engineering ──────────────┐   │
│  │                                      │   │
│  │  ┌── Folder: Production ──────────┐  │   │
│  │  │  Project: prod-webapp          │  │   │
│  │  │  Project: prod-data-pipeline   │  │   │
│  │  └────────────────────────────────┘  │   │
│  │                                      │   │
│  │  ┌── Folder: Development ─────────┐  │   │
│  │  │  Project: dev-webapp           │  │   │
│  │  │  Project: dev-sandbox          │  │   │
│  │  └────────────────────────────────┘  │   │
│  └──────────────────────────────────────┘   │
│                                            │
│  ┌── Folder: Data & Analytics ─────────┐   │
│  │  Project: analytics-prod            │   │
│  │  Project: ml-platform               │   │
│  └─────────────────────────────────────┘   │
└────────────────────────────────────────────┘
```

**Key Difference**: In GCP, **Projects** are the fundamental unit for resource organization, billing, and API management. Every resource belongs to exactly one project.

## 5.2 GCP Core Services — Compute

| Service | Type | Use Case |
|---------|------|----------|
| **Compute Engine** | IaaS VMs | General compute, lift-and-shift |
| **GKE** (Google Kubernetes Engine) | Managed Kubernetes | Container orchestration (industry-leading K8s) |
| **Cloud Run** | Serverless containers | Stateless containers, auto-scaling to zero |
| **Cloud Functions** | Serverless functions | Event-driven functions (similar to Lambda) |
| **App Engine** | PaaS | Web apps (Standard for auto-scaling, Flexible for containers) |
| **Batch** | Batch processing | HPC, rendering, data processing jobs |

**Compute Engine Machine Families:**

| Family | Purpose | Series |
|--------|---------|--------|
| **General Purpose** | Balanced | E2 (cost-optimized), N2/N2D (balanced), N4 (latest), Tau T2D/T2A (scale-out) |
| **Compute Optimized** | High CPU | C2/C2D (Intel/AMD), C3/C3D (latest gen), H3 (HPC) |
| **Memory Optimized** | High memory | M1/M2/M3 (up to 12 TB RAM for SAP HANA) |
| **Accelerator Optimized** | GPUs/TPUs | A2 (A100 GPU), A3 (H100 GPU), A4 (B200 GPU) |

**GKE Features (industry-leading Kubernetes):**
- **Autopilot mode**: Fully managed — GCP manages nodes, scaling, security
- **Standard mode**: You manage node pools
- **Multi-cluster ingress**: Global load balancing across GKE clusters
- **GKE Enterprise**: Multi-cluster management, service mesh (Anthos Service Mesh), policy
- **Workload Identity**: Bind K8s service accounts to GCP service accounts (no keys!)

## 5.3 GCP Core Services — Networking

| Service | Purpose |
|---------|---------|
| **VPC** | Global virtual network (spans all regions!) |
| **Subnets** | Regional (not per-zone like AWS) |
| **Firewall Rules** | Applied via network tags or service accounts |
| **Cloud Load Balancing** | Global L4/L7 load balancing (single anycast IP) |
| **Cloud CDN** | Content delivery network |
| **Cloud DNS** | Managed DNS |
| **Cloud NAT** | Managed NAT for outbound internet |
| **Cloud Armor** | DDoS protection + WAF |
| **Cloud VPN** | Encrypted tunnel to on-prem |
| **Cloud Interconnect** | Dedicated/partner connection to on-prem |
| **Private Service Connect** | Private access to Google/third-party services |
| **Network Intelligence Center** | Network monitoring and troubleshooting |

> [!TIP]
> **GCP VPC is global** — a single VPC spans all regions. Subnets are regional. This is fundamentally different from AWS (where VPCs are regional). GCP's global VPC simplifies multi-region architectures significantly.

**GCP Load Balancer Types:**

| Type | Scope | Layer | Protocol |
|------|-------|-------|----------|
| **External Application LB** | Global (or Regional) | L7 | HTTP(S) |
| **External Network LB (Proxy)** | Global (or Regional) | L4 | TCP, SSL |
| **External Network LB (Passthrough)** | Regional | L4 | TCP, UDP |
| **Internal Application LB** | Regional (or Cross-region) | L7 | HTTP(S) |
| **Internal Network LB (Passthrough)** | Regional | L4 | TCP, UDP |

## 5.4 GCP Core Services — Storage & Database

**Storage:**

| Service | Type | Use Case |
|---------|------|----------|
| **Cloud Storage (GCS)** | Object | Data lakes, backups, static hosting, ML datasets |
| **Persistent Disk** | Block | Boot/data disks for Compute Engine (pd-standard, pd-balanced, pd-ssd, pd-extreme) |
| **Filestore** | File (NFS) | Shared file storage for GCE/GKE |
| **Cloud Storage for Firebase** | Object | Mobile/web app file storage |

**GCS Storage Classes:**

| Class | Access | Min Storage Duration |
|-------|--------|---------------------|
| Standard | Frequent | None |
| Nearline | Monthly | 30 days |
| Coldline | Quarterly | 90 days |
| Archive | Yearly | 365 days |

**Database:**

| Service | Type | Use Case |
|---------|------|----------|
| **Cloud SQL** | Relational (managed) | MySQL, PostgreSQL, SQL Server |
| **AlloyDB** | PostgreSQL-compatible (cloud-native) | High-performance, 4x PostgreSQL throughput |
| **Cloud Spanner** | Globally distributed relational | Global strong consistency, 99.999% SLA |
| **Firestore** | NoSQL document | Mobile/web, serverless, real-time |
| **Bigtable** | NoSQL wide-column | IoT, time-series, analytics (petabyte scale) |
| **Memorystore** | In-memory cache | Redis/Memcached managed |
| **BigQuery** | Data warehouse | Analytics, ML, serverless (petabyte-scale queries in seconds) |

## 5.5 GCP Core Services — Data & AI

| Service | Purpose |
|---------|---------|
| **BigQuery** | Serverless data warehouse & analytics |
| **Dataflow** | Stream & batch processing (Apache Beam) |
| **Dataproc** | Managed Spark/Hadoop |
| **Pub/Sub** | Global message queue (equivalent to SNS+SQS+Kinesis) |
| **Composer** | Managed Apache Airflow (workflow orchestration) |
| **Dataform** | SQL-based data transformation (dbt-like) |
| **Data Fusion** | Code-free ETL (CDAP-based) |
| **Vertex AI** | ML platform (training, prediction, MLOps) |
| **Gemini API** | Generative AI models |

## 5.6 GCP Core Services — Security & Operations

| Service | Purpose |
|---------|---------|
| **IAM** | Identity and access management (role bindings) |
| **Cloud KMS** | Key management |
| **Secret Manager** | Secrets storage and rotation |
| **Certificate Manager** | SSL/TLS certificates |
| **Cloud Armor** | WAF + DDoS |
| **Security Command Center** | Security posture management |
| **Binary Authorization** | Trusted container deployment |
| **Cloud Audit Logs** | API activity logging |
| **Cloud Monitoring** | Metrics, dashboards, alerting (Stackdriver) |
| **Cloud Logging** | Centralized logging |
| **Cloud Trace** | Distributed tracing |
| **Error Reporting** | Application error tracking |

---

# 6. Microsoft Azure — Comprehensive Guide

## 6.1 Azure Resource Organization

```
┌──────────────────────────────────────────────┐
│          Entra ID (Azure AD) Tenant           │
│                                              │
│  ┌── Management Group: Root ───────────────┐ │
│  │                                          │ │
│  │  ┌── MG: Production ──────────────────┐  │ │
│  │  │  Subscription: Prod-Workloads      │  │ │
│  │  │    └── Resource Group: rg-webapp    │  │ │
│  │  │    └── Resource Group: rg-data      │  │ │
│  │  │  Subscription: Prod-Networking     │  │ │
│  │  └────────────────────────────────────┘  │ │
│  │                                          │ │
│  │  ┌── MG: Non-Production ──────────────┐  │ │
│  │  │  Subscription: Dev                 │  │ │
│  │  │  Subscription: Staging             │  │ │
│  │  └────────────────────────────────────┘  │ │
│  │                                          │ │
│  │  ┌── MG: Platform ────────────────────┐  │ │
│  │  │  Subscription: Connectivity (hub)  │  │ │
│  │  │  Subscription: Identity            │  │ │
│  │  │  Subscription: Management          │  │ │
│  │  └────────────────────────────────────┘  │ │
│  └──────────────────────────────────────────┘ │
└──────────────────────────────────────────────┘
```

## 6.2 Azure Core Services — Compute

| Service | Type | Use Case |
|---------|------|----------|
| **Virtual Machines** | IaaS VMs | General compute, Windows & Linux |
| **AKS** (Azure Kubernetes Service) | Managed Kubernetes | Container orchestration |
| **Container Apps** | Serverless containers | Microservices (similar to Cloud Run) |
| **Container Instances** | Simple containers | Quick container deployments (no orchestration) |
| **Azure Functions** | Serverless functions | Event-driven compute |
| **App Service** | PaaS | Web apps, APIs (supports .NET, Java, Node, Python, PHP) |
| **Virtual Machine Scale Sets (VMSS)** | Auto-scaling VMs | Scalable VM fleets |
| **Azure Batch** | Batch HPC | Large-scale parallel/HPC |

**Azure VM Families:**

| Series | Purpose | Example |
|--------|---------|---------|
| **B** | Burstable | Dev/test, low-traffic |
| **D** | General purpose | Most workloads |
| **E** | Memory optimized | In-memory databases |
| **F** | Compute optimized | Batch, gaming, analytics |
| **L** | Storage optimized | NoSQL, data warehousing |
| **N** | GPU | ML, rendering, HPC |
| **M** | Memory optimized (large) | SAP HANA (up to 12 TB RAM) |
| **H** | HPC | High-performance computing |

## 6.3 Azure Core Services — Networking

| Service | Purpose |
|---------|---------|
| **Virtual Network (VNet)** | Isolated network (regional, like AWS VPC) |
| **Subnets** | Segments within a VNet |
| **NSG** (Network Security Group) | L4 firewall (stateful, on NIC or subnet) |
| **Azure Firewall** | Managed L3-L7 firewall |
| **Load Balancer** | L4 load balancing (Basic/Standard) |
| **Application Gateway** | L7 load balancing + WAF |
| **Front Door** | Global L7 load balancing + CDN + WAF |
| **Traffic Manager** | DNS-based global load balancing |
| **Azure CDN** | Content delivery network |
| **Azure DNS** | Managed DNS (public & private zones) |
| **VPN Gateway** | Site-to-site & point-to-site VPN |
| **ExpressRoute** | Dedicated connectivity to on-prem |
| **Virtual WAN** | Hub-and-spoke network architecture |
| **Private Link** | Private access to Azure services |
| **Bastion** | Secure RDP/SSH without public IPs |

## 6.4 Azure Core Services — Storage & Database

**Storage:**

| Service | Type | Use Case |
|---------|------|----------|
| **Blob Storage** | Object | Unstructured data (equivalent to S3/GCS) |
| **Azure Files** | File (SMB/NFS) | Shared file storage |
| **Azure NetApp Files** | File (enterprise) | High-performance NFS/SMB |
| **Managed Disks** | Block | VM disks (Standard/Premium/Ultra) |
| **Queue Storage** | Message queue | Simple message queuing |
| **Table Storage** | NoSQL key-value | Simple structured data |

**Blob Storage Tiers:**

| Tier | Access | Min Duration |
|------|--------|-------------|
| Hot | Frequent | None |
| Cool | Infrequent (≥30 days) | 30 days |
| Cold | Rarely (≥90 days) | 90 days |
| Archive | Compliance (≥180 days) | 180 days |

**Database:**

| Service | Type | Use Case |
|---------|------|----------|
| **Azure SQL Database** | Relational (managed SQL Server) | Enterprise SQL Server workloads |
| **Azure SQL Managed Instance** | Relational (near-100% SQL Server compat) | Lift-and-shift SQL Server |
| **Azure Database for PostgreSQL/MySQL/MariaDB** | Relational (managed open source) | Open-source DB workloads |
| **Cosmos DB** | Multi-model NoSQL (global distribution) | Globally distributed, multi-API (SQL, MongoDB, Cassandra, Gremlin, Table) |
| **Azure Cache for Redis** | In-memory cache | Caching, session store |
| **Azure Synapse Analytics** | Data warehouse | Analytics, BI, data lake + warehouse |

## 6.5 Azure Core Services — Security & Monitoring

**Security:**

| Service | Purpose |
|---------|---------|
| **Entra ID (Azure AD)** | Identity and access management |
| **RBAC** | Role-Based Access Control |
| **Managed Identities** | Service identities (no credentials to manage) |
| **Key Vault** | Secrets, keys, certificates |
| **Azure Policy** | Governance and compliance enforcement |
| **Defender for Cloud** | Cloud security posture management |
| **Sentinel** | SIEM and SOAR |
| **DDoS Protection** | Network-level DDoS |

**Monitoring:**

| Service | Purpose |
|---------|---------|
| **Azure Monitor** | Metrics, logs, alerts |
| **Log Analytics** | Log querying (KQL — Kusto Query Language) |
| **Application Insights** | APM for applications |
| **Network Watcher** | Network diagnostics |

---

# PHASE 3: ADVANCED ENGINEERING METHODOLOGIES

---

# 7. Site Reliability Engineering (SRE)

## 7.1 What is SRE?

**Site Reliability Engineering** is a discipline that applies **software engineering** principles to **operations** problems. Coined by Google's VP of Engineering Ben Treynor Sloss:

> *"SRE is what happens when you treat operations as if it's a software problem."*

**SRE vs Traditional Operations:**

| Aspect | Traditional Ops | SRE |
|--------|----------------|-----|
| **Focus** | Stability at all costs | Balance reliability with velocity |
| **Work Style** | Manual, reactive | Automated, proactive |
| **Change** | Resist change (risk) | Embrace change (with guardrails) |
| **Toil** | Accepted as part of the job | Eliminated through automation |
| **Measurement** | Uptime % | SLIs, SLOs, Error Budgets |
| **Collaboration** | Ops vs Dev (adversarial) | Shared responsibility |
| **Scaling** | Add more ops people | Add more automation |

## 7.2 SRE Foundational Concepts

### 7.2.1 SLIs, SLOs, and SLAs — The SRE Measurement Framework

```
                    Strictness ▲
                               │
                        SLO    │ ◄── Internal target (e.g., 99.95% availability)
                               │     If missed, development slows to fix reliability
                               │
                        SLA    │ ◄── External promise (e.g., 99.9% availability)
                               │     If missed, customers get credits/refunds
                               │
                    SLI        │ ◄── Actual measurement (e.g., currently 99.97%)
                               │
                               └──────────────────▶
```

**SLI (Service Level Indicator):**
A quantitative measure of a service's behavior. Examples:
- **Availability**: % of successful requests (`successful requests / total requests`)
- **Latency**: % of requests faster than a threshold (`requests < 200ms / total requests`)
- **Throughput**: Requests processed per second
- **Error Rate**: % of requests that result in errors
- **Correctness**: % of responses that are correct
- **Freshness**: % of data that is up-to-date

**SLO (Service Level Objective):**
A target value for an SLI. Examples:
- "99.9% of requests will return successfully (availability SLO)"
- "99th percentile latency will be < 300ms"
- "95% of data pipelines will complete within 1 hour"

**SLA (Service Level Agreement):**
A contract with consequences (usually financial) for not meeting SLOs.
- Typically less strict than internal SLOs
- Example: "If availability drops below 99.9% in a month, customer gets 10% credit"

### 7.2.2 Error Budgets

The **error budget** is the amount of unreliability you can "afford" based on your SLO.

```
SLO = 99.9% availability

Error Budget = 100% - 99.9% = 0.1%

In a 30-day month:
  Total minutes = 30 × 24 × 60 = 43,200 minutes
  Error budget = 43,200 × 0.001 = 43.2 minutes of downtime allowed

If you've used 40 minutes → 3.2 minutes remaining → slow down risky changes!
If you've used 10 minutes → 33.2 minutes remaining → push features faster!
```

**Error Budget Policy:**

| Budget Status | Action |
|--------------|--------|
| Budget remaining (≥ 50%) | Ship features aggressively |
| Budget consumption increasing | Increase review rigor, add tests |
| Budget nearly depleted (< 10%) | Freeze non-critical changes, focus on reliability |
| Budget exhausted (0%) | Feature freeze until reliability improves |

### 7.2.3 Toil

**Toil** is the kind of work tied to running a production service that tends to be:
- **Manual**: Requires human action
- **Repetitive**: Done over and over
- **Automatable**: Could be done by software
- **Tactical**: Reactive, not strategic
- **No enduring value**: Doesn't improve the service permanently
- **Scales linearly**: More service = more toil

**Google's Target**: SREs should spend ≤50% of time on toil. The rest goes to engineering work (automation, reliability improvements, tooling).

**Examples of Toil vs Engineering:**

| Toil | Engineering |
|------|-------------|
| Manually restarting crashed services | Building auto-restart with health checks |
| Manually provisioning VMs | Creating Terraform/Pulumi infrastructure as code |
| Manually reviewing logs for errors | Building automated alerting and anomaly detection |
| Manually scaling infrastructure | Implementing auto-scaling policies |
| Manually rotating certificates | Automating certificate rotation with cert-manager |
| Copy-pasting deployment commands | Building CI/CD pipelines |

### 7.2.4 Monitoring & Observability

**The Three Pillars of Observability:**

```
┌─────────────────────────────────────────────────────────────┐
│                    OBSERVABILITY                             │
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │   METRICS    │  │    LOGS      │  │    TRACES        │  │
│  │              │  │              │  │                  │  │
│  │ Numeric      │  │ Textual      │  │ Request flow     │  │
│  │ time-series  │  │ events       │  │ across services  │  │
│  │              │  │              │  │                  │  │
│  │ "How much?"  │  │ "What        │  │ "What path did   │  │
│  │ "How fast?"  │  │  happened?"  │  │  this request    │  │
│  │ "How many?"  │  │              │  │  take?"          │  │
│  │              │  │              │  │                  │  │
│  │ Prometheus   │  │ ELK Stack    │  │ Jaeger           │  │
│  │ Datadog      │  │ Loki         │  │ Zipkin           │  │
│  │ CloudWatch   │  │ Fluentd      │  │ OpenTelemetry    │  │
│  │ Cloud Mon.   │  │ Cloud Log.   │  │ Cloud Trace      │  │
│  └──────────────┘  └──────────────┘  └──────────────────┘  │
│                                                             │
│  + Events, Profiles, Continuous Profiling                   │
└─────────────────────────────────────────────────────────────┘
```

**The Four Golden Signals (Google SRE):**

| Signal | What It Measures | Example Metric |
|--------|-----------------|----------------|
| **Latency** | Time to serve a request | p50, p95, p99 response time |
| **Traffic** | Demand on the system | Requests per second, concurrent users |
| **Errors** | Rate of failed requests | HTTP 5xx rate, gRPC error codes |
| **Saturation** | How "full" the system is | CPU %, memory %, queue depth, disk I/O |

**USE Method (by Brendan Gregg) for Infrastructure:**

| Component | Utilization | Saturation | Errors |
|-----------|------------|------------|--------|
| **CPU** | CPU usage % | Run queue length, load average | Hardware errors |
| **Memory** | Memory used % | Swap usage, OOM kills | ECC errors |
| **Disk** | Disk usage %, I/O busy % | I/O wait queue depth | Read/write errors |
| **Network** | Bandwidth usage % | Dropped packets, retransmits | Interface errors, CRC errors |

**RED Method (for Services):**
- **R**ate: Requests per second
- **E**rrors: Failed requests per second
- **D**uration: Distribution of request latency

### 7.2.5 Alerting Best Practices

**Alerting Anti-Patterns:**

| Anti-Pattern | Problem | Solution |
|-------------|---------|----------|
| Alert on every metric | Alert fatigue | Only alert on symptoms, not causes |
| Alert on high CPU | CPU might be fine at 90% | Alert on what users experience (latency, errors) |
| No runbook | On-call doesn't know what to do | Every alert must have a runbook link |
| Low signal-to-noise | Real alerts buried in noise | Tune thresholds, use multi-window burn rate |

**Multi-Window, Multi-Burn-Rate Alerting (Google Best Practice):**

Instead of a simple threshold, alert based on the **rate** at which you're consuming error budget over **multiple time windows**:

| Severity | Burn Rate | Long Window | Short Window | Action |
|----------|-----------|-------------|--------------|--------|
| Page (critical) | 14.4x | 1 hour | 5 minutes | Wake someone up immediately |
| Page (high) | 6x | 6 hours | 30 minutes | Investigate within 30 minutes |
| Ticket (medium) | 1x | 3 days | 6 hours | Fix during business hours |

### 7.2.6 Incident Management

**Incident Response Process:**

```
Detection → Triage → Mitigation → Resolution → Postmortem
    │          │          │             │            │
    ▼          ▼          ▼             ▼            ▼
  Alert     Assess     Stop the      Fix the      Learn and
  fires     impact     bleeding      root cause   prevent
            & assign                              recurrence
            incident
            commander
```

**Incident Roles:**

| Role | Responsibility |
|------|---------------|
| **Incident Commander (IC)** | Coordinates response, makes decisions, communicates status |
| **Operations Lead** | Performs technical investigation and mitigation |
| **Communications Lead** | Updates stakeholders, status pages, customers |
| **Scribe** | Documents timeline, actions, decisions |

**Incident Severity Levels:**

| Severity | Impact | Response |
|----------|--------|----------|
| **SEV-1 / P1** | Complete service outage, data loss | All hands, immediate response, exec notification |
| **SEV-2 / P2** | Major feature degradation, partial outage | On-call team, respond within 15 min |
| **SEV-3 / P3** | Minor feature degradation | Business hours response |
| **SEV-4 / P4** | No user impact, potential issue | Track and fix when convenient |

### 7.2.7 Postmortems (Blameless Retrospectives)

> [!IMPORTANT]
> Postmortems must be **blameless**. The goal is to learn and improve systems, not to assign blame to individuals. Humans make mistakes; systems should be resilient to human error.

**Postmortem Template:**

```markdown
# Incident Postmortem: [Title]

## Summary
[1-2 sentence summary of what happened]

## Impact
- Duration: [start time – end time]
- Users affected: [number/percentage]
- Revenue impact: [if applicable]
- SLO impact: [error budget consumed]

## Timeline (UTC)
| Time | Event |
|------|-------|
| 14:00 | Deployment X pushed to production |
| 14:05 | Error rate increases from 0.1% to 15% |
| 14:08 | Alert fires, on-call engineer paged |
| 14:15 | Root cause identified (bad database migration) |
| 14:20 | Rollback initiated |
| 14:25 | Service restored |

## Root Cause
[Detailed technical explanation of what went wrong]

## What Went Well
- [Alerts fired correctly]
- [Rollback was fast]

## What Went Wrong
- [Migration wasn't tested against production-like data]
- [No canary deployment]

## Action Items
| Action | Type | Owner | Bug/Ticket |
|--------|------|-------|------------|
| Add production data volume to staging tests | Prevent | @engineer | JIRA-1234 |
| Implement canary deployments | Prevent | @platform-team | JIRA-1235 |
| Add migration rollback automation | Mitigate | @dba-team | JIRA-1236 |
| Improve alert documentation | Detect | @sre-team | JIRA-1237 |

## Lessons Learned
[Key takeaways for the organization]
```

### 7.2.8 Capacity Planning

**Process:**
1. **Measure** current resource utilization
2. **Model** growth (organic growth + planned launches)
3. **Allocate** headroom (typically 50% overhead for handling traffic spikes)
4. **Plan** procurement/scaling timeline
5. **Validate** predictions against actual usage

**Key Metrics to Track:**
- CPU utilization trends
- Memory utilization trends
- Storage growth rate
- Network bandwidth trends
- Request rate growth
- Database connection pool usage
- Queue depths and processing rates

### 7.2.9 Reliability Patterns

| Pattern | Description | Use Case |
|---------|-------------|----------|
| **Redundancy** | Multiple instances of components | Active-active, active-passive |
| **Retry with Backoff** | Retry failed requests with exponential delay | Transient failures |
| **Circuit Breaker** | Stop calling a failing service temporarily | Preventing cascade failures |
| **Bulkhead** | Isolate resources per tenant/service | Prevent noisy neighbor |
| **Rate Limiting** | Cap request rate per client | API protection |
| **Timeout** | Set maximum wait time for operations | Prevent resource exhaustion |
| **Graceful Degradation** | Serve reduced functionality when failing | Better than total failure |
| **Chaos Engineering** | Intentionally inject failures to test resilience | Netflix Chaos Monkey, Gremlin, LitmusChaos |
| **Load Shedding** | Reject requests when overloaded | Protect critical requests |

### 7.2.10 On-Call Best Practices

| Practice | Why |
|----------|-----|
| Maximum on-call shift: 12 hours | Prevent fatigue |
| Maximum 2 incidents per shift | Sustainable pace |
| Handoff with context | Reduce investigation time |
| Compensatory time off after pages | Prevent burnout |
| Actionable alerts only | Every page must require human action |
| Up-to-date runbooks | Reduce MTTR, enable junior engineers |
| On-call rotation with multiple people | Share the burden |
| Regular "Wheel of Misfortune" exercises | Train for real incidents |

---

# 8. DevOps Practices and Tools — Comprehensive Guide

## 8.1 What is DevOps?

**DevOps** is a set of **practices, cultural philosophies, and tools** that increase an organization's ability to deliver applications and services at high velocity. It bridges the gap between development (Dev) and operations (Ops).

**The CALMS Framework:**

| Pillar | Description |
|--------|-------------|
| **C**ulture | Collaboration, shared responsibility, no silos |
| **A**utomation | Automate everything repeatable (CI/CD, IaC, testing) |
| **L**ean | Reduce waste, small batch sizes, limit WIP |
| **M**easurement | Measure everything (DORA metrics, SLIs/SLOs) |
| **S**haring | Share knowledge, tools, practices, responsibilities |

**DORA Metrics (DevOps Research & Assessment):**

| Metric | Elite | High | Medium | Low |
|--------|-------|------|--------|-----|
| **Deployment Frequency** | On-demand (multiple/day) | Weekly to monthly | Monthly to 6-monthly | > 6 months |
| **Lead Time for Changes** | < 1 hour | 1 day – 1 week | 1 week – 1 month | > 1 month |
| **Change Failure Rate** | 0–15% | 16–30% | 16–30% | > 45% |
| **MTTR** | < 1 hour | < 1 day | 1 day – 1 week | > 1 week |

## 8.2 Version Control — Git

### Git Fundamentals

```
Working       Staging       Local         Remote
Directory     Area          Repository    Repository
   │             │              │             │
   │── git add ─▶│              │             │
   │             │── git commit▶│             │
   │             │              │── git push ─▶│
   │             │              │◀── git pull ─│
   │◀──────── git checkout ─────│             │
   │             │              │◀── git fetch │
```

**Essential Git Commands:**

```bash
# Repository setup
git init                           # Initialize new repo
git clone <url>                    # Clone remote repo

# Daily workflow
git status                         # Check working tree status
git add .                          # Stage all changes
git commit -m "feat: add auth"     # Commit with message
git push origin main               # Push to remote
git pull origin main               # Pull latest changes

# Branching
git branch feature/auth            # Create branch
git checkout -b feature/auth       # Create and switch to branch
git switch feature/auth            # Switch branch (modern)
git merge feature/auth             # Merge branch into current
git rebase main                    # Rebase current branch onto main

# History and inspection
git log --oneline --graph          # Visual commit history
git diff                           # Show unstaged changes
git diff --staged                  # Show staged changes
git blame file.txt                 # Show who changed each line
git reflog                         # History of HEAD movements

# Undoing changes
git stash                          # Temporarily save changes
git stash pop                      # Restore stashed changes
git reset --soft HEAD~1            # Undo last commit, keep changes staged
git reset --hard HEAD~1            # Undo last commit, discard changes
git revert <commit>                # Create new commit undoing a previous one
```

**Git Branching Strategies:**

| Strategy | Description | Best For |
|----------|-------------|----------|
| **GitHub Flow** | main + short-lived feature branches | Small teams, web apps, continuous deployment |
| **GitFlow** | main + develop + feature + release + hotfix | Scheduled releases, complex projects |
| **Trunk-Based Development** | main (trunk) only, short-lived branches (<1 day) | High-performing teams, microservices, CI/CD |

**Conventional Commits:**
```
<type>[optional scope]: <description>

feat: add user authentication
fix: resolve database connection timeout
docs: update API documentation
refactor: simplify payment processing logic
test: add unit tests for user service
ci: add GitHub Actions workflow
chore: update dependencies
perf: optimize database query performance
```

## 8.3 CI/CD (Continuous Integration / Continuous Delivery / Continuous Deployment)

```
┌──────────────────────────────────────────────────────────────────────┐
│                        CI/CD PIPELINE                                │
│                                                                      │
│  Source    Build     Test      Security    Deploy      Deploy        │
│  Control  Stage     Stage     Scan        Staging     Production    │
│                                                                      │
│  ┌─────┐  ┌─────┐  ┌──────┐  ┌────────┐  ┌────────┐  ┌──────────┐ │
│  │ Git │─▶│Build│─▶│ Unit │─▶│  SAST  │─▶│ Deploy │─▶│ Canary / │ │
│  │Push │  │ App │  │Tests │  │  SCA   │  │   to   │  │ Blue-Grn │ │
│  │     │  │     │  │ Lint │  │  DAST  │  │Staging │  │ Rolling  │ │
│  │     │  │Docker│  │ Int  │  │Container│  │        │  │          │ │
│  │     │  │Image │  │Tests │  │  Scan  │  │ Smoke  │  │ Monitor  │ │
│  └─────┘  └─────┘  └──────┘  └────────┘  │ Tests  │  │ Rollback │ │
│                                           └────────┘  └──────────┘ │
│  ◀──── Continuous Integration ────▶                                  │
│  ◀──── Continuous Delivery ──────────────────────▶                   │
│  ◀──── Continuous Deployment ────────────────────────────────▶       │
└──────────────────────────────────────────────────────────────────────┘
```

**CI/CD Tools:**

| Category | Tools |
|----------|-------|
| **CI/CD Platforms** | GitHub Actions, GitLab CI, Jenkins, CircleCI, Azure DevOps, Cloud Build (GCP), CodePipeline (AWS), Argo CD |
| **Artifact Registries** | Docker Hub, ECR (AWS), Artifact Registry (GCP), ACR (Azure), Nexus, JFrog Artifactory |
| **Code Quality** | SonarQube, CodeClimate, Codacy |
| **Security Scanning** | Snyk, Trivy, Checkov, tfsec, OWASP ZAP, Aqua Security |

**Deployment Strategies:**

| Strategy | How It Works | Rollback | Risk |
|----------|-------------|----------|------|
| **Recreate** | Stop old version, start new | Full redeploy | Downtime |
| **Rolling Update** | Replace instances gradually | Reverse the rolling update | Low (gradual) |
| **Blue-Green** | Run two identical envs, switch traffic | Switch back to old env | Very Low |
| **Canary** | Route small % of traffic to new version | Route all traffic back | Very Low |
| **A/B Testing** | Route specific users to new version | Route all users back | Very Low |
| **Shadow (Dark Launch)** | Duplicate traffic to new version (responses discarded) | Turn off duplication | Zero (no user impact) |

**Example GitHub Actions Workflow:**
```yaml
name: CI/CD Pipeline
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npm test
      - run: npm run lint

  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      - uses: docker/build-push-action@v5
        with:
          push: true
          tags: ghcr.io/${{ github.repository }}:${{ github.sha }}

  deploy:
    needs: build
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Deploy to Kubernetes
        run: |
          kubectl set image deployment/myapp \
            myapp=ghcr.io/${{ github.repository }}:${{ github.sha }}
```

## 8.4 Infrastructure as Code (IaC)

### Why IaC?

| Manual Infrastructure | Infrastructure as Code |
|-----------------------|----------------------|
| Snowflake servers | Identical, reproducible environments |
| "It works on my machine" | "It works everywhere" |
| Undocumented changes | Version-controlled, auditable changes |
| Hours to provision | Minutes to provision |
| Risky manual processes | Tested, validated automation |
| Configuration drift | Consistent state enforcement |

### IaC Tools Comparison

| Tool | Approach | Language | State | Best For |
|------|---------|----------|-------|----------|
| **Terraform** | Declarative | HCL | Remote state file | Multi-cloud, most popular |
| **OpenTofu** | Declarative | HCL | Remote state file | Open-source Terraform fork |
| **Pulumi** | Declarative (imperative languages) | Python, TypeScript, Go, C#, Java | Managed/self-hosted | Developers who prefer real programming languages |
| **AWS CloudFormation** | Declarative | JSON/YAML | AWS-managed | AWS-only environments |
| **AWS CDK** | Imperative → CloudFormation | TypeScript, Python, Java, C# | AWS-managed | AWS developers |
| **GCP Deployment Manager** | Declarative | YAML/Jinja/Python | GCP-managed | GCP-only (being superseded) |
| **Azure Bicep** | Declarative | Bicep (DSL) | Azure-managed | Azure-only environments |
| **Azure ARM Templates** | Declarative | JSON | Azure-managed | Azure (legacy, use Bicep instead) |
| **Crossplane** | Declarative | YAML (K8s CRDs) | Kubernetes | K8s-native infrastructure management |

### Terraform Deep Dive

**Terraform Workflow:**
```
Write (.tf files) → Init → Plan → Apply → Destroy (when done)
                      │       │       │
                      ▼       ▼       ▼
              Download   Show     Execute
              providers  what     changes
              & modules  will
                         change
```

**Example Terraform Configuration:**
```hcl
# providers.tf
terraform {
  required_version = ">= 1.5"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  backend "s3" {
    bucket         = "my-terraform-state"
    key            = "prod/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "terraform-locks"
    encrypt        = true
  }
}

provider "aws" {
  region = var.aws_region
}

# variables.tf
variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "environment" {
  description = "Environment name"
  type        = string
}

# main.tf
module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "5.0.0"

  name = "${var.environment}-vpc"
  cidr = "10.0.0.0/16"

  azs             = ["${var.aws_region}a", "${var.aws_region}b", "${var.aws_region}c"]
  private_subnets = ["10.0.1.0/24", "10.0.2.0/24", "10.0.3.0/24"]
  public_subnets  = ["10.0.101.0/24", "10.0.102.0/24", "10.0.103.0/24"]

  enable_nat_gateway = true
  single_nat_gateway = var.environment != "prod"

  tags = {
    Environment = var.environment
    ManagedBy   = "terraform"
  }
}

# outputs.tf
output "vpc_id" {
  description = "VPC ID"
  value       = module.vpc.vpc_id
}
```

**Terraform Best Practices:**
- Use **remote state** (S3, GCS, Azure Blob) with **state locking** (DynamoDB, GCS built-in)
- Use **modules** for reusable infrastructure components
- Use **workspaces** or **directory structure** for environment separation
- Use **terraform plan** in CI, **terraform apply** only after human approval
- Pin provider and module versions
- Use `terraform fmt` and `terraform validate` in CI
- Scan with `tfsec`, `checkov`, or `terrascan` for security issues

## 8.5 Configuration Management

| Tool | Approach | Language | Agent | Best For |
|------|---------|----------|-------|----------|
| **Ansible** | Agentless (SSH/WinRM) | YAML | No | Simple automation, configuration, ad-hoc commands |
| **Chef** | Agent-based | Ruby (DSL) | Yes | Complex configurations, legacy systems |
| **Puppet** | Agent-based | Puppet DSL | Yes | Large enterprises, compliance |
| **SaltStack** | Agent or agentless | YAML | Optional | Speed, large scale, event-driven |

> [!TIP]
> In the cloud-native world, **Ansible** has won for configuration management, but the trend is moving toward **immutable infrastructure** (replace servers instead of configuring them in-place) and **containerization** (configuration baked into images).

**Example Ansible Playbook:**
```yaml
---
- name: Configure web servers
  hosts: webservers
  become: yes
  vars:
    app_port: 8080

  tasks:
    - name: Install required packages
      apt:
        name:
          - nginx
          - python3
          - certbot
        state: present
        update_cache: yes

    - name: Copy nginx configuration
      template:
        src: templates/nginx.conf.j2
        dest: /etc/nginx/sites-available/default
      notify: Restart nginx

    - name: Ensure nginx is running
      service:
        name: nginx
        state: started
        enabled: yes

  handlers:
    - name: Restart nginx
      service:
        name: nginx
        state: restarted
```

## 8.6 Containerization — Docker Deep Dive

### Dockerfile Best Practices

```dockerfile
# Use specific version tags (never :latest in production)
FROM python:3.12-slim AS builder

# Set working directory
WORKDIR /app

# Copy dependency files first (layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# Multi-stage build: production image
FROM python:3.12-slim

# Create non-root user
RUN groupadd -r appuser && useradd -r -g appuser -d /app -s /sbin/nologin appuser

WORKDIR /app

# Copy installed packages from builder
COPY --from=builder /root/.local /root/.local
COPY --chown=appuser:appuser . .

# Environment variables
ENV PATH=/root/.local/bin:$PATH
ENV PYTHONUNBUFFERED=1

# Switch to non-root user
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD curl -f http://localhost:8080/health || exit 1

# Expose port (documentation)
EXPOSE 8080

# Use exec form (signal handling)
ENTRYPOINT ["python"]
CMD ["app.py"]
```

**Docker Best Practices:**

| Practice | Why |
|----------|-----|
| Use multi-stage builds | Smaller final image, no build tools in production |
| Don't run as root | Security (principle of least privilege) |
| Use `.dockerignore` | Exclude unnecessary files (`.git`, `node_modules`, etc.) |
| Pin base image versions | Reproducible builds |
| Use `COPY`, not `ADD` | `ADD` has extra magic (URL fetch, tar extraction) you usually don't want |
| Minimize layers | Combine `RUN` commands where logical |
| Use `--no-cache-dir` for pip | Smaller image |
| Scan images for vulnerabilities | Use Trivy, Snyk, or Grype |

**Essential Docker Commands:**
```bash
# Images
docker build -t myapp:v1 .           # Build image
docker images                         # List images
docker pull nginx:1.25               # Pull image
docker push myregistry/myapp:v1      # Push to registry
docker image prune                    # Remove unused images

# Containers
docker run -d -p 8080:80 --name web nginx:1.25   # Run container
docker ps                                         # List running containers
docker ps -a                                      # List all containers
docker logs -f web                                # Follow logs
docker exec -it web /bin/bash                     # Shell into container
docker stop web                                   # Stop container
docker rm web                                     # Remove container

# Docker Compose
docker compose up -d                  # Start services
docker compose down                   # Stop and remove
docker compose logs -f                # Follow all logs
docker compose ps                     # List services
```

**Docker Compose Example:**
```yaml
# docker-compose.yml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8080:8080"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/myapp
      - REDIS_URL=redis://cache:6379
    depends_on:
      db:
        condition: service_healthy
      cache:
        condition: service_started
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8080/health"]
      interval: 30s
      timeout: 5s
      retries: 3

  db:
    image: postgres:16
    volumes:
      - postgres_data:/var/lib/postgresql/data
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
      - POSTGRES_DB=myapp
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user -d myapp"]
      interval: 10s
      timeout: 5s
      retries: 5

  cache:
    image: redis:7-alpine
    volumes:
      - redis_data:/data

volumes:
  postgres_data:
  redis_data:
```

## 8.7 Container Orchestration — Kubernetes Deep Dive

### Kubernetes Architecture

```
┌─────────────────── Control Plane ─────────────────────────────┐
│                                                                │
│  ┌────────────┐  ┌──────────────┐  ┌────────────────────────┐ │
│  │ API Server │  │  Controller  │  │      Scheduler         │ │
│  │ (kube-     │  │  Manager     │  │ (assigns pods to nodes)│ │
│  │ apiserver) │  │ (reconciles  │  └────────────────────────┘ │
│  │            │  │  desired vs  │                              │
│  └─────┬──────┘  │  actual      │  ┌────────────────────────┐ │
│        │         │  state)      │  │  etcd (distributed     │ │
│        │         └──────────────┘  │  key-value store)      │ │
│        │                           │  (cluster state DB)    │ │
│        │                           └────────────────────────┘ │
└────────┼──────────────────────────────────────────────────────┘
         │
         │ kubelet communicates with API server
         │
┌────────┼──── Worker Node 1 ──────────────────────────────────┐
│        │                                                      │
│  ┌─────┴────┐  ┌────────────┐  ┌──────────────────────────┐  │
│  │ kubelet  │  │ kube-proxy │  │ Container Runtime        │  │
│  │ (node    │  │ (network   │  │ (containerd / CRI-O)     │  │
│  │  agent)  │  │  proxy)    │  │                          │  │
│  └──────────┘  └────────────┘  └──────────────────────────┘  │
│                                                              │
│  ┌──── Pod ─────┐  ┌──── Pod ─────┐  ┌──── Pod ─────┐      │
│  │ Container(s) │  │ Container(s) │  │ Container(s) │      │
│  │ + Volumes    │  │ + Volumes    │  │ + Volumes    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└──────────────────────────────────────────────────────────────┘
```

### Key Kubernetes Objects

| Object | Purpose | Example |
|--------|---------|---------|
| **Pod** | Smallest deployable unit (1+ containers) | A single container running your app |
| **Deployment** | Manages ReplicaSets, rolling updates | Web application with 3 replicas |
| **Service** | Stable network endpoint for pods | ClusterIP, NodePort, LoadBalancer |
| **Ingress** | L7 HTTP routing (hostname/path-based) | Route `api.example.com` to API service |
| **ConfigMap** | Non-sensitive configuration data | App settings, feature flags |
| **Secret** | Sensitive data (base64 encoded) | Passwords, API keys, TLS certs |
| **PersistentVolumeClaim** | Storage request | Database storage |
| **StatefulSet** | Ordered, stable deployment (for stateful apps) | Databases, Kafka, Elasticsearch |
| **DaemonSet** | One pod per node | Log collectors, monitoring agents |
| **Job / CronJob** | Run-to-completion / scheduled tasks | Batch processing, backups |
| **HPA** | Horizontal Pod Autoscaler | Scale pods based on CPU/memory/custom metrics |
| **NetworkPolicy** | Pod-level firewall rules | Restrict traffic between namespaces |
| **Namespace** | Virtual cluster within a cluster | Team/environment separation |
| **ServiceAccount** | Pod identity for RBAC and cloud IAM | Workload Identity for cloud access |

**Example Kubernetes Manifests:**

```yaml
# deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: webapp
  namespace: production
  labels:
    app: webapp
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: webapp
  template:
    metadata:
      labels:
        app: webapp
    spec:
      serviceAccountName: webapp-sa
      containers:
        - name: webapp
          image: myregistry/webapp:v1.2.3
          ports:
            - containerPort: 8080
          resources:
            requests:
              cpu: 250m
              memory: 256Mi
            limits:
              cpu: 500m
              memory: 512Mi
          livenessProbe:
            httpGet:
              path: /healthz
              port: 8080
            initialDelaySeconds: 10
            periodSeconds: 15
          readinessProbe:
            httpGet:
              path: /ready
              port: 8080
            initialDelaySeconds: 5
            periodSeconds: 5
          env:
            - name: DATABASE_URL
              valueFrom:
                secretKeyRef:
                  name: webapp-secrets
                  key: database-url
---
# service.yaml
apiVersion: v1
kind: Service
metadata:
  name: webapp
  namespace: production
spec:
  type: ClusterIP
  selector:
    app: webapp
  ports:
    - port: 80
      targetPort: 8080
---
# ingress.yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: webapp
  namespace: production
  annotations:
    cert-manager.io/cluster-issuer: letsencrypt-prod
spec:
  ingressClassName: nginx
  tls:
    - hosts:
        - app.example.com
      secretName: webapp-tls
  rules:
    - host: app.example.com
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: webapp
                port:
                  number: 80
```

### Kubernetes Ecosystem Tools

| Category | Tool | Purpose |
|----------|------|---------|
| **Package Manager** | Helm | Kubernetes "package manager" — templated YAML charts |
| **GitOps** | Argo CD, Flux | Declarative CD — Git is the source of truth |
| **Service Mesh** | Istio, Linkerd | mTLS, traffic management, observability |
| **Ingress Controller** | NGINX Ingress, Traefik, Envoy Gateway | L7 routing into the cluster |
| **Secrets** | External Secrets Operator, Sealed Secrets, Vault | External secrets management |
| **Policy** | OPA/Gatekeeper, Kyverno | Policy enforcement |
| **Networking** | Calico, Cilium (eBPF) | CNI plugins, network policies |
| **Storage** | Rook-Ceph, Longhorn | Persistent storage orchestration |
| **Monitoring** | Prometheus + Grafana, Datadog | Cluster and application monitoring |
| **Logging** | Loki + Grafana, ELK/EFK Stack | Centralized logging |
| **Local Dev** | Minikube, kind, k3s, Docker Desktop | Run K8s locally |
| **Security** | Falco, kubeaudit, Polaris | Runtime security, compliance |

## 8.8 Observability Stack

### Prometheus + Grafana (Industry Standard Open Source)

```
┌──────────────────────────────────────────────────────────┐
│                 OBSERVABILITY STACK                        │
│                                                          │
│  ┌─────────────────┐    ┌────────────────────────────┐   │
│  │   Applications  │    │       Grafana              │   │
│  │   (expose       │    │  (Dashboards, Alerts,      │   │
│  │    /metrics)     │    │   Visualization)           │   │
│  └────────┬────────┘    └────────────┬───────────────┘   │
│           │ scrape                    │ query             │
│           ▼                          │                   │
│  ┌────────────────┐                  │                   │
│  │  Prometheus    │◀─────────────────┘                   │
│  │  (Metrics DB)  │                                      │
│  │  PromQL query  │                                      │
│  └────────────────┘                                      │
│                                                          │
│  ┌────────────────┐    ┌─────────────────┐               │
│  │  Loki          │◀───│  Promtail /     │               │
│  │  (Log DB)      │    │  Fluentd        │               │
│  └────────┬───────┘    │  (Log shipper)  │               │
│           │            └─────────────────┘               │
│           ▼                                              │
│  ┌────────────────┐                                      │
│  │  Grafana       │    (Logs + Metrics in one UI)        │
│  └────────────────┘                                      │
│                                                          │
│  ┌────────────────┐    ┌─────────────────┐               │
│  │  Tempo / Jaeger│◀───│  OpenTelemetry  │               │
│  │  (Trace DB)    │    │  (Tracing SDK)  │               │
│  └────────────────┘    └─────────────────┘               │
└──────────────────────────────────────────────────────────┘
```

**Prometheus Query Language (PromQL) Examples:**
```promql
# Request rate (per second, averaged over 5 minutes)
rate(http_requests_total[5m])

# Error rate percentage
sum(rate(http_requests_total{status=~"5.."}[5m])) /
sum(rate(http_requests_total[5m])) * 100

# 99th percentile latency
histogram_quantile(0.99, sum(rate(http_request_duration_seconds_bucket[5m])) by (le))

# CPU usage by container
sum(rate(container_cpu_usage_seconds_total[5m])) by (container_name)

# Memory usage percentage
(node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes) / 
node_memory_MemTotal_bytes * 100
```

### OpenTelemetry (OTel)

**OpenTelemetry** is the industry-standard, vendor-neutral framework for collecting telemetry data (traces, metrics, logs).

**Key Components:**
- **SDK**: Instrument your application code
- **Collector**: Receive, process, and export telemetry data
- **Exporters**: Send data to backends (Prometheus, Jaeger, Datadog, Cloud providers, etc.)

## 8.9 Secret Management

| Tool | Type | Best For |
|------|------|----------|
| **HashiCorp Vault** | Self-hosted / HCP Vault (managed) | Multi-cloud, dynamic secrets, PKI, encryption as a service |
| **AWS Secrets Manager** | AWS managed | AWS-native applications |
| **GCP Secret Manager** | GCP managed | GCP-native applications |
| **Azure Key Vault** | Azure managed | Azure-native applications |
| **SOPS (Mozilla)** | File encryption | Encrypting secrets in Git (with KMS) |
| **External Secrets Operator** | Kubernetes operator | Syncing cloud secrets into K8s Secrets |

## 8.10 GitOps

**GitOps** = IaC + merge requests + CI/CD. Git is the **single source of truth** for declarative infrastructure and application configuration.

**GitOps Principles:**
1. **Declarative**: Entire system described declaratively (YAML, HCL)
2. **Versioned and Immutable**: Git stores complete history
3. **Pulled Automatically**: Software agents pull desired state from Git
4. **Continuously Reconciled**: Agents ensure actual state matches desired state

**GitOps Tools:**

| Tool | Approach | Best For |
|------|---------|----------|
| **Argo CD** | Pull-based, UI, K8s-native | Kubernetes deployments (most popular) |
| **Flux** | Pull-based, CLI-focused, K8s-native | Kubernetes (CNCF graduated) |
| **Jenkins X** | CI + CD for K8s | Full CI/CD on Kubernetes |

## 8.11 Platform Engineering

**Platform Engineering** is the discipline of building and maintaining **Internal Developer Platforms (IDPs)** that enable developer self-service.

**Platform Engineering Stack:**

```
┌──────────────────────────────────────────────────────┐
│              Developer Self-Service Portal            │
│         (Backstage, Port, Cortex, Humanitec)          │
├──────────────────────────────────────────────────────┤
│              Service Catalog & Templates              │
│         (Golden paths for creating services)          │
├──────────────────────────────────────────────────────┤
│              CI/CD Pipelines                          │
│         (GitHub Actions, Argo CD, Flux)               │
├──────────────────────────────────────────────────────┤
│              Infrastructure as Code                   │
│         (Terraform, Crossplane, Pulumi)               │
├──────────────────────────────────────────────────────┤
│              Kubernetes / Cloud Infrastructure        │
│         (EKS, GKE, AKS + supporting services)        │
└──────────────────────────────────────────────────────┘
```

---

# 9. Certification Roadmap

## Recommended Certification Path

### Foundational (Start Here)
| Certification | Provider | Focus |
|--------------|----------|-------|
| **CompTIA A+** | CompTIA | Hardware, OS, troubleshooting |
| **CompTIA Network+** | CompTIA | Networking fundamentals |
| **AWS Cloud Practitioner** | AWS | AWS cloud concepts |
| **Google Cloud Digital Leader** | GCP | GCP cloud concepts |
| **Azure Fundamentals (AZ-900)** | Microsoft | Azure cloud concepts |

### Associate Level
| Certification | Provider | Focus |
|--------------|----------|-------|
| **AWS Solutions Architect Associate** | AWS | Designing AWS architectures |
| **AWS SysOps Administrator Associate** | AWS | Operating AWS systems |
| **Google Cloud Associate Cloud Engineer** | GCP | Deploying and managing GCP |
| **Azure Administrator (AZ-104)** | Microsoft | Managing Azure resources |
| **CKA (Certified Kubernetes Administrator)** | CNCF | Kubernetes administration |
| **Terraform Associate** | HashiCorp | Infrastructure as Code with Terraform |
| **CompTIA Security+** | CompTIA | Security fundamentals |

### Professional Level
| Certification | Provider | Focus |
|--------------|----------|-------|
| **AWS Solutions Architect Professional** | AWS | Complex AWS architectures |
| **AWS DevOps Engineer Professional** | AWS | CI/CD, automation on AWS |
| **Google Professional Cloud Architect** | GCP | Designing GCP solutions |
| **Google Professional Cloud DevOps Engineer** | GCP | SRE and DevOps on GCP |
| **Azure Solutions Architect (AZ-305)** | Microsoft | Designing Azure solutions |
| **Azure DevOps Engineer (AZ-400)** | Microsoft | DevOps on Azure |
| **CKS (Certified Kubernetes Security)** | CNCF | Kubernetes security |
| **CKAD (Certified Kubernetes Application Developer)** | CNCF | K8s app development |

---

# 10. Learning Resources

## Books (Essential Reading)

| Book | Author | Topic |
|------|--------|-------|
| *The Phoenix Project* | Gene Kim | DevOps culture (novel) |
| *The Unicorn Project* | Gene Kim | Developer experience (novel) |
| *Accelerate* | Nicole Forsgren, Jez Humble, Gene Kim | DORA metrics, DevOps science |
| *Site Reliability Engineering* | Google | SRE practices (free online at sre.google/books) |
| *The Site Reliability Workbook* | Google | Practical SRE (free online) |
| *Building Secure and Reliable Systems* | Google | Security + reliability (free online) |
| *Designing Data-Intensive Applications* | Martin Kleppmann | Distributed systems |
| *Infrastructure as Code* | Kief Morris | IaC patterns and practices |
| *Kubernetes in Action* | Marko Lukša | Comprehensive K8s guide |
| *The DevOps Handbook* | Gene Kim et al. | DevOps practices |
| *Release It!* | Michael Nygard | Production-ready software patterns |
| *Networking All-in-One For Dummies* | Doug Lowe | Networking fundamentals |
| *TCP/IP Illustrated* | W. Richard Stevens | Deep networking |

## Online Resources

| Resource | URL | Topic |
|----------|-----|-------|
| Google SRE Books | sre.google/books | SRE (free) |
| AWS Well-Architected | aws.amazon.com/architecture/well-architected | AWS best practices |
| GCP Architecture Framework | cloud.google.com/architecture/framework | GCP best practices |
| Azure Well-Architected | learn.microsoft.com/azure/well-architected | Azure best practices |
| Kubernetes Docs | kubernetes.io/docs | Official K8s docs |
| 12-Factor App | 12factor.net | Cloud-native app methodology |
| CNCF Landscape | landscape.cncf.io | Cloud-native ecosystem map |
| Roadmap.sh | roadmap.sh/devops | DevOps learning roadmap |

## Hands-On Practice

| Platform | Description |
|----------|------------|
| **AWS Free Tier** | 12 months of free AWS services |
| **GCP Free Tier** | $300 credit + always-free tier |
| **Azure Free Account** | $200 credit + 12 months free |
| **KillerCoda / Killercoda.com** | Free interactive K8s/Linux labs |
| **Play with Docker** | labs.play-with-docker.com |
| **Play with Kubernetes** | labs.play-with-k8s.com |
| **A Cloud Guru / Pluralsight** | Courses with sandbox environments |
| **Qwiklabs / Cloud Skills Boost** | GCP hands-on labs |
| **AWS Skill Builder** | AWS hands-on labs |
| **Microsoft Learn** | Azure hands-on learning paths |

---

# Conclusion

> [!IMPORTANT]
> **This curriculum is your roadmap, not a destination.** Technology evolves rapidly. The fundamentals (networking, OS, distributed systems) change slowly and are the most valuable investments. Cloud services and tools change frequently — focus on understanding **concepts** over memorizing specific service names.

**Your Learning Strategy:**
1. **Master the fundamentals** — they are the foundation everything else is built on
2. **Pick one cloud provider** to go deep on first (most jobs use 1-2)
3. **Get hands-on** — no amount of reading replaces building
4. **Get certified** — it validates knowledge and opens doors
5. **Build projects** — deploy a full stack app, set up CI/CD, implement monitoring
6. **Contribute to open source** — real-world experience with professional codebases
7. **Never stop learning** — subscribe to SRE/DevOps newsletters, attend conferences

**The SRE/DevOps mindset**: Everything is a system. Systems can be measured, automated, and improved. Your job is to make systems reliable, scalable, and efficient — and to make engineers productive.

---

*Curriculum Version: 1.0 | Last Updated: July 2026*
*Created as a comprehensive training program for aspiring Cloud/SRE/DevOps Engineers*
