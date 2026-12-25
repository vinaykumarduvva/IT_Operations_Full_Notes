# Windows Operating System — Complete Study Notes

> **"Windows is not just an operating system — it is the platform upon which the modern world runs its businesses, plays its games, and writes its code."**

---

## Chapter 1: Introduction — The World's Most Ubiquitous Desktop OS

### 1.1 What Is Windows?

**Microsoft Windows** is a family of proprietary, graphical operating systems developed by **Microsoft Corporation**. With approximately **72% of the world's desktop and laptop market share** (as of 2025), Windows is the single most widely used desktop operating system on the planet.

Every time you see a glowing Start Menu on a laptop at a coffee shop, hear the familiar startup chime at an office workstation, or watch a gamer loading a title on their gaming rig — you are witnessing Windows in action.

| Feature | Details |
|---|---|
| **Developer** | Microsoft Corporation (Redmond, Washington, USA) |
| **Original Creators** | Bill Gates & Paul Allen (founded Microsoft, 1975); Dave Cutler (architected the NT Kernel, 1988) |
| **First Release** | Windows 1.0 — November 20, 1985 |
| **Kernel Type** | Hybrid Kernel (the NT Kernel) |
| **License** | Proprietary (closed source, commercial license) |
| **Default File System** | NTFS (New Technology File System) |
| **Default Shell** | Windows Explorer (GUI); Command Prompt (`cmd.exe`) and PowerShell (CLI) |
| **Current Version** | Windows 11 (released October 5, 2021) |

### 1.2 Why Windows Dominates the Desktop

1. **First-Mover Advantage with the IBM PC:** Microsoft's deal with IBM to supply MS-DOS (and later Windows) for the IBM PC gave it an unassailable head start in the personal computing revolution.
2. **Software Ecosystem:** More applications have been written for Windows than for any other desktop OS — from Microsoft Office to Adobe Creative Suite to virtually every PC game ever made.
3. **Enterprise Integration:** Active Directory, Group Policy, Microsoft 365, and Azure make Windows the backbone of corporate IT worldwide.
4. **Backward Compatibility:** Microsoft goes to extraordinary lengths to ensure that software written decades ago still runs on modern Windows. This single-minded focus on compatibility is a key competitive advantage.
5. **OEM Partnerships:** Nearly every major PC manufacturer (Dell, HP, Lenovo, ASUS, Acer) ships their machines with Windows pre-installed.

---

## Chapter 2: The Evolution of Windows

### 2.1 The MS-DOS Era (1981–1995)

Before Windows existed, Microsoft's operating system was **MS-DOS** (Microsoft Disk Operating System) — a text-only, single-tasking, single-user OS. You interacted with it by typing cryptic commands at a `C:\>` prompt.

```
C:\> dir
C:\> copy report.txt D:\backup\
C:\> del oldfile.txt
```

MS-DOS had no graphical interface, no mouse support (initially), no multitasking, and no memory protection. But it was the OS that IBM chose for its Personal Computer, and that choice made Microsoft's fortune.

### 2.2 Early Windows: The Graphical Shell Era (1985–1995)

| Version | Year | Key Innovation |
|---|---|---|
| **Windows 1.0** | 1985 | First GUI; tiled (non-overlapping) windows; largely ignored by the market |
| **Windows 2.0** | 1987 | Overlapping windows; better graphics support |
| **Windows 3.0** | 1990 | First commercially successful version; Program Manager; Virtual Memory support |
| **Windows 3.1** | 1992 | TrueType fonts; multimedia support; "Windows for Workgroups 3.11" added networking |

> **Critical Understanding:** These early Windows versions were **NOT** true operating systems. They were **graphical shells running on top of MS-DOS**. The actual OS underneath was still DOS. This meant they inherited all of DOS's limitations — no true multitasking, no memory protection, frequent crashes.

### 2.3 The Consumer Revolution: Windows 9x (1995–2000)

| Version | Year | Key Innovation |
|---|---|---|
| **Windows 95** | 1995 | Start Menu, Taskbar, long file names, Plug and Play, 32-bit support |
| **Windows 98** | 1998 | USB support, Internet Explorer integration, FAT32 file system |
| **Windows ME** | 2000 | System Restore, Windows Movie Maker; widely regarded as the worst Windows version |

Windows 95 was a watershed moment. It introduced the **Start button** — a single point of entry to every program, setting, and file on the computer. Over 30 years later, we still use the Start Menu.

However, the 9x line was still built partially on the DOS foundation, which made it inherently unstable. The infamous **Blue Screen of Death (BSOD)** became a cultural meme during this era.

### 2.4 The NT Revolution: Enterprise-Grade Windows (1993–Present)

While the consumer Windows line was struggling with stability, a completely separate team was building a **professional-grade OS from scratch**. This was the **Windows NT** (New Technology) project, led by the legendary OS engineer **Dave Cutler** — hired from Digital Equipment Corporation (DEC), where he had designed the VAX/VMS operating system.

