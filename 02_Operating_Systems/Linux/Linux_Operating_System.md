# Linux Operating System — Complete Study Notes

> **"Linux is only free if your time has no value." — Jamie Zawinski. And yet, millions of engineers worldwide have proven that mastering Linux is the single most valuable investment of time in their careers.**

---

## Chapter 1: Introduction — The Operating System That Runs the World

### 1.1 What Is Linux?

**Linux** is a free, open-source, Unix-like operating system kernel created by **Linus Torvalds** in 1991. Combined with the **GNU** project's userland tools, compilers, and libraries (started by **Richard Stallman** in 1983), it forms a complete operating system commonly referred to as **GNU/Linux**.

Linux is not just another OS — it is the **dominant operating system** in virtually every computing domain except the desktop:

| Domain | Linux Market Share | Notes |
|---|---|---|
| **World's Top 500 Supercomputers** | 100% | Every single one runs Linux |
| **Cloud Servers** (AWS, GCP, Azure) | ~90%+ | The backbone of the Internet |
| **Smartphones** (Android) | ~72% | Android is built on the Linux kernel |
| **Embedded Systems & IoT** | Majority | Routers, smart TVs, cars, refrigerators |
| **Web Servers** | ~80%+ | Apache, Nginx on Linux power the web |
| **Desktop/Laptop** | ~4% | The one area where Windows dominates |

### 1.2 Key Characteristics

