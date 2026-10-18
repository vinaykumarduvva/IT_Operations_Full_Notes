# Module 2: Operating Systems

> **"Operating systems serve as the core foundational component of modern computing environments, acting as the critical bridge between software applications and physical hardware resources."**

---

## Overview & Curriculum Architecture

This module provides exhaustive, textbook-grade study notes and real-world troubleshooting guides covering core operating system theory and the major operating system families used in modern enterprise infrastructure, development, embedded devices, and mission-critical systems.

**New to troubleshooting?** Start with the shared [Troubleshooting Foundations field guide](../1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) for safe first checks, evidence collection, and escalation guidance. Then use the operating-system-specific guides below for detailed diagnostics.

```text
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   MODULE 2: OPERATING SYSTEMS                                    │
├───────────────────────────────────┬───────────────────────────────────┬──────────────────────────┤
│ Main Study Notes                  │ Specialized OS Submodules         │ Hands-on Troubleshooting │
├───────────────────────────────────┼───────────────────────────────────┼──────────────────────────┤
│ Core Kernel Theory & Hardware Ring│ 1. Windows (NT Hybrid Architecture│ Real-world enterprise    │
│ Process & Thread Lifecycle        │ 2. Linux (Monolithic Open Source) │ diagnostics, crash dumps,│
│ Virtual Memory & Paging Internals │ 3. UNIX (Bell Labs, BSD, Solaris) │ resource starvation,     │
│ Storage & File System Management  │ 4. macOS (Mach/BSD Hybrid, APFS)  │ filesystem recovery, and │
│ CPU Scheduling Algorithms         │ 5. Other (RTOS, Embedded, Mobile, │ security troubleshooting.│
│                                   │    Hypervisors, Mainframes)       │                          │
└───────────────────────────────────┴───────────────────────────────────┴──────────────────────────┘
```

---

## Directory & Document Index

### 1. Foundational Core Notes
- **[2. Operating_Systems.md](../1.%20Fundamentals/2.%20Operating_Systems/2.%20Operating_Systems.md):** The primary theoretical master document covering fundamental OS architecture, the layered machine model, kernel architectures (monolithic, microkernel, hybrid), process scheduling algorithms (FCFS, SJF, Round Robin, Multilevel Feedback), virtual memory mechanics (paging, TLB, page faults), and file system abstractions.

### 2. Operating System Subfolders & Guides

| Category | Study Notes & Architecture | Real-World Troubleshooting Guide | Key Coverage Topics |
|---|---|---|---|
| **Windows** | [Windows_Operating_System.md](./Windows/Windows_Operating_System.md)<br>[Windows_Server_vs_Desktop.md](./Windows/Windows_Server_vs_Desktop.md) | [Windows_Troubleshooting.md](./Windows/Windows_Troubleshooting.md) | Windows NT Kernel, HAL, Executive Services, Win32 API, NTFS & ReFS, Registry, Active Directory, Server vs Desktop architecture, WinDbg BSOD crash analysis. |
| **Linux** | [Linux_Operating_System.md](./Linux/Linux_Operating_System.md) | [Linux_Troubleshooting.md](./Linux/Linux_Troubleshooting.md) | Linux Monolithic Kernel, CFS (Completely Fair Scheduler), VFS, ext4/Btrfs, Bash, POSIX Syscalls, SELinux/AppArmor, Kernel Panics (`kdump`), OOM Killer, systemd. |
| **UNIX** | [UNIX_Operating_System.md](./UNIX/UNIX_Operating_System.md) | [UNIX_Troubleshooting.md](./UNIX/UNIX_Troubleshooting.md) | Bell Labs history, UNIX Philosophy, BSD Family (FreeBSD/OpenBSD), Commercial UNIX (Solaris, AIX, HP-UX), ZFS & DTrace, `kgdb`/`mdb` crash dumps, SMF & rc.d. |
| **macOS** | [macOS_Operating_System.md](./macOS/macOS_Operating_System.md) | [macOS_Troubleshooting.md](./macOS/macOS_Troubleshooting.md) | NeXTSTEP roots, Darwin & XNU Hybrid Kernel (Mach + BSD + I/O Kit), Apple Silicon UMA (16 KB pages), APFS & Signed System Volume, Grand Central Dispatch (GCD), SIP, TCC, Rosetta 2, launchd. |
| **Other Operating Systems** | [Other_Operating_Systems.md](./Other_Operating_Systems/Other_Operating_Systems.md) | [Other_OS_Troubleshooting.md](./Other_Operating_Systems/Other_OS_Troubleshooting.md) | Embedded & RTOS architectures (Super-Loops, ISRs, Cooperative, Preemptive), FreeRTOS, Zephyr, VxWorks, QNX, seL4, Android, iOS, VMware ESXi, IBM z/OS, ARM HardFaults, Priority Inversion. |
| **Cross-platform resilience** | [Operations_Resilience_Troubleshooting.md](./Operations_Resilience_Troubleshooting.md) | [Operations_Resilience_Troubleshooting.md](./Operations_Resilience_Troubleshooting.md) | Restore testing, ransomware-safe incident handling, VM/container health, certificate expiry, and time synchronization. |

---

## Deliverables Checklist

- [x] **Main Folder:** `4. Operating Systems/`
- [x] **Subfolders:**
  - [x] `Windows/`
    - [x] `Windows_Operating_System.md` (45 KB)
    - [x] `Windows_Server_vs_Desktop.md` (24 KB)
    - [x] `Windows_Troubleshooting.md` (22 KB)
  - [x] `Linux/`
    - [x] `Linux_Operating_System.md` (49 KB)
    - [x] `Linux_Troubleshooting.md` (22 KB)
  - [x] `UNIX/`
    - [x] `UNIX_Operating_System.md` (38 KB)
    - [x] `UNIX_Troubleshooting.md` (28 KB)
  - [x] `macOS/`
    - [x] `macOS_Operating_System.md` (49 KB)
    - [x] `macOS_Troubleshooting.md` (22 KB)
  - [x] `Other_Operating_Systems/`
    - [x] `Other_Operating_Systems.md` (56 KB)
    - [x] `Other_OS_Troubleshooting.md` (29 KB)
  - [x] `Operations_Resilience_Troubleshooting.md`