| Version | Year | Significance |
|---|---|---|
| **Windows NT 3.1** | 1993 | First NT release; true 32-bit OS; preemptive multitasking; security model |
| **Windows NT 4.0** | 1996 | Windows 95-style interface on the rock-solid NT kernel |
| **Windows 2000** | 2000 | Active Directory; Plug and Play for NT; enterprise staple |
| **Windows XP** | 2001 | **Merged the consumer and NT lines**; beloved for stability and usability |
| **Windows Vista** | 2006 | User Account Control (UAC); Aero Glass UI; criticized for performance |
| **Windows 7** | 2009 | Refined Vista; widely considered one of the best Windows versions |
| **Windows 8 / 8.1** | 2012–2013 | Metro/Modern UI; touch-friendly; removal of Start Menu angered users |
| **Windows 10** | 2015 | "Windows as a Service"; Start Menu returned; Cortana; biannual feature updates |
| **Windows 11** | 2021 | Centered taskbar; rounded corners; Android app support; TPM 2.0 requirement |

> **The Key Insight:** When you use Windows 10 or Windows 11 today, you are running a direct descendant of Dave Cutler's NT kernel from 1993. The NT architecture is the single most important engineering achievement in Windows history — it brought true preemptive multitasking, memory protection, a hardware abstraction layer, and enterprise-grade security to the PC.

### 2.5 Windows Server Editions

Alongside the desktop/workstation line, Microsoft maintains a parallel **server** line:

| Server Version | Year | Desktop Counterpart |
|---|---|---|
| Windows Server 2003 | 2003 | Windows XP |
| Windows Server 2008 / R2 | 2008–2009 | Windows Vista / 7 |
| Windows Server 2012 / R2 | 2012–2013 | Windows 8 / 8.1 |
| Windows Server 2016 | 2016 | Windows 10 |
| Windows Server 2019 | 2018 | Windows 10 |
| Windows Server 2022 | 2021 | Windows 11 |
| Windows Server 2025 | 2024 | Windows 11 |

Windows Server editions include features like Active Directory Domain Services, Hyper-V virtualization, IIS web server, DNS/DHCP server roles, and failover clustering — critical infrastructure for enterprise environments.

---

## Chapter 3: Windows Architecture — Under the Hood

### 3.1 The NT Kernel Architecture (Hybrid Kernel)

The Windows NT kernel is classified as a **Hybrid Kernel** — it combines the performance advantages of a monolithic kernel with some of the modularity of a microkernel.

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER MODE (Ring 3)                          │
│                                                                     │
│   ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐     │
│   │ Applications │  │ Subsystem    │  │  Service Processes   │     │
│   │ (Word, Chrome │  │ DLLs         │  │  (svchost.exe,       │     │
│   │  Games, etc.) │  │ (kernel32.dll│  │   lsass.exe,         │     │
│   │              │  │  user32.dll, │  │   services.exe)      │     │
│   │              │  │  ntdll.dll)  │  │                      │     │
│   └──────────────┘  └──────────────┘  └──────────────────────┘     │
│                                                                     │
│   ┌────────────────────────────────────────────────────────────┐    │
│   │            Environment Subsystems                          │    │
│   │  ┌─────────┐  ┌─────────┐  ┌──────────────────────────┐  │    │
│   │  │ Win32   │  │ POSIX   │  │ Windows Subsystem for    │  │    │
│   │  │(csrss)  │  │(removed)│  │ Linux (WSL2)             │  │    │
│   │  └─────────┘  └─────────┘  └──────────────────────────┘  │    │
│   └────────────────────────────────────────────────────────────┘    │
│                                                                     │
├─────────────────────────── BOUNDARY ────────────────────────────────┤
│                                                                     │
│                       KERNEL MODE (Ring 0)                           │
│                                                                     │
│   ┌────────────────────────────────────────────────────────────┐    │
│   │                    Executive Services                      │    │
│   │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────┐ │    │
│   │  │ Process  │ │ Memory   │ │ I/O      │ │ Object       │ │    │
│   │  │ Manager  │ │ Manager  │ │ Manager  │ │ Manager      │ │    │
│   │  └──────────┘ └──────────┘ └──────────┘ └──────────────┘ │    │
│   │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────┐ │    │
│   │  │ Security │ │ Cache    │ │ Plug and │ │ Config       │ │    │
│   │  │ Ref.     │ │ Manager  │ │ Play     │ │ Manager      │ │    │
│   │  │ Monitor  │ │          │ │ Manager  │ │ (Registry)   │ │    │
│   │  └──────────┘ └──────────┘ └──────────┘ └──────────────┘ │    │
│   └────────────────────────────────────────────────────────────┘    │
│                                                                     │
│   ┌──────────────┐  ┌────────────────────┐  ┌────────────────┐     │
│   │ Windows      │  │ Device Drivers     │  │ Win32k.sys     │     │
│   │ Kernel       │  │ (.sys files)       │  │ (GUI/Graphics  │     │
│   │ (ntoskrnl.   │  │ (NDIS, StorPort,   │  │  subsystem in  │     │
│   │  exe)        │  │  USB drivers, etc.)│  │  kernel mode)  │     │
│   └──────────────┘  └────────────────────┘  └────────────────┘     │
│                                                                     │
│   ┌────────────────────────────────────────────────────────────┐    │
│   │            Hardware Abstraction Layer (HAL)                 │    │
│   │                      (hal.dll)                              │    │
│   └────────────────────────────────────────────────────────────┘    │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
                              │
                    ┌─────────▼──────────┐
                    │     HARDWARE       │
                    │ (CPU, RAM, Disks,  │
                    │  GPU, Network, USB)│
                    └────────────────────┘
