# UNIX Operating System — Complete Study Notes

> **"UNIX is basically a simple operating system, but you have to be a genius to understand the simplicity." — Dennis Ritchie**

---

## Chapter 1: Introduction — The Ancestor of Modern Computing

### 1.1 What Is UNIX?

**UNIX** is a family of multitasking, multi-user operating systems that derive from the original **AT&T Unix**, developed at **Bell Labs** in 1969 by **Ken Thompson** and **Dennis Ritchie**. UNIX is not a single operating system — it is a lineage, a philosophy, and an architecture that has profoundly shaped virtually every operating system in use today.

| Feature | Details |
|---|---|
| **Original Developers** | Bell Labs (AT&T) |
| **Creators** | **Ken Thompson** and **Dennis Ritchie** |
| **Year Created** | 1969 (first version); 1973 (rewritten in C) |
| **Kernel Type** | Monolithic |
| **License** | Originally freely distributed to universities; later proprietary and commercialized |
| **Key Innovation** | First OS written in a high-level language (C), making it portable across hardware |
| **Legacy** | Direct ancestor of BSD, macOS, iOS; spiritual ancestor of Linux, Android |

### 1.2 Why UNIX Matters

Understanding UNIX is not merely an academic exercise — it is the **Rosetta Stone** of operating systems:

1. **Linux** was inspired by UNIX (via MINIX) and implements the UNIX API (POSIX)
2. **macOS** is a certified UNIX operating system (built on Darwin/BSD)
3. **Android** uses the Linux kernel, which follows UNIX design principles
4. **iOS** is based on Darwin, the same BSD/Mach foundation as macOS
5. Nearly every **cloud server, router, supercomputer, and IoT device** runs a UNIX-derived or UNIX-like system
6. The **POSIX standard** — the API that most server software is written against — is derived from UNIX

> If you understand UNIX, you understand the DNA of modern computing.

---

## Chapter 2: The History of UNIX — A Story of Innovation

### 2.1 The Origins at Bell Labs (1969–1973)

#### The Multics Connection
In the mid-1960s, Bell Labs (AT&T), MIT, and General Electric embarked on an ambitious project called **Multics** (Multiplexed Information and Computing Service) — a time-sharing OS designed to serve hundreds of users like a utility (analogous to electricity or water).

Multics was revolutionary in its concepts but became overly complex and expensive. **Bell Labs withdrew from the project in 1969.**

#### Ken Thompson's Creation
After Bell Labs left Multics, two researchers — **Ken Thompson** and **Dennis Ritchie** — found themselves with a desire to build something simpler. The genesis story is legendary:

- Thompson wanted to run a computer game he had written called **"Space Travel"**
- He found an unused **PDP-7** minicomputer at Bell Labs
- In the **summer of 1969**, while his wife was on vacation with their newborn son, Thompson wrote the **core of an entirely new operating system in just three weeks**
- It was initially called **UNICS** (Uniplexed Information and Computing Service) — a playful pun on "Multics" (UNI- vs. MULTI-)
- The name was later shortened to **Unix**

