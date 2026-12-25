# Phase 2: Operating Systems — Architecture, Internals & Troubleshooting

> 🏠 [Repository Home](../README.md) · 🗺️ [Master Roadmap](../Master_Roadmap.md) · 🧭 [Troubleshooting Index](../Troubleshooting_Index.md)

> **"Operating systems serve as the core foundational component of modern computing environments, acting as the critical bridge between software applications and physical hardware resources."**

---

## Overview & Curriculum Architecture

This phase provides exhaustive, textbook-grade study notes and real-world troubleshooting guides covering the major operating system families used across enterprise endpoints, servers, cloud hosts, containers, and embedded systems.

> [!TIP]
> **New to troubleshooting?** Start with the shared [Troubleshooting Foundations field guide](../01_Fundamentals/5.%20Troubleshooting_Foundations.md) for safe first checks, evidence collection, and escalation guidance before opening a specialist playbook.

```mermaid
flowchart TD
    Core["Core OS Theory (Phase 1.2)"] --> Hub["Phase 2: Operating Systems"]
    Hub --> Win["Windows (NT Kernel, Server vs Desktop)"]
    Hub --> Lin["Linux (CFS, VFS, systemd, eBPF)"]
    Hub --> Unix["UNIX (BSD, Solaris, ZFS, DTrace)"]
    Hub --> Mac["macOS (XNU, APFS, SIP, launchd)"]
    Hub --> Other["Other OS (RTOS, Mobile, ESXi, z/OS)"]
    Hub --> Res["Cross-Platform Operations Resilience"]
```

---

## Directory & Document Index

### 1. Prerequisite Core Theory
- **[2. Operating_Systems.md](../01_Fundamentals/2.%20Operating_Systems.md)** — Kernel architectures, scheduling algorithms (FCFS, SJF, Round Robin, MLFQ), virtual memory mechanics (paging, TLB, page faults), and file systems.

### 2. Platform Study Notes & Troubleshooting Matrix

| Platform | Study Notes & Architecture | Troubleshooting Guide | Key Coverage Topics |
| :--- | :--- | :--- | :--- |
| **Windows** | [Windows_Operating_System.md](./Windows/Windows_Operating_System.md)<br>[Windows_Server_vs_Desktop.md](./Windows/Windows_Server_vs_Desktop.md) | [Windows_Troubleshooting.md](./Windows/Windows_Troubleshooting.md) | NT Kernel, HAL, Win32 API, NTFS & ReFS, Registry, Active Directory, WinDbg BSOD crash analysis |
| **Linux** | [Linux_Operating_System.md](./Linux/Linux_Operating_System.md) | [Linux_Troubleshooting.md](./Linux/Linux_Troubleshooting.md) | Monolithic Kernel, CFS, VFS, ext4/Btrfs, Bash, SELinux/AppArmor, `kdump`, OOM Killer, `systemd` |
| **UNIX** | [UNIX_Operating_System.md](./UNIX/UNIX_Operating_System.md) | [UNIX_Troubleshooting.md](./UNIX/UNIX_Troubleshooting.md) | Bell Labs roots, FreeBSD/OpenBSD, Solaris/AIX/HP-UX, ZFS & DTrace, `kgdb`/`mdb`, SMF & `rc.d` |
| **macOS** | [macOS_Operating_System.md](./macOS/macOS_Operating_System.md) | [macOS_Troubleshooting.md](./macOS/macOS_Troubleshooting.md) | XNU Hybrid Kernel (Mach + BSD + I/O Kit), Apple Silicon UMA, APFS & SSV, GCD, SIP, TCC, `launchd` |
| **Other OS** | [Other_Operating_Systems.md](./Other_Operating_Systems/Other_Operating_Systems.md) | [Other_OS_Troubleshooting.md](./Other_Operating_Systems/Other_OS_Troubleshooting.md) | FreeRTOS, Zephyr, VxWorks, QNX, seL4, Android, iOS, VMware ESXi, IBM z/OS, HardFaults |
| **Resilience** | [Operations_Resilience_Troubleshooting.md](./Operations_Resilience_Troubleshooting.md) | [Operations_Resilience_Troubleshooting.md](./Operations_Resilience_Troubleshooting.md) | Restore testing, ransomware-safe handling, VM/container health, certificate expiry, NTP sync |

---

## Interactive Mastery Tracker

<details>
<summary>✅ Expand Phase 2 File & Track Checklist (11 guides)</summary>

- [ ] `Windows/`: [Windows OS](./Windows/Windows_Operating_System.md) · [Server vs Desktop](./Windows/Windows_Server_vs_Desktop.md) · [Windows Troubleshooting](./Windows/Windows_Troubleshooting.md)
- [ ] `Linux/`: [Linux OS](./Linux/Linux_Operating_System.md) · [Linux Troubleshooting](./Linux/Linux_Troubleshooting.md)
- [ ] `UNIX/`: [UNIX OS](./UNIX/UNIX_Operating_System.md) · [UNIX Troubleshooting](./UNIX/UNIX_Troubleshooting.md)
- [ ] `macOS/`: [macOS OS](./macOS/macOS_Operating_System.md) · [macOS Troubleshooting](./macOS/macOS_Troubleshooting.md)
- [ ] `Other_Operating_Systems/`: [Other OS](./Other_Operating_Systems/Other_Operating_Systems.md) · [Other OS Troubleshooting](./Other_Operating_Systems/Other_OS_Troubleshooting.md)
- [ ] Cross-platform: [Operations Resilience Troubleshooting](./Operations_Resilience_Troubleshooting.md)

</details>

---

## Next Steps

- Continue to **[Phase 3: Networking](../03_Networking/README.md)**
- Practice Windows endpoint triage in **[Incident Playbooks: Windows](../09_IT_Troubleshooting/Incident_Playbooks/Windows_Troubleshooting.md)**