```

### 3.2 Ring 0 vs. Ring 3 — CPU Protection Rings

Modern x86 processors provide **four privilege levels** (rings), but Windows uses only two:

| Ring | Name | Who Runs Here | Privileges |
|---|---|---|---|
| **Ring 0** | Kernel Mode | NT Kernel (`ntoskrnl.exe`), HAL, device drivers (`.sys`), `Win32k.sys` | **Full access** to all hardware, all memory, all CPU instructions |
| **Ring 3** | User Mode | All applications, environment subsystems, service processes | **Restricted access** — cannot directly touch hardware; must request services via system calls |

#### Why This Matters
If a buggy application in Ring 3 tries to access memory it doesn't own, the CPU **traps** the violation and the OS terminates only that application — the rest of the system continues running unharmed. This is **memory protection**.

If a buggy driver in Ring 0 accesses invalid memory, there is no safety net — the entire system crashes with a **Blue Screen of Death (BSOD)** because Ring 0 code has unrestricted access.

### 3.3 Key Kernel Components

#### 3.3.1 ntoskrnl.exe — The NT Kernel Image
This is the **heart of Windows**. It contains:
- **The Kernel proper:** Thread scheduling, interrupt handling, trap dispatching, multiprocessor synchronization
- **The Executive:** A set of higher-level services built on top of the kernel

The Executive contains these critical subsystems:

| Executive Component | Function |
|---|---|
| **Process Manager** | Creates, destroys, and manages processes and threads |
| **Memory Manager** | Virtual memory management, paging, section objects, shared memory |
| **I/O Manager** | Manages all input/output operations; routes I/O requests through the device driver stack |
| **Object Manager** | Manages all kernel objects (files, processes, threads, mutexes, events); provides naming and security |
| **Security Reference Monitor** | Enforces security policies; validates access tokens against access control lists (ACLs) |
| **Cache Manager** | Caches file system data in memory for performance |
| **Plug and Play Manager** | Detects hardware changes; loads/unloads device drivers dynamically |
| **Configuration Manager** | Manages the Windows Registry — the centralized database of system and application settings |
| **Power Manager** | Manages power states (sleep, hibernate, shutdown); coordinates with drivers |

#### 3.3.2 hal.dll — The Hardware Abstraction Layer
The HAL sits between the kernel and the physical hardware. It provides a **standardized interface** to the kernel, hiding hardware-specific differences. This allows the same Windows kernel binary to run on different hardware platforms without modification.

Think of the HAL as a **universal adapter** — like a travel plug adapter that lets you use the same charger in any country's electrical outlet.

#### 3.3.3 Win32k.sys — The Windowing and Graphics Subsystem
For performance reasons, Microsoft moved the core window management and GDI (Graphics Device Interface) code from user mode into kernel mode. This is `Win32k.sys`. It handles:
- Window creation and management
- Message passing between windows
- Basic 2D graphics rendering (GDI)
- User input (keyboard, mouse) processing

### 3.4 The Windows Registry

The **Windows Registry** is a hierarchical database that stores configuration settings for the operating system, hardware devices, installed applications, and user preferences. It is the central nervous system of Windows configuration.

#### Registry Structure

The Registry is organized into five top-level **hives** (root keys):

| Hive (Root Key) | Abbreviation | Contents |
|---|---|---|
| `HKEY_LOCAL_MACHINE` | HKLM | Hardware configuration, installed software, system settings (applies to ALL users) |
| `HKEY_CURRENT_USER` | HKCU | Settings for the currently logged-in user (desktop, environment variables, preferences) |
| `HKEY_CLASSES_ROOT` | HKCR | File associations (which program opens `.pdf`, `.docx`, etc.) and COM class registrations |
| `HKEY_USERS` | HKU | Settings for all user profiles on the system |
| `HKEY_CURRENT_CONFIG` | HKCC | Current hardware profile (display settings, printers) |

#### Registry Data Types

| Type | Description | Example |
|---|---|---|
| `REG_SZ` | String value | `"C:\Program Files\App\app.exe"` |
| `REG_DWORD` | 32-bit integer | `0x00000001` (often used for on/off flags) |
| `REG_QWORD` | 64-bit integer | `0x0000000100000000` |
| `REG_BINARY` | Raw binary data | `01 00 14 80 ...` |
| `REG_MULTI_SZ` | Multiple strings | `"value1\0value2\0value3\0"` |
| `REG_EXPAND_SZ` | Expandable string (with environment variables) | `"%SystemRoot%\System32\cmd.exe"` |

#### Accessing the Registry
- **GUI:** `regedit.exe` (Registry Editor)
- **Command Line:** `reg query`, `reg add`, `reg delete`
- **PowerShell:** `Get-ItemProperty`, `Set-ItemProperty`, `New-ItemProperty`

> **⚠ Warning:** Incorrectly editing the Registry can make Windows unbootable. Always back up the Registry before making changes.

---

## Chapter 4: Process Management in Windows

### 4.1 Processes and Threads

In Windows, the **process** is a container — it holds the application's code, data, handles, and one or more **threads**. The thread is the actual unit of execution that the CPU schedules.

| Concept | Definition | Analogy |
|---|---|---|
| **Process** | An instance of a running program; owns memory, handles, and security context | A **factory building** — it has walls, machinery, and resources |
| **Thread** | A unit of execution within a process; shares the process's address space | A **worker inside the factory** — does the actual work using the factory's resources |

A process always has at least one thread (the **primary thread**). Modern applications often create dozens or hundreds of threads for parallel work.

### 4.2 The Process Lifecycle in Windows

```
┌──────────────┐
│  CreateProcess│ ← Application or OS calls CreateProcess() API
│  (Initialized)│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│    READY     │ ← Thread is placed in the ready queue, waiting for CPU time
└──────┬───────┘
       │ (Dispatcher selects this thread)
       ▼