#### The C Language Revolution (1972–1973)
The original Unix was written in **PDP-7 assembly language** — tied to one specific machine. Dennis Ritchie then created the **C programming language** (evolved from Thompson's B language), and in 1973, they **rewrote the entire Unix kernel in C**.

This was a watershed moment in computing history:
- It was one of the **first times an OS was written in a high-level language**
- C could be compiled for different hardware platforms
- This made Unix **portable** — it could be moved to new hardware by simply rewriting the C compiler, not the entire OS
- This portability is why Unix spread across the world

### 2.2 Academic Spread and BSD (1974–1980s)

AT&T was restricted from selling software due to a **1956 antitrust consent decree**. As a result, AT&T freely distributed Unix source code to universities for a nominal licensing fee.

#### The Berkeley Revolution
At the **University of California, Berkeley**, students and professors extensively modified and enhanced Unix. Their version became known as **BSD** (Berkeley Software Distribution):

| BSD Contribution | Impact |
|---|---|
| **Virtual Memory** (vmunix) | Allowed processes to use more memory than physically available |
| **TCP/IP Networking Stack** | The BSD implementation of TCP/IP became the **reference implementation** for the entire Internet |
| **The Fast File System (FFS/UFS)** | Major improvement in file system performance |
| **vi text editor** | Created by Bill Joy (who later co-founded Sun Microsystems) |
| **C Shell (csh)** | A shell with C-like syntax |
| **Job control** | Ability to suspend and resume processes |
| **Sockets API** | The programming interface for network communication — still used today |

> **The Internet owes its existence to BSD.** The TCP/IP implementation that powered the early Internet (ARPANET) was developed at Berkeley. The BSD sockets API is still the standard network programming interface in 2025.

### 2.3 The UNIX Wars (1980s–1990s)

As Unix became commercially valuable, multiple companies created their own proprietary variants, leading to incompatibilities:

| Variant | Company | Period | Key Features |
|---|---|---|---|
| **System V (SVR4)** | AT&T | 1983–1989 | init system, streams I/O, shared libraries |
| **BSD 4.x** | UC Berkeley | 1983–1995 | TCP/IP, sockets, virtual memory |
| **SunOS / Solaris** | Sun Microsystems | 1983–present | ZFS, DTrace, Zones (containers) |
| **HP-UX** | Hewlett-Packard | 1984–present | Enterprise servers (PA-RISC, Itanium) |
| **AIX** | IBM | 1986–present | POWER architecture, JFS, LVM |
| **IRIX** | Silicon Graphics (SGI) | 1988–2006 | XFS filesystem, graphics workstations |
| **Xenix** | Microsoft | 1980–1990s | Microsoft's own Unix variant (sold to SCO) |
| **Tru64 UNIX** | DEC/Compaq/HP | 1992–2010 | Alpha architecture, AdvFS |

The incompatibilities between these variants led to standardization efforts, ultimately producing the **POSIX** standard.

### 2.4 POSIX — The Standardization

**POSIX** (Portable Operating System Interface) is a family of IEEE standards (IEEE 1003.x) that defines a common API for Unix-like operating systems. Key elements:

| POSIX Component | What It Standardizes |
|---|---|
| **System Calls** | `open()`, `read()`, `write()`, `fork()`, `exec()`, `wait()`, `pipe()`, `signal()` |
| **Shell (sh)** | Shell command language and utilities |
| **Utilities** | `ls`, `cp`, `mv`, `rm`, `grep`, `sed`, `awk`, `find`, `sort`, `make` |
| **C Library** | Standard C library functions and headers |
| **Threads** | POSIX Threads (pthreads) API |
| **Real-Time** | Real-time extensions for deterministic scheduling |
| **Networking** | Sockets API (from BSD) |

Any OS that implements POSIX can run POSIX-compliant software. Linux is **mostly POSIX-compliant** (but not officially certified). macOS is **officially POSIX-certified**.

### 2.5 The UNIX Family Tree

```
1969  ┌───────────────────────────────────────────────────────┐
      │                    UNIX (Bell Labs)                    │
      │              Ken Thompson & Dennis Ritchie             │
      └────────────────────────┬──────────────────────────────┘
                               │
         ┌─────────────────────┼─────────────────────┐
         │                     │                     │
    BSD (1977)           System V (1983)        Commercial
    UC Berkeley            AT&T                   Variants
         │                     │                     │
    ┌────┼────┐                │          ┌──────────┼──────────┐
    │    │    │                │          │          │          │
 FreeBSD │  NetBSD          Solaris     HP-UX      AIX       IRIX
 (1993)  │  (1993)        (Sun/Oracle)  (HP)      (IBM)     (SGI)
    │  OpenBSD                │
    │  (1995)                 │
    │                    OpenSolaris
    ▼                     (2005)
 Darwin                      │
 (Apple)                  illumos
    │                     (2010)
    ├── macOS (2001)
    ├── iOS (2007)
    ├── iPadOS (2019)
    ├── watchOS (2015)
    └── tvOS (2015)

               ┌────────────────────────────────────┐
               │   "Unix-like" (NOT derived from     │
               │    AT&T Unix source code)            │
               └──────────────┬─────────────────────┘
                              │
                    MINIX (1987, Tanenbaum)
                              │
                        ── Inspired ──
                              │
                    Linux Kernel (1991, Torvalds)
                    + GNU Tools (1983, Stallman)
                    = GNU/Linux
                              │
                 ┌────────────┼────────────┐
                 │            │            │
              Ubuntu      Fedora/RHEL   Arch
              Debian      CentOS        Gentoo
              Mint        Rocky         ... etc.
                              │
                           Android
                           (Google)
```

---

## Chapter 3: UNIX Architecture — Core Design

### 3.1 The UNIX Philosophy

The UNIX philosophy, articulated by **Doug McIlroy** (inventor of Unix pipes), is a set of design principles that have guided Unix development for over 50 years:

> 1. **Make each program do one thing well.** To do a new job, build afresh rather than complicating old programs.
> 2. **Expect the output of every program to become the input to another.** Don't clutter output with extraneous information.
> 3. **Design and build software to be tried early.** Don't hesitate to throw away the clumsy parts and rebuild them.
> 4. **Use tools in preference to unskilled help** to lighten a programming task, even if you have to detour to build the tools.

This philosophy leads to the famous UNIX pattern of **small, composable tools** connected by **pipes**:

```bash
# Classic example: Find the 10 most common words in a file
cat document.txt | tr -s ' ' '\n' | sort | uniq -c | sort -rn | head -10
```

Each command does one thing; together, they accomplish a complex task.

### 3.2 "Everything Is a File"

The most fundamental UNIX design principle is that **everything is represented as a file** — or more precisely, as a byte stream accessible through file descriptors:

| Entity | How It Appears | Example |
|---|---|---|
| Regular files | Files on disk | `/home/vinay/report.txt` |
| Directories | Files containing directory entries | `/etc/` |
| Character devices | Files representing byte-stream devices | `/dev/tty` (terminal), `/dev/null`, `/dev/random` |
| Block devices | Files representing block-oriented devices | `/dev/sda` (hard disk) |
| Named pipes (FIFOs) | Files for inter-process communication | Created with `mkfifo` |
| Sockets | Files for network/local communication | `/var/run/docker.sock` |
| Symbolic links | Files pointing to another path | `/usr/bin/python -> /usr/bin/python3` |
| Process information | Virtual files representing processes | `/proc/1234/status` (Linux extension) |

This unification means that the same system calls (`open()`, `read()`, `write()`, `close()`) work on files, devices, pipes, and network sockets — a profoundly elegant simplification.

### 3.3 Kernel Architecture

The traditional UNIX kernel is a **monolithic kernel** — all core services run in a single address space in kernel mode:

```
┌─────────────────────────────────────────────────────────────┐
│                     USER SPACE (Ring 3)                       │
│                                                              │
│   ┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────────────┐│
│   │ sh   │  │ vi   │  │ cc   │  │ grep │  │ User Apps    ││
│   │(shell)│  │(editor)│ │(compiler)│ │(search)│ │(any program) ││
│   └──────┘  └──────┘  └──────┘  └──────┘  └──────────────┘│
│                                                              │
│   ┌──────────────────────────────────────────────────────┐  │
│   │          C Standard Library (libc)                    │  │
│   │       open() read() write() fork() exec()            │  │
│   └──────────────────────┬───────────────────────────────┘  │
│                          │ System Call Interface             │
├──────────────────────────┼──────────────────────────────────┤
│                          │                                   │
│                   KERNEL SPACE (Ring 0)                       │
│                                                              │
│   ┌────────────────┐  ┌────────────────┐  ┌──────────────┐ │
│   │   Process      │  │   Memory       │  │  File System │ │
│   │   Management   │  │   Management   │  │  (UFS, ZFS,  │ │
│   │   (Scheduler,  │  │   (VM, Paging, │  │   VFS layer) │ │
│   │    fork, exec, │  │    Swapping)   │  │              │ │
│   │    signals)    │  │                │  │              │ │
│   └────────────────┘  └────────────────┘  └──────────────┘ │
│                                                              │
│   ┌────────────────┐  ┌────────────────┐  ┌──────────────┐ │
│   │   I/O          │  │   Networking   │  │   IPC        │ │
│   │   Subsystem    │  │   (TCP/IP,     │  │   (Pipes,    │ │
│   │   (Block/Char  │  │    Sockets,    │  │    Signals,  │ │
│   │    Devices)    │  │    Routing)    │  │    SHM, Msg) │ │
│   └────────────────┘  └────────────────┘  └──────────────┘ │
│                                                              │
│   ┌──────────────────────────────────────────────────────┐  │
│   │                Device Drivers                         │  │
│   │         (Disk, Terminal, Network, etc.)               │  │
│   └──────────────────────────────────────────────────────┘  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
                          │
                    ┌─────▼──────┐
                    │  HARDWARE  │
                    └────────────┘
```

### 3.4 Process Model

UNIX introduced the process model that is still used by Linux and macOS today:

#### Process Creation: fork() + exec()
The UNIX process creation model is elegantly simple:

1. **`fork()`** — Creates an exact copy (child) of the calling process (parent). Both continue executing from the point of the fork.
2. **`exec()`** — Replaces the current process's memory image with a new program. The PID remains the same.

```
Parent Process (PID 100)
    │
    │  fork()
    │
    ├── Parent continues (PID 100, fork returns child PID)
    │
    └── Child Process (PID 101, fork returns 0)
             │
             │  exec("/bin/ls")
             │
             └── Now running ls (PID 101, memory replaced)
                      │
                      │  exit(0)
                      │
                      └── Becomes ZOMBIE
                               │
                               │  Parent calls wait()
                               │
                               └── Reaped (removed from process table)
```

This fork+exec model is fundamental to understanding how shells work:
```bash
# When you type "ls" in a shell:
# 1. The shell fork()s a copy of itself
# 2. The child exec()s /bin/ls
# 3. The shell wait()s for the child to finish
# 4. The child exits; the shell displays the prompt again
```

#### Process 0 and Process 1
- **PID 0:** The **scheduler** (swapper) — the kernel's own process
- **PID 1:** **init** — the first user-space process, ancestor of all other processes

### 3.5 Inter-Process Communication (IPC)

UNIX provides several mechanisms for processes to communicate:

| IPC Mechanism | Description | Scope |
|---|---|---|
| **Pipes** (`\|`) | Unidirectional byte stream between related processes | Parent-child or sibling processes |
| **Named Pipes (FIFOs)** | Like pipes but exist as files in the filesystem | Any processes |
| **Signals** | Asynchronous notifications (SIGTERM, SIGKILL, etc.) | Any processes (with permission) |
| **Message Queues** | Structured messages between processes (System V or POSIX) | Any processes |
| **Shared Memory** | Multiple processes map the same physical memory region | Any processes |
| **Semaphores** | Synchronization primitives to control shared resource access | Any processes |
| **Sockets** | Bidirectional communication (local or network) | Any processes, even across machines |

### 3.6 The Virtual File System (VFS)

UNIX introduced the **VFS layer** — an abstraction that provides a uniform interface to different file system implementations:

```
Application calls: open("/mnt/usb/file.txt")
          │
          ▼
    ┌───────────┐
    │    VFS    │ ← Translates generic file operations to
    │  Layer    │   specific file system calls
    └─────┬─────┘
          │
    ┌─────┼─────┬──────────┬──────────┐
    │     │     │          │          │
   UFS   ZFS  ext4      NFS       FAT32
   (local)(local)(local) (network) (USB)
```

The VFS allows users and programs to interact with any file system using the same commands (`ls`, `cat`, `cp`) regardless of whether the data is on a local disk, a network share, or a USB drive.

---

## Chapter 4: Commercial UNIX Variants — Detailed Overview

### 4.1 Solaris / illumos (Sun Microsystems → Oracle)

| Feature | Details |
|---|---|
| **Developer** | Sun Microsystems (1982–2010); Oracle (2010–present) |
| **First Release** | SunOS 1.0 (1983); renamed to Solaris 2.x (1992) |
| **Architecture** | SPARC and x86 |
| **Key Innovations** | ZFS, DTrace, Zones (containers), Crossbow (network virtualization) |
| **Current Status** | Oracle Solaris 11.4 is the latest; limited adoption; illumos (open fork) is active |

#### ZFS — The Last Word in File Systems
Created by Sun Microsystems, **ZFS** (Zettabyte File System) is widely considered the most advanced file system ever built:

| Feature | Description |
|---|---|
| **Pooled Storage** | No need to partition — storage devices are pooled; filesystems draw from the pool |
| **Copy-on-Write** | Data is never overwritten in place; new data is written to a new location, then pointers are updated atomically |
| **End-to-End Checksums** | Every data block and metadata block has a checksum — detects silent corruption (bit rot) |
| **Self-Healing** | With mirroring or RAID-Z, ZFS can automatically repair corrupted blocks from good copies |
| **Snapshots** | Instantaneous point-in-time copies of the filesystem — zero initial space cost |
| **Compression** | Transparent inline compression (LZ4, ZSTD) |
| **RAID-Z** | Software RAID with single, double, or triple parity (RAID-Z1/Z2/Z3) |
| **Deduplication** | Block-level deduplication (memory-intensive) |
| **Send/Receive** | Efficiently replicate snapshots to remote systems for backup/DR |
| **Maximum Volume Size** | 256 ZB (zettabytes) — effectively unlimited |

#### DTrace — Dynamic Tracing
**DTrace** is a comprehensive dynamic tracing framework that allows administrators and developers to observe the behavior of both the kernel and applications **in real time on production systems** with minimal overhead.

```bash
# Trace all system calls by process name
dtrace -n 'syscall:::entry /execname == "nginx"/ { @[probefunc] = count(); }'

# Trace disk I/O latency
dtrace -n 'io:::start { self->ts = timestamp; } io:::done /self->ts/ { @["usec"] = quantize((timestamp - self->ts)/1000); }'
```

#### Solaris Zones (Containers — Before Docker)
Solaris introduced **Zones** in 2004 — OS-level virtualization (containers) **a decade before Docker**. Each zone is an isolated environment with its own filesystem, processes, network stack, and resource limits, sharing the same kernel.

### 4.2 HP-UX (Hewlett-Packard)

| Feature | Details |
|---|---|
| **Developer** | Hewlett-Packard (now Hewlett Packard Enterprise) |
| **First Release** | 1984 |
| **Architecture** | Originally PA-RISC; later Intel Itanium (IA-64) |
| **Key Features** | ServiceGuard (HA clustering), LVM (Logical Volume Manager), Process Resource Manager |
| **Current Status** | HP-UX 11i v3 is the latest; in maintenance-only mode; being phased out in favor of Linux |
| **Notable Use** | Banking systems, telecom infrastructure, SAP on HP Integrity servers |

### 4.3 AIX (IBM)

| Feature | Details |
|---|---|
| **Developer** | IBM |
| **First Release** | 1986 |
| **Architecture** | IBM POWER (PowerPC) |
| **Key Features** | JFS/JFS2 (Journaled File System), Workload Partitions (WPARs — like containers), Live Application Mobility, PowerVM virtualization |
| **Current Status** | AIX 7.3 is current; actively maintained; used on IBM Power Systems |
| **Notable Use** | Banking, insurance, enterprise ERP (SAP), mission-critical workloads |

### 4.4 FreeBSD

| Feature | Details |
|---|---|
| **Developer** | The FreeBSD Project (open-source community) |
| **First Release** | 1993 |
| **License** | BSD License (permissive — allows proprietary use without source disclosure) |
| **Kernel Type** | Monolithic |
| **Key Features** | ZFS support, jails (containers), bhyve hypervisor, DTrace, Capsicum (sandboxing), pf firewall |
| **Current Version** | FreeBSD 14.x |
| **Notable Users** | **Netflix** (streaming servers), **Sony PlayStation** (PS3, PS4, PS5 OS is based on FreeBSD), WhatsApp (backend), Juniper Networks (JunOS) |

### 4.5 OpenBSD

| Feature | Details |
|---|---|
| **Developer** | The OpenBSD Project, led by **Theo de Raadt** |
| **First Release** | 1995 (forked from NetBSD) |
| **Focus** | **Security above all else** |
| **Key Features** | Only 2 remote security holes in the default install (in over 25 years!), OpenSSH (the SSH implementation used by virtually every system), pf firewall, pledge/unveil (sandboxing), W^X (Write XOR Execute), ASLR by default |
| **Notable Contribution** | **OpenSSH** — the secure shell implementation used by Linux, macOS, Windows, and virtually every server in the world was created by the OpenBSD project |

### 4.6 NetBSD

| Feature | Details |
|---|---|
| **Developer** | The NetBSD Foundation |
| **First Release** | 1993 |
| **Focus** | **Portability** — "Of course it runs NetBSD" |
| **Key Feature** | Runs on the widest range of hardware platforms of any OS (over 60 architectures) |
| **Use Case** | Embedded systems, research, hardware with limited resources |

---

## Chapter 5: UNIX System Interfaces

### 5.1 UNIX Shells

| Shell | Year | Creator | Key Features |
|---|---|---|---|
| **sh** (Bourne Shell) | 1977 | Stephen Bourne (Bell Labs) | The original UNIX shell; established shell scripting syntax |
| **csh** (C Shell) | 1978 | Bill Joy (UC Berkeley) | C-like syntax; history, aliases; foundation for tcsh |
| **ksh** (Korn Shell) | 1983 | David Korn (Bell Labs) | Combined best features of sh and csh; associative arrays, floating-point math |
| **bash** (Bourne Again Shell) | 1989 | Brian Fox (GNU Project) | Enhanced sh; most widely used shell on Linux |
| **zsh** (Z Shell) | 1990 | Paul Falstad | Feature-rich; powerful completion, theming; default on macOS since Catalina |
| **tcsh** | 1983 | Ken Greer | Enhanced csh with command completion and editing |

### 5.2 POSIX System Calls

The POSIX standard defines a common set of system calls that all conforming UNIX systems must implement:

#### File Operations
| System Call | Purpose |
|---|---|
| `open(path, flags, mode)` | Open or create a file; returns a file descriptor |
| `close(fd)` | Close a file descriptor |
| `read(fd, buf, count)` | Read bytes from a file descriptor |
| `write(fd, buf, count)` | Write bytes to a file descriptor |
| `lseek(fd, offset, whence)` | Reposition the read/write offset within a file |
| `stat(path, &statbuf)` | Get file status (metadata) |
| `unlink(path)` | Delete a file (remove a directory entry) |
| `rename(oldpath, newpath)` | Rename a file or directory |
| `mkdir(path, mode)` | Create a directory |
| `rmdir(path)` | Remove an empty directory |
| `opendir() / readdir() / closedir()` | Iterate over directory entries |

#### Process Operations
| System Call | Purpose |
|---|---|
| `fork()` | Create a child process (copy of the parent) |
| `exec*()` family | Replace current process image with a new program |
| `wait() / waitpid()` | Wait for a child process to change state |
| `exit(status)` | Terminate the calling process |
| `getpid() / getppid()` | Get process ID / parent process ID |
| `kill(pid, sig)` | Send a signal to a process |
| `sigaction(sig, &act, &oldact)` | Examine and change signal handling |

#### Memory Operations
| System Call | Purpose |
|---|---|
| `mmap(addr, len, prot, flags, fd, off)` | Map files or anonymous memory into the process's address space |
| `munmap(addr, len)` | Unmap a previously mapped region |
| `mprotect(addr, len, prot)` | Set memory protection (read, write, execute) |
| `brk() / sbrk()` | Change the program break (heap size) |

#### Inter-Process Communication
| System Call | Purpose |
|---|---|
| `pipe(fds[2])` | Create an unnamed pipe |
| `mkfifo(path, mode)` | Create a named pipe (FIFO) |
| `socket(domain, type, protocol)` | Create a communication endpoint |
| `bind() / listen() / accept()` | Server-side socket operations |
| `connect() / send() / recv()` | Client-side socket operations |
| `shmget() / shmat() / shmdt()` | System V shared memory |
| `semget() / semop()` | System V semaphores |
| `msgget() / msgsnd() / msgrcv()` | System V message queues |

### 5.3 Standard UNIX Utilities

The POSIX standard mandates these core utilities be available on all UNIX systems:

| Category | Utilities |
|---|---|
| **File Management** | `ls`, `cp`, `mv`, `rm`, `mkdir`, `rmdir`, `chmod`, `chown`, `ln`, `find`, `touch` |
| **Text Processing** | `cat`, `head`, `tail`, `wc`, `sort`, `uniq`, `grep`, `sed`, `awk`, `cut`, `paste`, `tr`, `diff` |
| **Process Management** | `ps`, `kill`, `nice`, `nohup`, `wait`, `bg`, `fg`, `jobs` |
| **Shell Scripting** | `sh`, `test`, `expr`, `xargs`, `true`, `false`, `echo`, `printf` |
| **Compression** | `compress`, `gzip` (common extension) |
| **Archiving** | `tar`, `cpio`, `pax` |
| **Development** | `make`, `cc` (C compiler), `lex`, `yacc`, `nm`, `strip` |
| **Networking** | `hostname`, `uname` |
| **System Admin** | `cron`, `at`, `su`, `who`, `date`, `df`, `du`, `mount`, `umount` |

---

## Chapter 6: UNIX File Systems

### 6.1 Traditional UNIX File Systems

| File System | Description | Era |
|---|---|---|
| **V6 FS** | Original UNIX filesystem; simple inode-based design | 1970s |
| **FFS / UFS** | Fast File System (BSD); introduced cylinder groups, larger block sizes | 1983–present |
| **UFS2** | Updated UFS with 64-bit support, extended attributes | 2003–present |
| **JFS / JFS2** | IBM's Journaled File System for AIX | 1990–present |
| **VxFS** (Veritas) | High-performance journaling filesystem for HP-UX and others | 1991–present |

### 6.2 Modern UNIX File Systems

| File System | Creator | Key Innovation |
|---|---|---|
| **ZFS** | Sun Microsystems | Copy-on-write, checksums, self-healing, pooled storage, snapshots |
| **HAMMER / HAMMER2** | DragonFly BSD | History retention, multi-master clustering |
| **APFS** | Apple | Optimized for flash storage; space sharing; clones; strong encryption |

### 6.3 The inode Model

The UNIX inode model is the foundation of all UNIX-derived file systems:

```
Directory Entry:
┌──────────────┬───────────────┐
│  Filename    │  Inode Number │
│  "report.txt"│      12345    │
└──────────────┴───────┬───────┘
                       │
                       ▼
              Inode #12345:
              ┌─────────────────────┐
              │ Type: Regular file  │
              │ Owner: vinay (UID 1000) │
              │ Group: users (GID 100)  │
              │ Permissions: rw-r--r-- │
              │ Size: 4096 bytes    │
              │ Links: 1           │
              │ Timestamps:        │
              │   atime (accessed)  │
              │   mtime (modified)  │
              │   ctime (changed)   │
              │ Block pointers:    │
              │   Direct[0-11]     │──→ Data blocks on disk
              │   Indirect         │──→ Block of pointers → data
              │   Double indirect  │──→ Block of pointers → blocks of pointers → data
              │   Triple indirect  │──→ ...
              └─────────────────────┘
```

Key properties:
- **Filenames are NOT stored in the inode** — they're stored in the directory entry
- **Hard links** create multiple directory entries pointing to the same inode
- **Deleting a file** removes a directory entry and decrements the link count. The data is only freed when the link count reaches 0 and no process has the file open

---

## Chapter 7: UNIX Security Model

### 7.1 The Traditional DAC Model

UNIX security is based on **Discretionary Access Control (DAC)**:
- Every file has an **owner** (user) and a **group**
- Three permission sets: **user** (u), **group** (g), **other** (o)
- Three permission types: **read** (r=4), **write** (w=2), **execute** (x=1)

### 7.2 The Superuser (root)

**root** (UID 0) is the all-powerful superuser:
- Can read, write, and execute any file regardless of permissions
- Can send signals to any process
- Can bind to privileged ports (below 1024)
- Can change file ownership
- Can mount/unmount filesystems

> **The principle of least privilege dictates that you should avoid running as root whenever possible.** Use `sudo` for temporary elevation.

### 7.3 Advanced Security Mechanisms

| Mechanism | Description | UNIX Variant |
|---|---|---|
| **Mandatory Access Control (MAC)** | System-enforced policies override DAC | Solaris (Trusted Extensions), FreeBSD (MAC framework) |
| **Role-Based Access Control (RBAC)** | Permissions assigned by role, not user | Solaris, AIX |
| **Capabilities** | Divide root's powers into individual capabilities | Linux (CAP_NET_BIND_SERVICE, etc.) |
| **Jails** | OS-level isolation containers | FreeBSD |
| **Zones** | Virtualized OS environments | Solaris |
| **Pledge/Unveil** | Promise to use only specific syscalls / paths | OpenBSD |
| **Capsicum** | Capability-based sandboxing | FreeBSD |
| **seccomp** | Restrict available system calls | Linux |

---

## Chapter 8: UNIX Network Stack

### 8.1 The BSD Sockets API

The **BSD Sockets API**, created at UC Berkeley in the early 1980s, is the standard programming interface for network communication across all UNIX systems, Linux, Windows (Winsock), and virtually every networked application ever written.

#### Socket Programming Flow

```
       SERVER                              CLIENT
    ┌──────────┐                       ┌──────────┐
    │ socket() │                       │ socket() │
    └────┬─────┘                       └────┬─────┘
         │                                  │
    ┌────▼─────┐                            │
    │  bind()  │                            │
    └────┬─────┘                            │
         │                                  │
    ┌────▼─────┐                            │
    │ listen() │                            │
    └────┬─────┘                            │
         │                                  │
    ┌────▼─────┐   TCP 3-way handshake ┌────▼──────┐
    │ accept() │◄─────────────────────│ connect() │
    └────┬─────┘                      └────┬──────┘
         │                                  │
    ┌────▼─────┐                       ┌────▼─────┐
    │  read()  │◄─────────────────────│  write() │
    └────┬─────┘                       └────┬─────┘
         │                                  │
    ┌────▼─────┐                       ┌────▼─────┐
    │  write() │─────────────────────►│  read()  │
    └────┬─────┘                       └────┬─────┘
         │                                  │
    ┌────▼─────┐                       ┌────▼─────┐
    │  close() │                       │  close() │
    └──────────┘                       └──────────┘
```

### 8.2 UNIX Network Configuration

| Command | Purpose | System |
|---|---|---|
| `ifconfig` | Configure network interfaces (legacy) | All UNIX |
| `ip` | Modern network configuration | Linux |
| `netstat` | Network statistics and connections | All UNIX |
| `ss` | Socket statistics (modern netstat replacement) | Linux |
| `route` | Routing table management | All UNIX |
| `arp` | ARP table management | All UNIX |
| `dladm` / `ipadm` | Network administration | Solaris |
| `pfctl` | Packet Filter firewall | BSD systems |
| `ipfw` | IP Firewall | FreeBSD |
| `iptables` / `nftables` | Netfilter firewall | Linux |

---

## Chapter 9: Summary

1. **UNIX** was created at Bell Labs in 1969 by Ken Thompson and Dennis Ritchie — the most influential OS in computing history.
2. The decision to rewrite UNIX in **C** (1973) made it the first portable OS, enabling its spread across the world.
3. **BSD** (UC Berkeley) contributed TCP/IP networking, virtual memory, and the sockets API — powering the Internet.
4. The **UNIX philosophy** — small, composable tools; everything is a file; text streams as universal interface — remains the gold standard for system design.
5. The **fork()/exec()** process model and **POSIX system calls** define the programming interface for modern server software.
6. Commercial UNIX variants (**Solaris, HP-UX, AIX**) served enterprise computing for decades; Solaris contributed **ZFS** and **DTrace**.
7. **FreeBSD** powers Netflix and PlayStation; **OpenBSD** created OpenSSH and prioritizes security above all.
8. **POSIX** standardized the UNIX API, ensuring portability across implementations.
9. **macOS/iOS** are certified UNIX systems built on Darwin (Mach + FreeBSD).
10. Understanding UNIX is understanding the **foundation upon which Linux, macOS, Android, and the Internet itself are built**.

---

> *"UNIX was not designed to stop its users from doing stupid things, as that would also stop them from doing clever things."*
> — **Doug Gwyn**

---

*End of UNIX Operating System Study Notes*