| Feature | Details |
|---|---|
| **Developer** | Community-driven; major contributors: Red Hat/IBM, Google, Intel, Microsoft, Meta, SUSE, Canonical |
| **Original Creator** | **Linus Torvalds** (Finnish-American, born December 28, 1969) |
| **First Release** | Version 0.01 — September 17, 1991 |
| **Kernel Type** | **Monolithic** (with loadable kernel modules for modularity) |
| **License** | GNU General Public License v2 (GPLv2) — free to use, modify, and distribute |
| **Default Shell** | Bash (Bourne Again Shell) — most distributions; Zsh, Fish also popular |
| **Default File System** | ext4 (most distributions); Btrfs, XFS, ZFS also widely used |
| **Source Code** | Fully open — viewable at [kernel.org](https://kernel.org) |

---

## Chapter 2: Linux Architecture — Under the Hood

### 2.1 The Layered Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                       USER APPLICATIONS                          │
│           (Firefox, LibreOffice, Docker, nginx, etc.)            │
├─────────────────────────────────────────────────────────────────┤
│                    GNU SYSTEM LIBRARIES                           │
│              (glibc — GNU C Library; libpthread;                  │
│               libm; libdl; etc.)                                 │
│         ┌──────────────────────────────────────────┐             │
│         │  System Call Interface (POSIX / Linux)    │             │
│         │  open(), read(), write(), fork(), exec(), │             │
│         │  mmap(), ioctl(), socket(), etc.           │             │
│         └──────────────────────────────────────────┘             │
├────────────────────── BOUNDARY ─────────────────────────────────┤
│                                                                  │
│                    LINUX KERNEL (Ring 0)                          │
│                                                                  │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌───────────┐ │
│  │  Process   │  │  Memory    │  │  Virtual   │  │  Network  │ │
│  │  Scheduler │  │  Manager   │  │  File      │  │  Stack    │ │
│  │  (CFS)     │  │  (VM/MMU)  │  │  System    │  │  (TCP/IP) │ │
│  │            │  │            │  │  (VFS)     │  │           │ │
│  └────────────┘  └────────────┘  └────────────┘  └───────────┘ │
│                                                                  │
│  ┌────────────┐  ┌────────────┐  ┌────────────────────────────┐ │
│  │  IPC       │  │  Security  │  │  Device Drivers            │ │
│  │  (Pipes,   │  │  (SELinux, │  │  (Block, Char, Network)    │ │
│  │   Signals, │  │   AppArmor,│  │  ┌──────┐ ┌──────┐ ┌────┐│ │
│  │   Shared   │  │   Caps)    │  │  │ SCSI │ │ USB  │ │NIC ││ │
│  │   Mem,     │  │            │  │  └──────┘ └──────┘ └────┘│ │
│  │   Sockets) │  │            │  │                           │ │
│  └────────────┘  └────────────┘  └────────────────────────────┘ │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │              Loadable Kernel Modules (LKMs)               │   │
│  │    (Drivers and features that can be loaded/unloaded      │   │
│  │     at runtime without rebooting: insmod, rmmod, modprobe)│   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
├─────────────────────────────────────────────────────────────────┤
│                         HARDWARE                                 │
│      (CPU, RAM, Disk/SSD, Network Card, GPU, USB, etc.)         │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 The Linux Kernel — A Monolithic Kernel with Modularity

The Linux kernel is classified as **monolithic** — all kernel services (process management, memory management, file systems, device drivers, networking) run in a single address space in **Ring 0** (supervisor mode). This provides excellent performance because there is no inter-process communication overhead between kernel components.

However, Linux adds **modularity** through **Loadable Kernel Modules (LKMs)**:
- Drivers and features can be compiled as modules (`.ko` files) and loaded into the running kernel on demand — without rebooting
- This gives Linux some of the flexibility of a microkernel while retaining the performance of a monolithic kernel

#### Key Kernel Module Commands

| Command | Function | Example |
|---|---|---|
| `lsmod` | List all currently loaded kernel modules | `lsmod` |
| `modinfo` | Show information about a module | `modinfo ext4` |
| `insmod` | Insert a module into the kernel (by path) | `insmod /path/to/module.ko` |
| `rmmod` | Remove a module from the kernel | `rmmod module_name` |
| `modprobe` | Insert a module with automatic dependency resolution | `modprobe bluetooth` |
| `modprobe -r` | Remove a module with dependency handling | `modprobe -r bluetooth` |

### 2.3 Ring 0 Operations — Kernel Mode

When the kernel executes, it runs in **Ring 0** (the most privileged CPU mode), giving it:
- Direct access to all physical memory
- Direct access to all I/O ports and hardware registers
- The ability to execute privileged CPU instructions (e.g., `cli`/`sti` to disable/enable interrupts, `hlt` to halt the CPU, `mov` to/from control registers)
- Control over the Memory Management Unit (MMU) for virtual-to-physical address translation

**User-space processes** run in **Ring 3** and cannot perform any of these operations directly. They must request kernel services through **system calls**.

### 2.4 System Calls (POSIX / Linux)

System calls are the interface between user-space programs and the kernel. Linux implements over 400 system calls, following the POSIX standard with Linux-specific extensions.

#### Common System Calls

| System Call | Category | Purpose | Example Usage |
|---|---|---|---|
| `open()` | File I/O | Open a file | `fd = open("/etc/hosts", O_RDONLY)` |
| `read()` | File I/O | Read data from a file descriptor | `read(fd, buffer, 1024)` |
| `write()` | File I/O | Write data to a file descriptor | `write(fd, "Hello", 5)` |
| `close()` | File I/O | Close a file descriptor | `close(fd)` |
| `stat()` | File I/O | Get file metadata (size, permissions, timestamps) | `stat("/etc/hosts", &statbuf)` |
| `fork()` | Process | Create a child process (copy of the parent) | `pid = fork()` |
| `exec()` | Process | Replace current process with a new program | `execve("/bin/ls", args, env)` |
| `wait()` | Process | Wait for a child process to finish | `wait(&status)` |
| `exit()` | Process | Terminate the calling process | `exit(0)` |
| `kill()` | Signal | Send a signal to a process | `kill(pid, SIGTERM)` |
| `pipe()` | IPC | Create a pipe for inter-process communication | `pipe(fds)` |
| `socket()` | Network | Create a network socket | `socket(AF_INET, SOCK_STREAM, 0)` |
| `connect()` | Network | Connect to a remote socket | `connect(sockfd, &addr, addrlen)` |
| `mmap()` | Memory | Map files or devices into memory | `mmap(NULL, len, PROT_READ, MAP_PRIVATE, fd, 0)` |
| `brk()` / `sbrk()` | Memory | Change data segment size (heap allocation) | `brk(new_addr)` |
| `ioctl()` | Device | Device-specific control operations | `ioctl(fd, TIOCGWINSZ, &ws)` |

#### The System Call Path (Linux x86-64)

```
User Application (Ring 3)
    │
    ▼
glibc wrapper function (e.g., open())
    │
    ▼
Loads syscall number into RAX register
Loads arguments into RDI, RSI, RDX, R10, R8, R9
Executes SYSCALL instruction
    │
    ▼
───── Ring 3 → Ring 0 transition (CPU hardware) ─────
    │
    ▼
Kernel entry point: entry_SYSCALL_64
    │
    ▼
sys_call_table[RAX] → dispatches to the specific
handler (e.g., sys_open → do_sys_open)
    │
    ▼
Kernel performs the operation
    │
    ▼
───── Ring 0 → Ring 3 transition (SYSRET instruction) ─────
    │
    ▼
Return value placed in RAX register
    │
    ▼
glibc checks return value; sets errno on failure
    │
    ▼
Application receives the result
```

---

## Chapter 3: Process Management in Linux

### 3.1 Processes — The Fundamental Unit

In Linux, **everything runs as a process**. Every command you type, every application you launch, every daemon serving network requests — each is a process with its own:
- **PID** (Process ID) — unique identifier
- **PPID** (Parent PID) — the PID of the process that created it
- **UID/GID** — User and Group ownership (determines permissions)
- **Address space** — private virtual memory
- **File descriptors** — open files, pipes, sockets
- **Signal handlers** — how the process responds to signals
- **Environment variables** — inherited from the parent

### 3.2 The Process Lifecycle

```
                        fork()
Parent Process ─────────────────→ Child Process (copy of parent)
                                        │
                                   exec() (optional)
                                        │
                                        ▼
                                  New Program Image
                                  (replaces child's code)
                                        │
                                   Execution
                                        │
                                   exit(status)
                                        │
                                        ▼
                                  ZOMBIE state
                                  (waits for parent to
                                   collect exit status)
                                        │
                                   Parent calls wait()
                                        │
                                        ▼
                                  Process removed from
                                  process table (reaped)
```

### 3.3 Process States

| State | Symbol (ps) | Description |
|---|---|---|
| **Running** | `R` | Currently executing on a CPU or in the run queue |
| **Sleeping (Interruptible)** | `S` | Waiting for an event (I/O, signal); can be woken by a signal |
| **Sleeping (Uninterruptible)** | `D` | Waiting for I/O completion; cannot be interrupted (e.g., waiting for disk) |
| **Stopped** | `T` | Stopped by a signal (`SIGSTOP`, `SIGTSTP`); can be resumed with `SIGCONT` |
| **Zombie** | `Z` | Process has exited, but parent hasn't collected its exit status via `wait()` |
| **Dead** | `X` | Process being removed from the process table (transient; you rarely see this) |

### 3.4 init/systemd — PID 1

The **first process** started by the kernel after booting is the **init** process (PID 1). On modern Linux distributions, this is **systemd**:

| Init System | Description | Distributions |
|---|---|---|
| **SysVinit** | Traditional sequential init; uses shell scripts in `/etc/init.d/` | Older Debian, RHEL 5/6 |
| **Upstart** | Event-based init; developed by Canonical | Ubuntu 9.10–14.10 |
| **systemd** | Modern init; parallel startup, dependency management, socket activation, journal logging | Ubuntu 15.04+, Fedora 15+, RHEL 7+, Debian 8+, Arch, SUSE |

#### Essential systemctl Commands (systemd)

| Command | Purpose |
|---|---|
| `systemctl start sshd` | Start the SSH daemon |
| `systemctl stop sshd` | Stop the SSH daemon |
| `systemctl restart sshd` | Restart the SSH daemon |
| `systemctl enable sshd` | Enable SSH to start at boot |
| `systemctl disable sshd` | Disable SSH from starting at boot |
| `systemctl status sshd` | Show status and recent log entries for SSH |
| `systemctl list-units --type=service` | List all loaded services |
| `systemctl list-unit-files --type=service` | List all installed service unit files |
| `systemctl daemon-reload` | Reload systemd after modifying unit files |
| `journalctl -u sshd -f` | Follow (tail) the logs for the SSH service |
| `journalctl -b` | Show all logs since the last boot |
| `journalctl --since "1 hour ago"` | Show logs from the last hour |

### 3.5 Threads in Linux

Linux treats threads as **lightweight processes** (LWPs). A thread shares the parent process's:
- Address space (memory)
- File descriptors
- Signal handlers

But has its own:
- Thread ID (TID)
- Stack
- CPU register state
- Scheduling priority

Linux implements threads using the `clone()` system call with specific flags to control sharing.

The threading library used in modern Linux is **NPTL** (Native POSIX Threads Library), part of glibc.

### 3.6 CPU Scheduling — The Completely Fair Scheduler (CFS)

Linux uses the **Completely Fair Scheduler (CFS)** as its default scheduler (since kernel 2.6.23, 2007). CFS uses a **red-black tree** data structure and the concept of **virtual runtime** to ensure fair CPU distribution.

#### How CFS Works
1. Each runnable task has a **vruntime** (virtual runtime) that tracks how much CPU time it has received, weighted by its priority (nice value).
2. CFS always picks the task with the **smallest vruntime** to run next — i.e., the task that has received the least CPU time.
3. When a task runs, its vruntime increases. When it catches up with others, it gets preempted.
4. Higher-priority tasks (lower nice value) have their vruntime increase **slower**, so they get more CPU time.

#### Nice Values and Priority

| Nice Value | Priority | Meaning |
|---|---|---|
| -20 | Highest | Most favorable scheduling (root only) |
| 0 | Default | Normal priority |
| +19 | Lowest | Least favorable scheduling |

```bash
# Run a command with modified nice value
nice -n 10 ./cpu_intensive_task

# Change the nice value of a running process
renice -n -5 -p 12345

# View process priorities
ps -eo pid,ni,pri,comm --sort=-pri
```

#### Real-Time Scheduling
Linux also supports POSIX real-time scheduling policies:
- **SCHED_FIFO:** First-In, First-Out; highest priority task runs until it voluntarily yields or blocks
- **SCHED_RR:** Round-Robin; like FIFO but with a time quantum for rotation among same-priority tasks
- **SCHED_DEADLINE:** Earliest Deadline First; guarantees task completion by a specified deadline

```bash
# Run a task with real-time FIFO scheduling at priority 50
chrt -f 50 ./realtime_task

# Run with round-robin scheduling
chrt -r 30 ./realtime_task
```

### 3.7 Essential Process Management Commands

| Command | Purpose | Example |
|---|---|---|
| `ps aux` | List all processes with detailed info | `ps aux \| grep nginx` |
| `ps -ef` | List all processes (full format) | `ps -ef --forest` (tree view) |
| `top` | Real-time process monitor | `top` (press `1` for per-core CPU) |
| `htop` | Enhanced interactive process monitor | `htop` (requires installation) |
| `kill PID` | Send SIGTERM to a process | `kill 12345` |
| `kill -9 PID` | Send SIGKILL (forceful) | `kill -9 12345` |
| `killall name` | Kill all processes by name | `killall firefox` |
| `pgrep name` | Find PID by process name | `pgrep -la sshd` |
| `pstree` | Display process tree | `pstree -p` |
| `nohup cmd &` | Run command immune to hangup | `nohup ./script.sh &` |
| `bg` / `fg` | Background/foreground job control | `bg %1` / `fg %1` |
| `jobs` | List background jobs | `jobs -l` |
| `/proc/PID/` | Virtual filesystem with process details | `cat /proc/1/status` |
| `strace cmd` | Trace system calls made by a command | `strace -e trace=open ls` |
| `lsof` | List open files (by process) | `lsof -p 12345` |

### 3.8 Signals

Signals are asynchronous notifications sent to processes:

| Signal | Number | Default Action | Purpose |
|---|---|---|---|
| `SIGHUP` | 1 | Terminate | Hangup; often used to reload config |
| `SIGINT` | 2 | Terminate | Interrupt from keyboard (Ctrl+C) |
| `SIGQUIT` | 3 | Core dump | Quit from keyboard (Ctrl+\) |
| `SIGKILL` | 9 | Terminate | **Cannot be caught or ignored** — forced kill |
| `SIGTERM` | 15 | Terminate | Graceful termination request (default for `kill`) |
| `SIGSTOP` | 19 | Stop | **Cannot be caught or ignored** — pauses process |
| `SIGCONT` | 18 | Continue | Resume a stopped process |
| `SIGCHLD` | 17 | Ignore | Child process terminated or stopped |
| `SIGSEGV` | 11 | Core dump | Segmentation fault (invalid memory access) |
| `SIGPIPE` | 13 | Terminate | Write to a pipe with no reader |

---

## Chapter 4: Memory Management in Linux

### 4.1 Virtual Memory Architecture

Every Linux process operates in its own **virtual address space**:

| Architecture | Virtual Address Space |
|---|---|
| 32-bit | 4 GB total (3 GB user / 1 GB kernel by default) |
| 64-bit | 128 TB user / 128 TB kernel (current x86-64 implementations) |

#### Process Memory Layout (x86-64)

```
High Address
┌──────────────────────────┐ 0x7FFF_FFFF_FFFF (User space top)
│         Stack            │ ← Grows downward
│   (Local variables,      │
│    function call frames)  │
├──────────────────────────┤
│           ↓              │
│    (Unmapped gap)        │
│           ↑              │
├──────────────────────────┤
│  Memory-Mapped Segment   │ ← Shared libraries, mmap() allocations
│  (libc.so, libpthread.so)│
├──────────────────────────┤
│           ↑              │
│         Heap             │ ← Grows upward (malloc, calloc)
├──────────────────────────┤
│         BSS              │ ← Uninitialized global/static variables (zeroed)
├──────────────────────────┤
│         Data             │ ← Initialized global/static variables
├──────────────────────────┤
│         Text (Code)      │ ← Executable machine instructions (read-only)
└──────────────────────────┘ 0x0000_0040_0000 (typical start)
Low Address
```

### 4.2 Paging

- Linux uses **4 KB pages** (default) with support for **huge pages** (2 MB or 1 GB) for performance-sensitive workloads (databases, VMs).
- The kernel maintains a **page table** per process, mapping virtual pages to physical frames.
- Modern x86-64 uses a **4-level or 5-level page table** hierarchy (PGD → P4D → PUD → PMD → PTE).
- **Transparent Huge Pages (THP):** The kernel can automatically use huge pages when beneficial, without application changes.

### 4.3 Swap Space

When physical RAM is full, the kernel moves inactive pages to **swap space** on disk:

| Type | Description |
|---|---|
| **Swap Partition** | A dedicated disk partition used exclusively for swap (faster, traditional) |
| **Swap File** | A regular file on an existing filesystem used as swap (more flexible) |

```bash
# Check swap usage
free -h
swapon --show
cat /proc/swaps

# Create and enable a swap file
sudo fallocate -l 4G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile

# Make permanent (add to /etc/fstab)
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab

# Adjust swappiness (0 = avoid swap, 100 = aggressively swap)
cat /proc/sys/vm/swappiness          # View current (default: 60)
sudo sysctl vm.swappiness=10         # Set temporarily
# For permanent: add vm.swappiness=10 to /etc/sysctl.conf
```

### 4.4 Memory Protection

Linux enforces memory isolation through:
- **Per-process page tables:** Each process has its own address space; one process cannot access another's memory
- **Read/Write/Execute permissions per page:** The NX (No-Execute) bit prevents code execution from data pages
- **ASLR (Address Space Layout Randomization):** Randomizes the locations of stack, heap, libraries, and executable in memory
- **Stack canaries:** GCC inserts guard values on the stack to detect buffer overflow attacks
- **Copy-on-Write (COW):** After `fork()`, parent and child share the same physical pages (read-only). A page is duplicated only when one of them tries to write to it.

### 4.5 OOM Killer

When the system runs completely out of memory (RAM and swap), the kernel's **Out-Of-Memory (OOM) Killer** activates. It selects and kills the process with the highest "badness score" (based on memory usage, process age, and other factors) to free memory and prevent a total system crash.

```bash
# Check OOM killer logs
dmesg | grep -i "oom"
journalctl -k | grep -i "oom"

# View a process's OOM score
cat /proc/PID/oom_score

# Protect a critical process from being OOM-killed
echo -1000 > /proc/PID/oom_score_adj
```

### 4.6 Memory Monitoring Commands

| Command | Purpose |
|---|---|
| `free -h` | Display RAM and swap usage in human-readable format |
| `vmstat 1` | Virtual memory statistics (every 1 second) — shows swapping, I/O, CPU |
| `cat /proc/meminfo` | Detailed kernel memory statistics |
| `top` / `htop` | Per-process memory (RES, VIRT, SHR) |
| `pmap PID` | Display memory map of a specific process |
| `smem` | Report memory usage with PSS (Proportional Set Size) — accounts for shared memory |
| `valgrind` | Detect memory leaks in applications (developer tool) |
| `/proc/PID/status` | Detailed memory stats for a specific process |

---

## Chapter 5: File Systems in Linux

### 5.1 The Linux Filesystem Hierarchy (FHS)

Linux uses a single **unified directory tree** rooted at `/` (the root directory). Everything — files, directories, devices, processes — is represented as a file.

```
/                           ← Root directory (the top of everything)
├── bin/                    ← Essential user command binaries (ls, cp, cat)
├── sbin/                   ← Essential system binaries (mount, fdisk, init)
├── boot/                   ← Bootloader files, kernel images (vmlinuz, initramfs)
├── dev/                    ← Device files (block devices, character devices)
│   ├── sda                 ← First SCSI/SATA disk
│   ├── tty0                ← First terminal
│   └── null                ← Null device (discards all input)
├── etc/                    ← System-wide configuration files
│   ├── fstab               ← Filesystem mount table
│   ├── passwd              ← User account information
│   ├── shadow              ← Encrypted passwords (root-only)
│   ├── hostname            ← System hostname
│   ├── resolv.conf         ← DNS resolver configuration
│   └── ssh/                ← SSH server configuration
├── home/                   ← User home directories
│   └── vinay/              ← Home directory for user "vinay"
├── lib/ (lib64/)           ← Shared libraries needed by /bin and /sbin
├── media/                  ← Mount points for removable media (USB, CD)
├── mnt/                    ← Temporary mount points
├── opt/                    ← Optional/third-party software packages
├── proc/                   ← Virtual filesystem — kernel and process info
│   ├── cpuinfo             ← CPU details
│   ├── meminfo             ← Memory details
│   ├── 1/                  ← Info about PID 1 (init/systemd)
│   └── sys/                ← Tunable kernel parameters
├── root/                   ← Home directory of the root user
├── run/                    ← Runtime data (PID files, sockets) — tmpfs
├── srv/                    ← Data served by the system (web server files, FTP)
├── sys/                    ← Virtual filesystem — device and kernel information (sysfs)
├── tmp/                    ← Temporary files (cleared on reboot)
├── usr/                    ← Secondary hierarchy (user programs, libraries, docs)
│   ├── bin/                ← Non-essential user binaries
│   ├── lib/                ← Libraries for /usr/bin
│   ├── local/              ← Locally compiled software
│   └── share/              ← Architecture-independent data (man pages, icons)
└── var/                    ← Variable data (logs, caches, mail spools)
    ├── log/                ← System and application logs
    │   ├── syslog          ← Main system log (Debian/Ubuntu)
    │   ├── messages        ← Main system log (RHEL/CentOS)
    │   └── auth.log        ← Authentication logs
    ├── cache/              ← Application caches
    └── spool/              ← Print queues, mail queues
```

### 5.2 Linux File Systems

| File System | Full Name | Key Features | Use Case |
|---|---|---|---|
| **ext4** | Fourth Extended File System | Journaling, extents, 1 EB max volume, 16 TB max file, backward compatible with ext2/ext3 | Default on most Linux distros |
| **XFS** | X File System | Excellent for large files, high-throughput I/O, parallel I/O, online defragmentation | Enterprise servers, databases, media |
| **Btrfs** | B-tree File System | Copy-on-write, snapshots, checksums, RAID, online resize, subvolumes | SUSE default; advanced storage needs |
| **ZFS** | Zettabyte File System | Enterprise-grade: checksums, dedup, compression, snapshots, RAID-Z (originally Sun/Oracle) | NAS, storage servers (via OpenZFS) |
| **F2FS** | Flash-Friendly File System | Optimized for NAND flash (SSDs, eMMC, SD cards) | Android devices, embedded systems |
| **tmpfs** | Temporary File System | Resides in RAM; extremely fast; contents lost on reboot | `/tmp`, `/run`, shared memory |
| **proc** | Process File System | Virtual filesystem; provides kernel/process info as files | `/proc` — kernel and process info |
| **sysfs** | System File System | Virtual filesystem; exposes kernel objects (devices, drivers) | `/sys` — hardware and driver info |

### 5.3 Inodes — The Internal File Identity

Every file in Linux is represented by an **inode** (index node). The inode stores all metadata about the file **except the filename**:

| Inode Contains | Does NOT Contain |
|---|---|
| File type (regular, directory, symlink, device, socket, pipe) | File name |
| Ownership (UID, GID) | File content |
| Permissions (rwxrwxrwx) | |
| Timestamps (atime, mtime, ctime) | |
| Size | |
| Link count (number of hard links) | |
| Pointers to data blocks on disk | |

```bash
# View inode information
ls -li                    # List files with inode numbers
stat filename             # Detailed inode information
df -i                     # Show inode usage per filesystem
```

### 5.4 Linux Permissions Model

Every file has three permission sets for three categories of users:

```
-rwxr-x---  1  vinay  developers  4096  Oct 15 10:30  script.sh
│├─┤├─┤├─┤     │      │
│ │  │  │      │      └── Group owner
│ │  │  │      └── User owner
│ │  │  └── Other (everyone else): --- (no permissions)
│ │  └── Group: r-x (read + execute)
│ └── User/Owner: rwx (read + write + execute)
└── File type: - (regular file), d (directory), l (symlink)
```

| Permission | File Meaning | Directory Meaning | Numeric |
|---|---|---|---|
| `r` (read) | Can read the file content | Can list directory contents (`ls`) | 4 |
| `w` (write) | Can modify the file | Can create/delete files in the directory | 2 |
| `x` (execute) | Can run the file as a program | Can enter the directory (`cd`) | 1 |

#### Special Permissions

| Permission | Numeric | Effect |
|---|---|---|
| **SUID** (Set User ID) | 4000 | File executes with the **owner's** permissions (e.g., `/usr/bin/passwd` runs as root) |
| **SGID** (Set Group ID) | 2000 | File executes with the **group's** permissions; on directories, new files inherit the directory's group |
| **Sticky Bit** | 1000 | On directories, only the file owner (or root) can delete files — even if others have write permission (e.g., `/tmp`) |

#### Permission Commands

```bash
# Change permissions (symbolic)
chmod u+x script.sh        # Add execute for user
chmod go-w file.txt         # Remove write for group and others
chmod a+r file.txt          # Add read for all

# Change permissions (numeric)
chmod 755 script.sh         # rwxr-xr-x
chmod 644 file.txt          # rw-r--r--
chmod 4755 /usr/bin/passwd  # SUID + rwxr-xr-x

# Change ownership
chown vinay:developers file.txt
chown -R vinay:developers /project/     # Recursive

# View Access Control Lists (advanced permissions)
getfacl filename
setfacl -m u:john:rw filename
```

### 5.5 File System Management Commands

| Command | Purpose | Example |
|---|---|---|
| `df -h` | Disk usage of mounted filesystems | `df -hT` (include filesystem type) |
| `du -sh dir/` | Disk usage of a directory | `du -sh /var/log/` |
| `mount` | Mount a filesystem | `mount /dev/sdb1 /mnt/usb` |
| `umount` | Unmount a filesystem | `umount /mnt/usb` |
| `lsblk` | List block devices | `lsblk -f` (show filesystem types) |
| `fdisk` | Partition management (MBR) | `fdisk /dev/sda` |
| `parted` | Partition management (GPT + MBR) | `parted /dev/sda print` |
| `mkfs.ext4` | Create an ext4 filesystem | `mkfs.ext4 /dev/sdb1` |
| `fsck` | Filesystem check and repair | `fsck /dev/sdb1` (unmount first!) |
| `blkid` | Show block device attributes (UUID, type) | `blkid /dev/sda1` |
| `findmnt` | Show mounted filesystems in tree form | `findmnt` |
| `/etc/fstab` | Filesystem mount table (persistent mounts) | Defines what mounts at boot |

---

## Chapter 6: The Shell — Bash and Beyond

### 6.1 What Is the Shell?

The shell is a **command-line interpreter** — it reads commands typed by the user, interprets them, and passes them to the kernel for execution. It is also a **programming language** — you can write shell scripts (sequences of commands) that automate complex tasks.

### 6.2 Popular Linux Shells

| Shell | Description | Default On |
|---|---|---|
| **Bash** | Bourne Again Shell; most widely used; feature-rich; POSIX-compliant + extensions | Most Linux distros |
| **Zsh** | Z Shell; powerful completion, theming (Oh My Zsh), spelling correction | macOS (since Catalina) |
| **Fish** | Friendly Interactive Shell; autosuggestions, web-based config, user-friendly | None (installed separately) |
| **Dash** | Debian Almquist Shell; minimal POSIX shell; very fast | Ubuntu (as `/bin/sh`) |
| **Ksh** | Korn Shell; developed at Bell Labs; influenced by both Bourne Shell and C Shell | Some commercial UNIX |

### 6.3 Essential Bash Commands Reference

#### Navigation and File Operations
| Command | Purpose | Example |
|---|---|---|
| `pwd` | Print working directory | `pwd` |
| `ls -la` | List files with details + hidden | `ls -la /etc/` |
| `cd` | Change directory | `cd /var/log` |
| `cp` | Copy files/directories | `cp -r source/ dest/` |
| `mv` | Move/rename | `mv old.txt new.txt` |
| `rm` | Remove files | `rm -rf directory/` (use with caution!) |
| `mkdir -p` | Create directories (including parents) | `mkdir -p /opt/app/config` |
| `find` | Search for files | `find / -name "*.conf" -type f` |
| `locate` | Fast file search (uses database) | `locate nginx.conf` |
| `grep` | Search text patterns | `grep -rni "error" /var/log/` |
| `head` / `tail` | View beginning/end of files | `tail -f /var/log/syslog` |
| `cat` / `less` / `more` | View file contents | `less /etc/passwd` |
| `wc` | Word/line/byte count | `wc -l /etc/passwd` |
| `sort` | Sort lines | `sort -k2 -n data.txt` |
| `uniq` | Remove duplicates | `sort file.txt \| uniq -c` |
| `awk` | Pattern processing language | `awk -F: '{print $1}' /etc/passwd` |
| `sed` | Stream editor | `sed 's/old/new/g' file.txt` |
| `tar` | Archive files | `tar -czf archive.tar.gz dir/` |
| `ln -s` | Create symbolic link | `ln -s /opt/app/current /opt/app/v2` |

#### System Information
| Command | Purpose |
|---|---|
| `uname -a` | Kernel name, version, architecture |
| `hostnamectl` | Hostname and OS info |
| `uptime` | System uptime and load averages |
| `whoami` | Current username |
| `id` | Current user's UID, GID, groups |
| `last` | Login history |
| `dmesg` | Kernel ring buffer messages |
| `lscpu` | CPU architecture information |
| `lsusb` | List USB devices |
| `lspci` | List PCI devices |

#### Networking
| Command | Purpose |
|---|---|
| `ip addr` / `ip a` | Show IP addresses (replaces `ifconfig`) |
| `ip route` | Show routing table |
| `ss -tulnp` | Show listening ports (replaces `netstat`) |
| `ping` | Test connectivity |
| `traceroute` | Trace packet route |
| `dig` / `nslookup` | DNS lookup |
| `curl` / `wget` | HTTP requests / file download |
| `iptables` / `nftables` | Firewall rules |
| `firewall-cmd` | firewalld management (RHEL/CentOS) |
| `ufw` | Uncomplicated Firewall (Ubuntu) |

#### Package Management
| Distribution Family | Install | Update | Remove | Search |
|---|---|---|---|---|
| **Debian/Ubuntu** (APT) | `apt install pkg` | `apt update && apt upgrade` | `apt remove pkg` | `apt search keyword` |
| **RHEL/Fedora** (DNF) | `dnf install pkg` | `dnf update` | `dnf remove pkg` | `dnf search keyword` |
| **Arch** (pacman) | `pacman -S pkg` | `pacman -Syu` | `pacman -R pkg` | `pacman -Ss keyword` |
| **SUSE** (zypper) | `zypper install pkg` | `zypper update` | `zypper remove pkg` | `zypper search keyword` |

### 6.4 I/O Redirection and Pipes

| Operator | Function | Example |
|---|---|---|
| `>` | Redirect stdout to file (overwrite) | `ls > filelist.txt` |
| `>>` | Redirect stdout to file (append) | `echo "line" >> log.txt` |
| `2>` | Redirect stderr to file | `cmd 2> errors.txt` |
| `2>&1` | Redirect stderr to stdout | `cmd > all_output.txt 2>&1` |
| `<` | Redirect file to stdin | `sort < unsorted.txt` |
| `\|` | Pipe stdout of one command to stdin of another | `ps aux \| grep nginx \| wc -l` |
| `tee` | Read stdin and write to both stdout and file | `cmd \| tee output.txt` |

---

## Chapter 7: Linux Network Stack

### 7.1 Network Architecture

```
┌──────────────────────────────────────────┐
│       Applications (HTTP, SSH, DNS)      │  ← User Space
│       (nginx, sshd, bind)                │
├──────────────────────────────────────────┤
│       Socket API (BSD Sockets)           │
│       socket(), bind(), listen(),        │
│       accept(), connect(), send(),       │
│       recv()                             │
├──────────────────────────────────────────┤
│       Transport Layer                    │  ← Kernel Space
│       ┌───────────┬──────────────┐       │
│       │    TCP    │     UDP      │       │
│       └───────────┴──────────────┘       │
├──────────────────────────────────────────┤
│       Network Layer                      │
│       ┌───────────┬──────────────┐       │
│       │   IPv4    │    IPv6      │       │
│       ├───────────┴──────────────┤       │
│       │    Netfilter / iptables  │       │
│       │    (packet filtering,    │       │
│       │     NAT, firewalling)    │       │
│       └──────────────────────────┘       │
├──────────────────────────────────────────┤
│       Network Device Drivers             │
│       (e1000, ixgbe, iwlwifi, etc.)      │
├──────────────────────────────────────────┤
│       Network Interface Card (NIC)       │  ← Hardware
└──────────────────────────────────────────┘
```

### 7.2 Network Configuration (Modern)

Modern Linux uses **NetworkManager** (desktop) or **systemd-networkd** (servers) for network management, with the `ip` command suite (iproute2) replacing older tools like `ifconfig`, `route`, and `netstat`.

```bash
# Show all network interfaces and IP addresses
ip addr show

# Add an IP address to an interface
ip addr add 192.168.1.100/24 dev eth0

# Set interface up/down
ip link set eth0 up
ip link set eth0 down

# Show routing table
ip route show

# Add a default gateway
ip route add default via 192.168.1.1

# DNS configuration
cat /etc/resolv.conf
systemd-resolve --status    # systemd-resolved
```

---

## Chapter 8: Linux Distributions — The Ecosystem

### 8.1 What Is a Distribution?

The Linux **kernel** alone is not a usable OS. A **distribution (distro)** packages the kernel with:
- Shell (Bash, Zsh)
- GNU utilities (coreutils, grep, sed, awk)
- C library (glibc or musl)
- Package manager (apt, dnf, pacman)
- Init system (systemd, OpenRC)
- Desktop environment (GNOME, KDE, Xfce) — for desktop distros
- Installer
- Default applications

### 8.2 Major Distribution Families

```
              ┌──────────────────────────────────────┐
              │           Debian (1993)               │
              │   The "Universal Operating System"    │
              └───────────────┬──────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              │               │               │
        Ubuntu (2004)    Linux Mint     Kali Linux
        (Canonical)     (Clem Lefebvre) (Offensive Sec)
              │
     ┌────────┼────────┐
     │        │        │
  Kubuntu  Xubuntu  Lubuntu
  (KDE)    (Xfce)   (LXQt)


              ┌──────────────────────────────────────┐
              │          Red Hat Linux (1995)          │
              │    (became RHEL in 2003)               │
              └───────────────┬──────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              │               │               │
          Fedora         CentOS Stream    Rocky Linux
       (Cutting-edge)   (Upstream for    AlmaLinux
                         RHEL)           (RHEL clones)


              ┌──────────────────────────────────────┐
              │         Arch Linux (2002)              │
              │    "Keep It Simple, Stupid"            │
              └───────────────┬──────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              │               │               │
           Manjaro      EndeavourOS      SteamOS
         (User-friendly  (Arch made     (Valve, for
          Arch)           accessible)    Steam Deck)


              ┌──────────────────────────────────────┐
              │           SUSE (1994)                  │
              └───────────────┬──────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              │                               │
       openSUSE Tumbleweed         SUSE Linux Enterprise
       (Rolling release)           Server (SLES)


              ┌──────────────────────────────────────┐
              │         Independent Distros            │
              │  Gentoo, Void, Slackware, Alpine,      │
              │  NixOS, Guix                           │
              └──────────────────────────────────────┘
```

### 8.3 Choosing a Distribution

| Use Case | Recommended Distribution | Reason |
|---|---|---|
| **Linux beginner (desktop)** | Ubuntu, Linux Mint | User-friendly, huge community, extensive documentation |
| **Developer workstation** | Fedora, Ubuntu, Arch | Cutting-edge packages, strong tooling support |
| **Enterprise server** | RHEL, Ubuntu Server, SLES | Commercial support, long-term stability, security patches |
| **Free RHEL clone** | Rocky Linux, AlmaLinux | Binary-compatible with RHEL; free |
| **Containers / Cloud** | Alpine Linux | Extremely small footprint (~5 MB base image) |
| **Security / Penetration testing** | Kali Linux | Pre-loaded with 600+ security tools |
| **Power user / Customizer** | Arch Linux, Gentoo | Build your own system from the ground up |
| **Embedded / IoT** | Yocto, Buildroot, Alpine | Minimal, customizable, small footprint |

---

## Chapter 9: Security in Linux

### 9.1 User and Group Model

Linux uses a **multi-user security model**:
- Every file is owned by a **user** and a **group**
- Every process runs as a **user** with specific **group memberships**
- The **root** user (UID 0) has unrestricted access to the entire system

```bash
# Add a user
useradd -m -s /bin/bash vinay

# Set password
passwd vinay

# Add user to a group
usermod -aG sudo vinay      # Ubuntu (add to sudo group)
usermod -aG wheel vinay     # RHEL/Fedora (add to wheel group)

# View user info
id vinay
cat /etc/passwd | grep vinay
```

### 9.2 sudo — Controlled Privilege Escalation

Instead of logging in as root (dangerous!), Linux uses `sudo` (Super User DO) to temporarily elevate a normal user's privileges for a specific command.

```bash
# Run a command as root
sudo systemctl restart nginx

# Edit the sudoers file (ALWAYS use visudo!)
sudo visudo

# Example sudoers entry:
# vinay ALL=(ALL:ALL) ALL
# Meaning: user "vinay" on ALL hosts, as ALL users, can run ALL commands
```

### 9.3 Mandatory Access Control (MAC)

Beyond traditional file permissions (Discretionary Access Control / DAC), Linux offers MAC frameworks:

| Framework | Description | Distribution |
|---|---|---|
| **SELinux** | Security-Enhanced Linux; developed by NSA; labels every process, file, port with a security context; enforces mandatory policies | RHEL, CentOS, Fedora (default) |
| **AppArmor** | Application Armor; path-based MAC; simpler than SELinux; profiles restrict program capabilities | Ubuntu, SUSE (default) |

```bash
# SELinux status
getenforce               # Enforcing, Permissive, or Disabled
sestatus                 # Detailed SELinux status

# AppArmor status
aa-status                # Show AppArmor profiles and their status
```

### 9.4 Firewall Management

| Tool | Backend | Distribution |
|---|---|---|
| `ufw` | iptables/nftables | Ubuntu |
| `firewall-cmd` (firewalld) | nftables | RHEL, CentOS, Fedora |
| `iptables` | Netfilter | All (legacy) |
| `nftables` | Netfilter | All (modern replacement for iptables) |

```bash
# UFW (Ubuntu)
sudo ufw enable
sudo ufw allow 22/tcp        # Allow SSH
sudo ufw allow 80/tcp        # Allow HTTP
sudo ufw status verbose

# firewalld (RHEL)
sudo firewall-cmd --permanent --add-service=ssh
sudo firewall-cmd --permanent --add-port=8080/tcp
sudo firewall-cmd --reload
sudo firewall-cmd --list-all
```

---

## Chapter 10: Summary

1. **Linux** is a free, open-source, monolithic kernel created by Linus Torvalds in 1991 — the most widely deployed OS kernel in history.
2. The kernel uses **Ring 0** for full hardware access and enforces **Ring 3** isolation for user applications.
3. Linux follows the **"everything is a file"** philosophy — devices, processes, and kernel info are all exposed as files.
4. Process management centers on `fork()`/`exec()` for creation and the **CFS scheduler** for fair CPU allocation.
5. **Virtual memory** with demand paging, swap space, and the **OOM Killer** manages memory under pressure.
6. **ext4** is the default file system; the **FHS** defines the standard directory layout (`/etc`, `/var`, `/home`, etc.).
7. The **permission model** (rwx × user/group/other) plus **SELinux/AppArmor** provides layered security.
8. **Bash** is the dominant shell; mastering pipes, redirection, and core commands is essential.
9. **systemd** is the modern init system — managing services, logging (journald), and boot.
10. Hundreds of **distributions** package the kernel for different use cases — from Ubuntu for beginners to Alpine for containers to RHEL for enterprises.

---

> *"Talk is cheap. Show me the code."*
> — **Linus Torvalds**

---

*End of Linux Operating System Study Notes*
