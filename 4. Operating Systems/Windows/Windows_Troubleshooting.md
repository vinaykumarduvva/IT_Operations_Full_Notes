# Windows Troubleshooting — Real-World Scenarios & Diagnostic Procedures

> **"The best troubleshooter is not the one who fixes the most problems, but the one who understands the system deeply enough to find the root cause."**

---

## Scenario 1: Blue Screen of Death (BSOD) — Kernel Panic Analysis

### The Problem
The system suddenly crashes and displays a blue screen with a stop code such as `CRITICAL_PROCESS_DIED`, `IRQL_NOT_LESS_OR_EQUAL`, `PAGE_FAULT_IN_NONPAGED_AREA`, or `SYSTEM_SERVICE_EXCEPTION`. The machine automatically restarts.

### Understanding the Cause
A BSOD occurs when code running in **Ring 0 (kernel mode)** encounters an unrecoverable error. Because kernel-mode code has unrestricted access, the OS cannot isolate the fault — it halts the entire system to prevent data corruption.

Common causes:
- **Faulty device drivers** (the #1 cause of BSODs — especially third-party GPU, audio, or USB drivers)
- **Hardware failures** (defective RAM, overheating CPU, failing hard drive)
- **Corrupted system files** (Windows Update failure, disk corruption)
- **Incompatible software** (antivirus kernel hooks, VPN filter drivers)

### Step-by-Step Diagnostic Procedure

#### Step 1: Note the Stop Code
The BSOD screen displays a stop code (e.g., `IRQL_NOT_LESS_OR_EQUAL`) and sometimes a faulting module (e.g., `nvlddmkm.sys` — NVIDIA display driver). **Write this down** or photograph the screen.

#### Step 2: Check the Event Viewer
```
1. Open Event Viewer: Win + R → eventvwr.msc → Enter
2. Navigate to: Windows Logs → System
3. Look for "Error" or "Critical" events near the timestamp of the crash
4. Look for BugCheck events (Source: "BugCheck") — these contain the stop code and parameters
```

#### Step 3: Analyze the Memory Dump File
Windows writes a crash dump file (by default: `C:\Windows\MEMORY.DMP` or minidumps in `C:\Windows\Minidump\`).

**Using WinDbg (Windows Debugger):**
```
1. Install WinDbg from the Microsoft Store (or the Windows SDK)
2. Open WinDbg → File → Open Dump File → select the .DMP file
3. Run: !analyze -v
4. WinDbg will analyze the crash and identify:
   - The stop code
   - The faulting module (driver or kernel component)
   - The call stack at the time of the crash
   - A probable cause
```

**Using BlueScreenView (free utility by NirSoft):**
```
1. Download and run BlueScreenView
2. It automatically finds and parses minidump files
3. Shows: crash date/time, stop code, faulting driver, and all loaded drivers at the time of crash
4. Drivers highlighted in RED in the lower pane are the likely culprits
```

#### Step 4: Apply the Fix

| Identified Cause | Resolution |
|---|---|
| **Faulty driver** (e.g., `nvlddmkm.sys`) | Update the driver from the manufacturer's website; or roll back: Device Manager → right-click device → Properties → Driver → Roll Back Driver |
| **Defective RAM** | Run `mdsched.exe` (Windows Memory Diagnostic); if errors found, replace the faulty RAM module |
| **Corrupted system files** | Run `sfc /scannow` from an elevated command prompt; follow up with `DISM /Online /Cleanup-Image /RestoreHealth` |
| **Overheating** | Check CPU temperatures with HWiNFO or Core Temp; clean dust from fans/heatsinks; replace thermal paste |
| **Disk errors** | Run `chkdsk C: /f /r` (requires reboot); check S.M.A.R.T. status with `wmic diskdrive get status` |

#### Step 5: Enable Driver Verifier (Advanced)
If the crash is intermittent and the dump analysis is inconclusive:
```
1. Open elevated Command Prompt
2. Run: verifier /standard /all
3. Restart the computer
4. Driver Verifier will stress-test all drivers and force a BSOD
   when it detects a violation — this time with a precise faulting driver
5. IMPORTANT: Disable Driver Verifier after identifying the culprit:
   verifier /reset
   (If the system won't boot, boot into Safe Mode first)
```

---

## Scenario 2: CPU Exhaustion — System Running at 100% CPU

### The Problem
The system becomes extremely slow and unresponsive. Task Manager shows CPU usage at or near 100%.

### Step-by-Step Diagnostic Procedure

#### Step 1: Identify the Offending Process
```
1. Open Task Manager: Ctrl + Shift + Esc
2. Click "More details" if in compact mode
3. Click the "CPU" column header to sort by CPU usage (descending)
4. Identify which process(es) are consuming the most CPU
```

#### Step 2: Investigate the Process

| Process | Likely Cause | Resolution |
|---|---|---|
| **svchost.exe** | Windows Update downloading/installing, or a service gone rogue | Right-click → Go to Services; identify which service within svchost is responsible. Use Resource Monitor for detailed view. If it's Windows Update, let it finish. |
| **System** (PID 4) | A kernel-mode driver is consuming CPU | Use Process Explorer → double-click "System" → Threads tab → sort by CPU. The thread with the highest CPU shows the Start Address — this identifies the driver module. |
| **WmiPrvSE.exe** | WMI Provider Host — often caused by a broken WMI query from monitoring software | Identify the calling process with Process Monitor; restart the WMI service: `Restart-Service winmgmt -Force` |
| **MsMpEng.exe** | Windows Defender performing a scan | Wait for the scan to complete; or add exclusions for large known-safe directories (e.g., build output folders) |
| **SearchIndexer.exe** | Windows Search indexing a large number of files | Wait for indexing to complete (first-time indexing after install is heavy); modify indexed locations |
| **A specific application** | Application bug or infinite loop | Restart the application; update to latest version; contact the vendor |

#### Step 3: Check for Malware
```powershell
# Run a full Windows Defender scan
Start-MpScan -ScanType FullScan
```
Or use a dedicated tool like **Malwarebytes** for a second opinion.

#### Step 4: Performance Monitoring (Long-Term)
```
1. Open Performance Monitor: perfmon.msc
2. Add counters: Processor → % Processor Time (per core and _Total)
3. Add counters: Process → % Processor Time (per process, all instances)
4. Let it run for the duration of the issue
5. Analyze the collected data to identify patterns
```

---

## Scenario 3: Memory Exhaustion — Out of Memory Errors

### The Problem
Applications crash with "Out of Memory" errors. The system becomes sluggish. Task Manager shows very high memory usage.

### Step-by-Step Diagnostic Procedure

#### Step 1: Identify Memory Consumers
```
1. Open Task Manager → Processes tab → sort by "Memory" column
2. Or open Resource Monitor (resmon.exe) → Memory tab
   - Working Set: Total physical memory used by the process
   - Private: Memory used exclusively by this process (not shared)
   - Shareable: Memory that could be shared with other processes
   - Commit: Total virtual memory committed (physical RAM + page file)
```

#### Step 2: Check for Memory Leaks
A **memory leak** occurs when a program continuously allocates memory but never releases it, causing its memory usage to grow indefinitely over time.

```
Use Process Explorer or Performance Monitor:
1. Track "Private Bytes" and "Working Set" for the suspect process over time
2. If Private Bytes grows continuously without ever dropping — it's a memory leak
3. Restart the leaking application/service as a temporary fix
4. Report the bug to the application vendor with evidence (timestamps, growth rate)
```

#### Step 3: Check Page File Configuration
```powershell
# Check current page file settings
Get-CimInstance Win32_PageFileSetting | Format-List *

# Check page file usage
Get-CimInstance Win32_PageFileUsage | Format-List *
```

If the page file is full, increase its size:
```
System Properties → Advanced → Performance Settings → Advanced → Virtual Memory → Change
Set Initial and Maximum sizes to at least 1.5x physical RAM
```

#### Step 4: Check for Kernel Memory Pool Exhaustion
```
Open Task Manager → Performance → Memory
Check "Non-paged pool" and "Paged pool" values
If these are unusually high, a kernel-mode driver is leaking memory
Use poolmon.exe (Windows SDK) to identify which driver pool tag is consuming memory
```

#### Step 5: Long-Term Fix
- **Add more RAM** — the most effective solution for chronic memory pressure
- **Identify and replace leaking applications** with stable alternatives
- **Close unnecessary applications and browser tabs** — each Chrome tab can consume 100+ MB

---

## Scenario 4: File System Corruption Recovery

### The Problem
- Files or folders are suddenly inaccessible
- Error messages like "The file or directory is corrupted and unreadable"
- Drive letters disappear from File Explorer
- The system fails to boot with "BOOTMGR is missing" or "Inaccessible Boot Device"

### Step-by-Step Diagnostic Procedure

#### Step 1: Run Check Disk (CHKDSK)
```cmd
:: Check for errors without fixing (read-only scan)
chkdsk C:

:: Check and fix file system errors
chkdsk C: /f

:: Check and fix errors + scan for bad sectors and recover readable data
chkdsk C: /f /r

:: If the drive is in use (boot drive), you'll be prompted to schedule
:: the check for the next restart
```

**Understanding CHKDSK output:**
- "Windows has made corrections to the file system" = errors were found and fixed
- "X KB in bad sectors" = physical damage on the disk surface; consider replacing the drive
- "File record segment X is unreadable" = MFT corruption; data loss may have occurred

#### Step 2: Repair System Files (SFC + DISM)
```cmd
:: Step A: Scan and repair protected system files
sfc /scannow

:: If SFC reports it cannot fix some files, run DISM first:
:: Step B: Repair the Windows component store (requires Internet)
DISM /Online /Cleanup-Image /RestoreHealth

:: Step C: Run SFC again after DISM
sfc /scannow
```

#### Step 3: Boot Failure Recovery
If Windows won't boot:
```
1. Boot from Windows installation USB/DVD
2. Select "Repair your computer" → Troubleshoot → Command Prompt
3. Run the following:

   :: Rebuild the Boot Configuration Data (BCD)
   bootrec /fixmbr
   bootrec /fixboot
   bootrec /rebuildbcd

   :: If the above fails, rebuild the BCD store entirely:
   bcdedit /export C:\BCD_backup
   attrib C:\Boot\BCD -h -r -s
   ren C:\Boot\BCD BCD.old
   bootrec /rebuildbcd
```

#### Step 4: Data Recovery from Corrupted Drives
```
1. If the drive is physically failing (S.M.A.R.T. warnings, clicking noises):
   - STOP using the drive immediately
   - Connect as secondary drive to a healthy system
   - Use data recovery software: Recuva (free), R-Studio, or TestDisk
   - For critical data: send to a professional data recovery service

2. If the file system is logically corrupted:
   - Try chkdsk /f first
   - Use testdisk (free, open-source) to repair partition tables
   - Use photorec (free) for file carving (recovers files without file system metadata)
```

#### Step 5: Check Disk Health Proactively
```powershell
# Check S.M.A.R.T. status (basic)
Get-PhysicalDisk | Select-Object DeviceId, MediaType, HealthStatus, OperationalStatus

# More detailed S.M.A.R.T. data with CrystalDiskInfo (free GUI tool)
# Look for: Reallocated Sectors, Current Pending Sectors, Uncorrectable Errors
# Any non-zero values in these indicate impending drive failure — BACK UP IMMEDIATELY
```

---

## Scenario 5: Device Driver Failures

### The Problem
- A hardware device stops working (no audio, no Wi-Fi, no display)
- Device Manager shows a yellow triangle (⚠) or red X on a device
- Error codes like "This device cannot start (Code 10)" or "Windows cannot load the device driver for this hardware (Code 39)"

### Step-by-Step Diagnostic Procedure

#### Step 1: Check Device Manager
```
1. Open Device Manager: Win + X → Device Manager
2. Look for devices with:
   - Yellow triangle (⚠): Driver issue
   - Red X: Device disabled
   - Down arrow (↓): Device manually disabled
3. Right-click the problem device → Properties → General tab → check the error code and message
```

#### Step 2: Common Error Codes and Solutions

| Code | Meaning | Solution |
|---|---|---|
| **Code 1** | Device not configured correctly | Update driver |
| **Code 10** | Device cannot start | Update driver; check hardware; uninstall and reinstall device |
| **Code 22** | Device is disabled | Right-click → Enable device |
| **Code 28** | Drivers are not installed | Install drivers from manufacturer website |
| **Code 31** | Device not working properly | Uninstall device, restart, let Windows re-detect |
| **Code 39** | Driver is corrupted or missing | Uninstall driver, restart, reinstall from manufacturer |
| **Code 43** | Device reported a problem and was stopped | Hardware fault likely; try different USB port/slot; check for overheating; update firmware |
| **Code 52** | Driver signature not verified | Install a properly signed driver; or temporarily disable driver signature enforcement |

#### Step 3: Update or Roll Back Drivers
```
Update:
1. Device Manager → right-click device → Update driver → Search automatically
2. If Windows doesn't find an update, go to the manufacturer's website
   (e.g., nvidia.com, realtek.com, intel.com) and download the latest driver

Roll Back (if a recent update broke things):
1. Device Manager → right-click device → Properties → Driver tab
2. Click "Roll Back Driver" (only available if a previous driver version exists)
```

#### Step 4: Reinstall the Driver Completely
```
1. Device Manager → right-click device → Uninstall device
2. Check "Delete the driver software for this device" (if available)
3. Restart the computer
4. Windows will attempt to automatically detect and install a fresh driver
5. If it fails, manually install from the manufacturer
```

#### Step 5: Use Driver Verifier for Intermittent Issues
```cmd
:: Enable standard verification on a specific driver
verifier /standard /driver problematic_driver.sys

:: Restart and reproduce the issue
:: If the driver violates rules, a BSOD with the specific violation will occur
:: Analyze the dump as described in Scenario 1

:: Don't forget to disable verifier afterward:
verifier /reset
```

---

## Scenario 6: Permission and Security Flag Issues

### The Problem
- "Access Denied" when trying to open, modify, or delete a file or folder
- An application cannot write to a directory it needs
- A service fails to start due to insufficient permissions
- User cannot install software despite being an administrator

### Step-by-Step Diagnostic Procedure

#### Step 1: Check Current Permissions
```cmd
:: View permissions on a file or folder
icacls "C:\path\to\file_or_folder"

:: Output example:
:: C:\SecureFolder BUILTIN\Administrators:(OI)(CI)(F)
::                 NT AUTHORITY\SYSTEM:(OI)(CI)(F)
::                 BUILTIN\Users:(OI)(CI)(RX)
```

**Permission flags:**
| Flag | Meaning |
|---|---|
| `F` | Full control |
| `M` | Modify |
| `RX` | Read and execute |
| `R` | Read only |
| `W` | Write |
| `(OI)` | Object Inherit — applies to files in the folder |
| `(CI)` | Container Inherit — applies to subfolders |
| `(I)` | Inherited from parent |

#### Step 2: Take Ownership (if needed)
Sometimes a file is owned by another user, SYSTEM, or TrustedInstaller, preventing even administrators from modifying it.

```cmd
:: Take ownership of a file
takeown /f "C:\path\to\file"

:: Take ownership of a folder and all contents
takeown /f "C:\path\to\folder" /r /d y

:: Grant Full Control to Administrators
icacls "C:\path\to\folder" /grant Administrators:(OI)(CI)(F) /t
```

```powershell
# PowerShell equivalent
$acl = Get-Acl "C:\path\to\folder"
$rule = New-Object System.Security.AccessControl.FileSystemAccessRule(
    "BUILTIN\Administrators", "FullControl", "ContainerInherit,ObjectInherit", "None", "Allow"
)
$acl.AddAccessRule($rule)
Set-Acl "C:\path\to\folder" $acl
```

#### Step 3: UAC Issues
If a user is an administrator but still gets "Access Denied":
```
1. Check if the application is running elevated:
   - Right-click the application → "Run as administrator"
   
2. Check UAC level:
   - Control Panel → User Account Control Settings
   - Default level: "Notify me only when apps try to make changes"
   
3. For scripts/tools that always need elevation, set compatibility:
   - Right-click → Properties → Compatibility → "Run this program as an administrator"
```

#### Step 4: Service Account Permissions
If a Windows service fails with "Access Denied":
```
1. Open services.msc → find the service → Properties → Log On tab
2. Check which account the service runs under:
   - Local System: Highest privileges on the local machine
   - Local Service: Limited privileges, no network credentials
   - Network Service: Limited privileges, presents machine credentials on network
   - Custom account: May lack required permissions
3. Ensure the account has:
   - "Log on as a service" right (configured in Local Security Policy → User Rights Assignment)
   - Appropriate NTFS permissions on files/folders the service needs to access
   - Registry permissions if the service accesses specific registry keys
```

#### Step 5: Audit Access Failures
Enable auditing to see exactly what's being denied:
```
1. Open Local Security Policy (secpol.msc)
2. Navigate to: Local Policies → Audit Policy
3. Enable: "Audit object access" → Failure
4. On the target file/folder: Properties → Security → Advanced → Auditing
5. Add an audit entry for "Everyone" with "Failed" access attempts
6. Reproduce the issue, then check Event Viewer → Windows Logs → Security
7. Look for Event ID 4656 (handle requested) and 4663 (object accessed)
   with "Failure" — these show exactly which permission was missing
```

---

## Scenario 7: Windows Update Failures

### The Problem
Windows Update fails to install updates, showing error codes like `0x80070002`, `0x800f0922`, `0x80073712`, or simply "Something went wrong."

### Step-by-Step Diagnostic Procedure

#### Step 1: Check the Update Log
```powershell
# Generate a readable Windows Update log
Get-WindowsUpdateLog
# This creates a WindowsUpdate.log file on your Desktop
# Open it and search for "FAILED" or "Error" near the timestamp of the failure
```

#### Step 2: Reset Windows Update Components
```cmd
:: Stop related services
net stop wuauserv
net stop cryptSvc
net stop bits
net stop msiserver

:: Rename the update cache folders (forces a fresh download)
ren C:\Windows\SoftwareDistribution SoftwareDistribution.old
ren C:\Windows\System32\catroot2 catroot2.old

:: Restart services
net start wuauserv
net start cryptSvc
net start bits
net start msiserver

:: Try updating again
```

#### Step 3: Use the DISM Tool
```cmd
:: Check for component store corruption
DISM /Online /Cleanup-Image /CheckHealth

:: Scan for corruption
DISM /Online /Cleanup-Image /ScanHealth

:: Repair corruption (downloads repair files from Windows Update)
DISM /Online /Cleanup-Image /RestoreHealth
```

#### Step 4: Manually Install the Update
```
1. Note the KB number of the failing update (e.g., KB5032288)
2. Go to: https://catalog.update.microsoft.com
3. Search for the KB number
4. Download the .msu file for your architecture (x64)
5. Double-click to install manually, or:
   wusa.exe KB5032288.msu /quiet /norestart
```

---

## Scenario 8: Network Connectivity Issues

### The Problem
- Cannot access the Internet or specific network resources
- "No Internet Access" indicator on the network icon
- DNS resolution failures
- Intermittent disconnections

### Step-by-Step Diagnostic Procedure

#### Step 1: Basic Connectivity Tests
```cmd
:: Check current IP configuration
ipconfig /all

:: Test local network (ping the default gateway)
ping 192.168.1.1

:: Test Internet connectivity (ping a public IP)
ping 8.8.8.8

:: Test DNS resolution
nslookup google.com
ping google.com
```

**Interpretation:**
| Test Result | Diagnosis |
|---|---|
| Gateway ping fails | Local network issue (cable, Wi-Fi, NIC, DHCP) |
| Gateway OK, 8.8.8.8 fails | Routing or firewall issue between your network and the Internet |
| 8.8.8.8 OK, DNS fails | DNS server issue — try changing DNS to `8.8.8.8` or `1.1.1.1` |
| Everything works but app fails | Application-level issue (proxy, firewall rule, port blocked) |

#### Step 2: Reset Network Stack
```cmd
:: Flush DNS cache
ipconfig /flushdns

:: Release and renew DHCP lease
ipconfig /release
ipconfig /renew

:: Reset Winsock catalog (fixes corrupted network socket settings)
netsh winsock reset

:: Reset TCP/IP stack
netsh int ip reset

:: Restart the computer after these commands
```

#### Step 3: Check Firewall Rules
```powershell
# List all firewall rules
Get-NetFirewallRule | Where-Object {$_.Enabled -eq 'True'} | Format-Table Name, Direction, Action

# Check if a specific port is blocked
Test-NetConnection -ComputerName google.com -Port 443

# Temporarily disable firewall for testing (re-enable immediately after)
Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled False
# TEST CONNECTIVITY
Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled True
```

---

## Quick Reference: Diagnostic Command Cheat Sheet

| Diagnostic Area | Command | Purpose |
|---|---|---|
| **System Info** | `systeminfo` | Comprehensive system details |
| **Uptime** | `systeminfo \| find "Boot Time"` | Last boot time |
| **Event Logs** | `Get-EventLog -LogName System -EntryType Error -Newest 20` | Recent errors |
| **Disk Health** | `wmic diskdrive get status,model` | S.M.A.R.T. status |
| **RAM Test** | `mdsched.exe` | Memory diagnostic |
| **File Integrity** | `sfc /scannow` | System file checker |
| **Component Store** | `DISM /Online /Cleanup-Image /RestoreHealth` | Repair Windows image |
| **Driver List** | `driverquery /v` | All installed drivers |
| **Open Ports** | `netstat -an` | Active connections and listening ports |
| **Boot Diagnostics** | `msconfig` | Configure boot options, safe boot |
| **Startup Programs** | `Task Manager → Startup tab` or Autoruns | What runs at boot |
| **Reliability History** | `perfmon /rel` | Timeline of crashes, errors, and installs |

---

*End of Windows Troubleshooting Guide*