┌──────────────┐
│   RUNNING    │ ← Thread is actively executing on a CPU core
└──────┬───────┘
       │
  ┌────┴────────────────┐
  │                     │
  ▼                     ▼
┌──────────┐    ┌───────────────┐
│ WAITING  │    │  TERMINATED   │ ← Process exits (ExitProcess or TerminateProcess)
│(Blocked) │    └───────────────┘
│ I/O wait │
│ Sleep    │
│ Mutex    │
└────┬─────┘
     │ (Wait condition satisfied)
     ▼
┌──────────────┐
│    READY     │ ← Returns to ready queue
└──────────────┘
```

### 4.3 Key Process Management Tools

| Tool | Type | Purpose |
|---|---|---|
| **Task Manager** (`taskmgr.exe`) | GUI | View running processes, CPU/memory/disk/network usage, startup programs, services |
| **Resource Monitor** (`resmon.exe`) | GUI | Detailed real-time monitoring of CPU, memory, disk, and network per-process |
| **Process Explorer** (Sysinternals) | GUI | Advanced process tree view, handle/DLL inspection, thread analysis |
| **Process Monitor** (Sysinternals) | GUI | Real-time file system, Registry, and process/thread activity monitoring |
| **tasklist** | CLI | List all running processes from Command Prompt |
| **taskkill** | CLI | Terminate processes by PID or name |
| **Get-Process** | PowerShell | List and filter running processes |
| **Stop-Process** | PowerShell | Terminate processes |

### 4.4 Windows Services

A **Windows Service** is a long-running background process (similar to a Linux daemon) that starts automatically at boot (or on demand) and runs without any user being logged in.

Examples include:
- **Windows Update** (`wuauserv`)
- **DNS Client** (`Dnscache`)
- **Print Spooler** (`Spooler`)
- **Windows Defender** (`WinDefend`)
- **Remote Desktop Services** (`TermService`)

#### Managing Services
- **GUI:** `services.msc` (Services management console)
- **CLI:** `sc query`, `sc start`, `sc stop`, `sc config`
- **PowerShell:** `Get-Service`, `Start-Service`, `Stop-Service`, `Set-Service`

### 4.5 CPU Scheduling in Windows

Windows uses a **priority-based, preemptive scheduling** algorithm with **32 priority levels** (0–31):

| Priority Range | Category | Examples |
|---|---|---|
| 0 | Zero Page Thread | Memory manager's zero page thread (lowest priority; fills free pages with zeros) |
| 1–15 | Dynamic (Normal) | Most user applications; priorities can be temporarily boosted |
| 16–31 | Real-Time | Critical system threads, audio/video processing; priorities are fixed |

Key scheduling features:
- **Preemptive:** A higher-priority thread can interrupt a lower-priority thread at any time
- **Round-Robin within same priority:** Threads at the same priority level get equal time slices
- **Priority Boosting:** The OS temporarily boosts a thread's priority when it completes an I/O operation or receives user input (to keep the UI responsive)
- **Quantum (Time Slice):** Default is approximately 2 clock intervals (~15–30 ms on desktop; configurable on servers)
- **Processor Affinity:** Threads can be bound to specific CPU cores

---

## Chapter 5: Memory Management in Windows

### 5.1 Virtual Memory Architecture

Every Windows process gets its own **private virtual address space**:

| Architecture | Virtual Address Space Size |
|---|---|
| 32-bit Windows | 4 GB per process (2 GB user / 2 GB kernel by default; 3 GB/1 GB with `/3GB` flag) |
| 64-bit Windows | 128 TB per process (Windows 10/11); effectively unlimited for practical purposes |

The **Memory Manager** component of the kernel maps virtual addresses to physical RAM (or to the page file on disk) transparently.

### 5.2 Paging and the Page File

- RAM is divided into **4 KB pages** (frames).
- When physical RAM is full, the Memory Manager moves infrequently used pages to the **page file** (`C:\pagefile.sys`) on disk — this is called **paging out** or **swapping**.
- When a process accesses a paged-out page, a **page fault** occurs. The Memory Manager loads the page back into RAM from the page file.
- **Thrashing:** If the system constantly pages data in and out because RAM is severely insufficient, performance degrades catastrophically. This is called thrashing.

#### Page File Configuration
- **Default Location:** `C:\pagefile.sys`
- **Default Size:** System-managed (typically 1x–1.5x physical RAM)
- **Configuration:** System Properties → Advanced → Performance → Virtual Memory
- **PowerShell:** `Get-CimInstance Win32_PageFileSetting`

### 5.3 Memory Pools

The kernel maintains two memory pools for its own use:

| Pool | Description | Usage |
|---|---|---|
| **Non-Paged Pool** | Memory that is **never** paged to disk; always resident in physical RAM | Critical kernel structures, interrupt service routines, device driver buffers that must always be accessible |
| **Paged Pool** | Kernel memory that **can** be paged to disk when not actively in use | Less time-critical kernel data structures |

### 5.4 Memory Protection

Windows enforces strict memory isolation between processes:
- Process A **cannot read or write** Process B's memory (each has its own virtual address space)
- User-mode code **cannot access** kernel-mode memory
- **Data Execution Prevention (DEP):** Marks memory pages as non-executable to prevent code injection attacks
- **Address Space Layout Randomization (ASLR):** Randomizes the base addresses of executables and DLLs to make exploitation harder

### 5.5 Memory Diagnostic Tools

| Tool | Purpose |
|---|---|
| **Task Manager** → Memory tab | Quick overview of total/used/available RAM |
| **Resource Monitor** → Memory tab | Per-process working set, committed memory, shareable vs. private |
| **Performance Monitor** (`perfmon.exe`) | Detailed counters: Pages/sec, Available Bytes, Pool Nonpaged Bytes |
| **Windows Memory Diagnostic** (`mdsched.exe`) | Tests physical RAM for hardware errors |
| **RAMMap** (Sysinternals) | Advanced physical memory usage analysis |

---

## Chapter 6: File System — NTFS and Beyond

### 6.1 NTFS — New Technology File System

NTFS has been the default file system on Windows since Windows NT 3.1 (1993). It is a mature, feature-rich, journaling file system.

#### Key NTFS Features

| Feature | Description |
|---|---|
| **Journaling** | Maintains a transaction log (`$LogFile`) of all metadata changes. If the system crashes during a write, NTFS can replay the log to restore consistency — no manual `chkdsk` needed on every crash |
| **File Permissions (ACLs)** | Every file and folder has an **Access Control List** that specifies exactly which users/groups can read, write, execute, or modify it |
| **Encryption (EFS)** | Encrypting File System — transparent, per-file encryption using the user's certificate |
| **Compression** | Per-file or per-folder NTFS compression (transparent to applications) |
| **Disk Quotas** | Administrators can limit how much disk space each user can consume |
| **Hard Links & Symbolic Links** | Multiple directory entries can point to the same file (hard link) or to another path (symbolic link / junction) |
| **Alternate Data Streams (ADS)** | Files can have multiple data streams; the "Zone.Identifier" stream marks files downloaded from the Internet |
| **Large Volume Support** | Maximum volume size: 256 TB; maximum file size: 256 TB (theoretical, practical limits may vary) |
| **Sparse Files** | Large files with mostly empty data can be stored efficiently without wasting disk space |

#### Master File Table (MFT)

The **MFT** is the heart of NTFS. It is a relational database that contains one record (row) for every file and directory on the volume. Each MFT record is typically 1 KB and stores:
- File name and timestamps
- Security descriptor (permissions)
- Data attribute (for small files, the data itself is stored directly in the MFT record — called a **resident file**)
- Pointers to the disk clusters where the file's data is stored (for larger files)

#### Important NTFS System Files

| File | MFT Entry | Purpose |
|---|---|---|
| `$MFT` | 0 | The Master File Table itself |
| `$MFTMirr` | 1 | Mirror of the first 4 records of the MFT (for recovery) |
| `$LogFile` | 2 | Transaction journal for crash recovery |
| `$Volume` | 3 | Volume name, NTFS version, flags |
| `$Bitmap` | 6 | Cluster allocation bitmap (tracks which clusters are free or in use) |
| `$Boot` | 7 | Boot sector and bootstrap code |
| `$BadClus` | 8 | Records bad clusters on the disk |

### 6.2 ReFS — Resilient File System

Introduced in Windows Server 2012, **ReFS** is designed for maximum data integrity:

| Feature | ReFS vs. NTFS |
|---|---|
| **Data Integrity** | ReFS uses checksums to detect and auto-correct silent data corruption (bit rot) |
| **Scale** | Designed for extremely large volumes (up to 35 PB) |
| **No Boot Support** | Cannot be used as the boot/system volume (still requires NTFS for `C:\`) |
| **No Compression/EFS** | Does not support NTFS compression or EFS encryption |
| **Use Case** | Storage Spaces Direct, Hyper-V virtual machines, archival storage |

### 6.3 FAT32 and exFAT

| File System | Max File Size | Max Volume Size | Use Case |
|---|---|---|---|
| **FAT32** | 4 GB | 2 TB | USB drives, SD cards, cross-platform compatibility |
| **exFAT** | 16 EB (practical: 128 PB) | 128 PB | Large USB drives, SDXC cards, cross-platform (no 4 GB limit) |

### 6.4 File System Commands

| Task | Command Prompt | PowerShell |
|---|---|---|
| List directory contents | `dir` | `Get-ChildItem` (alias: `ls`, `dir`) |
| Create directory | `mkdir foldername` | `New-Item -ItemType Directory -Name "foldername"` |
| Copy file | `copy source destination` | `Copy-Item source destination` |
| Move/rename file | `move source destination` | `Move-Item source destination` |
| Delete file | `del filename` | `Remove-Item filename` |
| Check disk health | `chkdsk C: /f` | `Repair-Volume -DriveLetter C` |
| Format volume | `format D: /fs:NTFS` | `Format-Volume -DriveLetter D -FileSystem NTFS` |
| View disk info | `diskpart` → `list disk` | `Get-Disk`, `Get-Volume`, `Get-Partition` |
| View file permissions | `icacls filename` | `Get-Acl filename` |

---

## Chapter 7: System Interfaces — Shells and System Calls

### 7.1 Command Prompt (cmd.exe)

The **Command Prompt** is the classic Windows command-line shell, a direct descendant of the MS-DOS `COMMAND.COM`. It provides a text-based interface for running commands, batch scripts (`.bat`, `.cmd`), and system utilities.

#### Essential cmd Commands

| Command | Function | Example |
|---|---|---|
| `dir` | List directory contents | `dir C:\Windows\System32` |
| `cd` | Change directory | `cd C:\Users\Vinay` |
| `copy` / `xcopy` / `robocopy` | Copy files | `robocopy C:\source D:\backup /MIR` |
| `type` | Display file contents | `type readme.txt` |
| `ipconfig` | Display network configuration | `ipconfig /all` |
| `ping` | Test network connectivity | `ping google.com` |
| `netstat` | Display network statistics | `netstat -an` |
| `systeminfo` | Display system information | `systeminfo` |
| `sfc /scannow` | Scan and repair system files | `sfc /scannow` |
| `chkdsk` | Check and repair disk | `chkdsk C: /f /r` |
| `tasklist` / `taskkill` | Process management | `taskkill /PID 1234 /F` |
| `shutdown` | Shutdown/restart | `shutdown /r /t 0` |
| `wmic` | WMI query from command line | `wmic os get caption,version` |

### 7.2 PowerShell

**PowerShell** is Microsoft's modern, object-oriented shell and scripting language built on the .NET framework. Unlike traditional shells that pass text between commands, PowerShell passes **.NET objects** — making it immensely more powerful for system administration.

#### PowerShell vs. cmd — A Paradigm Shift

| Feature | cmd.exe | PowerShell |
|---|---|---|
| **Data Model** | Text streams | .NET objects |
| **Piping** | Passes raw text | Passes structured objects with properties and methods |
| **Scripting** | Basic batch files | Full programming language (variables, loops, functions, classes, error handling) |
| **Verb-Noun Naming** | Inconsistent command names | Standardized `Verb-Noun` cmdlets (e.g., `Get-Process`, `Set-Service`) |
| **Remote Management** | Limited | Full remoting via WinRM (`Enter-PSSession`, `Invoke-Command`) |
| **Module System** | None | Extensible module system (Import-Module, Install-Module from PowerShell Gallery) |

#### Essential PowerShell Cmdlets

| Cmdlet | Function | Example |
|---|---|---|
| `Get-Process` | List running processes | `Get-Process \| Sort-Object CPU -Descending \| Select -First 10` |
| `Get-Service` | List services | `Get-Service \| Where-Object {$_.Status -eq 'Running'}` |
| `Get-EventLog` | Query event logs | `Get-EventLog -LogName System -Newest 20` |
| `Get-ChildItem` | List files/folders (like `ls`) | `Get-ChildItem -Recurse -Filter *.log` |
| `Get-Content` | Read file contents (like `cat`) | `Get-Content error.log -Tail 50` |
| `Set-ExecutionPolicy` | Control script execution policy | `Set-ExecutionPolicy RemoteSigned` |
| `Invoke-Command` | Run commands on remote machines | `Invoke-Command -ComputerName Server01 -ScriptBlock {Get-Service}` |
| `Get-WmiObject` / `Get-CimInstance` | Query WMI/CIM | `Get-CimInstance Win32_OperatingSystem` |
| `Test-Connection` | Ping equivalent | `Test-Connection google.com -Count 4` |
| `Export-Csv` | Export to CSV | `Get-Process \| Export-Csv processes.csv` |

### 7.3 Windows System Calls (Win32 API / NT API)

Applications on Windows request kernel services through the **Win32 API** (documented) or the lower-level **NT Native API** (largely undocumented).

#### The System Call Path

```
Application (Ring 3)
    │
    ▼
Win32 API call (e.g., CreateFile())
    │
    ▼
Subsystem DLL (kernel32.dll)
    │
    ▼
ntdll.dll — transition stub (SYSCALL instruction)
    │
    ▼
───── Ring 3 → Ring 0 transition (CPU trap) ─────
    │
    ▼
ntoskrnl.exe — actual kernel implementation (NtCreateFile)
    │
    ▼
I/O Manager → File System Driver → Disk Driver → Hardware
```

#### Common Win32 API Families

| API Family | Purpose | Key Functions |
|---|---|---|
| **File I/O** | File operations | `CreateFile`, `ReadFile`, `WriteFile`, `CloseHandle`, `DeleteFile` |
| **Process/Thread** | Process management | `CreateProcess`, `ExitProcess`, `CreateThread`, `TerminateProcess` |
| **Memory** | Memory management | `VirtualAlloc`, `VirtualFree`, `HeapAlloc`, `HeapFree` |
| **Registry** | Registry operations | `RegOpenKeyEx`, `RegQueryValueEx`, `RegSetValueEx`, `RegCloseKey` |
| **Networking (Winsock)** | Network operations | `socket`, `connect`, `send`, `recv`, `bind`, `listen`, `accept` |
| **Security** | Authentication & authorization | `LogonUser`, `OpenProcessToken`, `AdjustTokenPrivileges` |
| **Synchronization** | Thread coordination | `CreateMutex`, `WaitForSingleObject`, `CreateEvent`, `CreateSemaphore` |

### 7.4 Windows Network Stack

The Windows networking architecture follows a layered model:

```
┌──────────────────────────────────────┐
│     Applications (HTTP, SMB, RDP)    │  ← User Mode
├──────────────────────────────────────┤
│    Winsock (Windows Sockets API)     │
│    WinHTTP / WinINet                 │
├──────────────────────────────────────┤
│         AFD.sys (Ancillary          │  ← Kernel Mode
│         Function Driver)             │
├──────────────────────────────────────┤
│         TDI / WFP (Windows          │
│         Filtering Platform)          │
├──────────────────────────────────────┤
│      TCP/IP Stack (tcpip.sys)        │
│    ┌──────────┬──────────────────┐   │
│    │   TCP    │       UDP        │   │
│    ├──────────┴──────────────────┤   │
│    │         IPv4 / IPv6         │   │
│    └─────────────────────────────┘   │
├──────────────────────────────────────┤
│    NDIS (Network Driver Interface   │
│    Specification) — miniport drivers │
├──────────────────────────────────────┤
│        Network Interface Card        │  ← Hardware
│             (NIC)                    │
└──────────────────────────────────────┘
```

---

## Chapter 8: Device Drivers in Windows

### 8.1 What Are Windows Drivers?

Windows device drivers are kernel-mode (`.sys`) or user-mode (`.dll`) modules that enable the OS to communicate with hardware devices. They translate generic I/O requests from the I/O Manager into device-specific commands.

### 8.2 Driver Models

| Model | Full Name | Description |
|---|---|---|
| **WDM** | Windows Driver Model | Legacy driver framework (Windows 98/2000 era); complex but powerful |
| **WDF** | Windows Driver Frameworks | Modern framework with two sub-frameworks: |
| **KMDF** | Kernel-Mode Driver Framework | Simplified kernel-mode driver development |
| **UMDF** | User-Mode Driver Framework | Drivers that run in user mode for improved stability (a crash doesn't BSOD) |

### 8.3 Driver Signing

Since Windows Vista (64-bit), all kernel-mode drivers **must be digitally signed** by Microsoft or a trusted certificate authority. This prevents malicious or poorly written drivers from being loaded into the kernel, significantly improving system stability and security.

### 8.4 Managing Drivers

| Tool | Purpose |
|---|---|
| **Device Manager** (`devmgmt.msc`) | View all devices and their drivers; update, roll back, disable, or uninstall drivers |
| **Driver Verifier** (`verifier.exe`) | Stress-tests drivers to find bugs (used by developers and advanced troubleshooters) |
| **sigverif.exe** | Scan for unsigned drivers |
| **pnputil.exe** | Command-line driver package management |
| **dism.exe** | Add/remove driver packages from Windows images |
| `driverquery` | List all installed drivers from command line |

---

## Chapter 9: Windows Security Model

### 9.1 Security Architecture Overview

Windows security is built on several foundational mechanisms:

| Component | Function |
|---|---|
| **Security Reference Monitor (SRM)** | Kernel component that enforces access checks; validates tokens against ACLs |
| **Local Security Authority (LSA / lsass.exe)** | User-mode process that handles authentication (password verification, token creation) |
| **Security Access Tokens** | Every process runs with an access token that identifies the user, group memberships, and privileges |
| **Access Control Lists (ACLs)** | Every securable object (file, registry key, process, etc.) has an ACL specifying who can do what |
| **Security Identifiers (SIDs)** | Unique identifiers for users, groups, and computers (e.g., `S-1-5-21-...`) |

### 9.2 User Account Control (UAC)

Introduced in Windows Vista, **UAC** prevents unauthorized changes to the system by requiring administrator approval (via a consent prompt) before any action that requires elevated privileges — even if the user is logged in as an administrator.

#### How UAC Works
1. When an administrator logs in, they receive **two tokens**: a standard user token (used by default) and an administrator token (kept in reserve).
2. Applications run with the **standard** token by default.
3. When an action requires elevation (installing software, modifying system settings), UAC displays a **consent prompt**.
4. If the user approves, the action runs with the administrator token.

### 9.3 Windows Defender and Windows Firewall

| Component | Purpose |
|---|---|
| **Windows Defender Antivirus** | Built-in anti-malware engine; real-time protection, cloud-delivered protection, periodic scanning |
| **Windows Defender Firewall** | Stateful packet filter; controls inbound/outbound network traffic by rules (per-profile: Domain, Private, Public) |
| **Windows Defender SmartScreen** | Blocks known malicious websites and downloads |
| **BitLocker** | Full-disk encryption using AES; protects data if the physical drive is stolen |
| **Credential Guard** | Uses hardware virtualization to isolate credential storage (prevents pass-the-hash attacks) |

### 9.4 Group Policy

**Group Policy** is an infrastructure that allows administrators to centrally manage and configure Windows settings across all computers and users in an Active Directory domain.

- Accessed via `gpedit.msc` (local) or the **Group Policy Management Console** (GPMC) for domain-wide policies
- Policies cover everything: password complexity, screen lock timeout, software installation, USB device restrictions, firewall rules, Windows Update settings, and thousands more
- Policies are stored in **Group Policy Objects (GPOs)** linked to Active Directory sites, domains, or organizational units (OUs)

---

## Chapter 10: Essential Administrative Tools Reference

### 10.1 Microsoft Management Console (MMC) Snap-ins

| Snap-in | Command | Purpose |
|---|---|---|
| Computer Management | `compmgmt.msc` | Central hub: disk management, device manager, event viewer, services, shared folders |
| Disk Management | `diskmgmt.msc` | Create, format, resize, and manage disk partitions |
| Event Viewer | `eventvwr.msc` | View system, application, and security event logs |
| Services | `services.msc` | Start, stop, and configure Windows services |
| Device Manager | `devmgmt.msc` | Manage hardware devices and drivers |
| Local Security Policy | `secpol.msc` | Configure local security settings (audit policies, user rights, etc.) |
| Group Policy Editor | `gpedit.msc` | Edit local Group Policy settings |
| Task Scheduler | `taskschd.msc` | Schedule automated tasks |
| Performance Monitor | `perfmon.msc` | Collect and analyze performance counter data |
| Firewall | `wf.msc` | Windows Defender Firewall with Advanced Security |

### 10.2 Sysinternals Suite

The **Sysinternals Suite** is a legendary collection of advanced Windows utilities created by **Mark Russinovich** and **Bryce Cogswell** (now part of Microsoft). Essential tools include:

| Tool | Purpose |
|---|---|
| **Process Explorer** | Advanced task manager — shows process tree, handles, DLLs, GPU usage |
| **Process Monitor** | Real-time file system, Registry, and process/thread activity |
| **Autoruns** | Shows every program configured to start at boot or login |
| **TCPView** | Real-time network connection viewer (like `netstat` with a GUI) |
| **PsExec** | Execute commands remotely on other Windows machines |
| **Disk2vhd** | Create VHD/VHDX virtual disk images from physical disks |
| **BGInfo** | Display system information on the desktop background |
| **Handle** | Show which process has a file or directory locked |
| **AccessChk** | Show effective permissions for files, registry keys, services |

---

## Chapter 11: Summary

1. **Windows** is the world's most widely used desktop OS, built on the **NT Hybrid Kernel** architecture designed by Dave Cutler.
2. The NT architecture separates the system into **Ring 0 (Kernel Mode)** and **Ring 3 (User Mode)** for stability and security.
3. Key kernel components include `ntoskrnl.exe` (kernel + executive), `hal.dll` (hardware abstraction), and `Win32k.sys` (windowing/graphics).
4. Windows uses **priority-based preemptive scheduling** with 32 priority levels for CPU management.
5. **Virtual memory** with demand paging provides each process its own isolated address space; the **page file** extends physical RAM.
6. **NTFS** is the primary file system — featuring journaling, ACL-based permissions, encryption (EFS), compression, and the Master File Table (MFT).
7. **PowerShell** is the modern system administration shell — object-oriented, remoteable, and built on .NET.
8. The **Win32 API** is the primary programming interface; system calls transition from Ring 3 to Ring 0 via `ntdll.dll`.
9. Windows security is built on **access tokens, ACLs, SIDs, UAC**, and the **Security Reference Monitor**.
10. The **Sysinternals Suite** provides indispensable advanced diagnostic and troubleshooting tools.

---

> *"The advance of technology is based on making it fit in so that you don't really even notice it, so it's part of everyday life."*
> — **Bill Gates**

---

*End of Windows Operating System Study Notes*
