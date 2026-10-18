# Windows Troubleshooting — Real-World Scenarios & Diagnostic Procedures

> **"The best troubleshooter is not the one who fixes the most problems, but the one who understands the system deeply enough to find the root cause."**

**New to troubleshooting?** Begin with the shared [Troubleshooting Foundations field guide](../../1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) for safe first checks, data-protection warnings, and an escalation checklist.

**Scenario convention:** Follow the [Troubleshooting Documentation Standard](../../Troubleshooting_Standards.md) for levels, safety labels, verification, and escalation evidence.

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

## Scenario 9: Slow Boot & Startup Optimization

### The Problem
The computer takes 3–5 minutes (or more) from power-on to a usable desktop. Users see a black screen, a spinning wheel, or the desktop appears but remains unresponsive for an extended period. This is one of the most common end-user complaints.

### Understanding the Cause (Beginner-Friendly)
When Windows boots, it must load the kernel, start essential services, apply Group Policy, connect to the network, and then launch all programs configured to run at startup. Any of these steps can be slow:
- **Too many startup programs:** Each program added to startup extends boot time.
- **Slow or failing hard drive:** A traditional HDD with bad sectors takes much longer than an SSD.
- **Heavy Group Policy processing:** In domain environments, GPOs can take minutes to apply (especially if they map network drives or install printers).
- **Windows Update pending operations:** After an update, the first boot applies changes and can be slow.

### Step-by-Step Diagnostic Procedure

#### Step 1: Measure Boot Time
```powershell
# Check last boot time
systeminfo | findstr /C:"System Boot Time"

# Use the Event Viewer to see exact boot duration:
# Event Viewer → Applications and Services Logs → Microsoft → Windows → Diagnostics-Performance → Operational
# Look for Event ID 100 — "Windows has started"
# The "BootTime" field shows total boot duration in milliseconds
Get-WinEvent -LogName "Microsoft-Windows-Diagnostics-Performance/Operational" -MaxEvents 5 |
    Where-Object { $_.Id -eq 100 } |
    ForEach-Object { [PSCustomObject]@{
        Date = $_.TimeCreated
        BootTimeSeconds = [math]::Round($_.Properties[1].Value / 1000, 1)
    }} | Format-Table
```

#### Step 2: Identify Slow Startup Programs
```
1. Open Task Manager: Ctrl + Shift + Esc
2. Click the "Startup" tab
3. Sort by "Startup Impact" — disable any "High" impact programs you don't need at boot
4. Right-click → Disable
```

```powershell
# PowerShell: List all startup items
Get-CimInstance Win32_StartupCommand | Select-Object Name, Command, Location | Format-Table -AutoSize
```

#### Step 3: Analyze Boot with Windows Performance Recorder
For advanced analysis:
```powershell
# Record a boot trace
# 1. Open Command Prompt as Administrator:
xperf -on DiagEasy+Latency -stackwalk Profile -BufferSize 512 -MaxBuffers 512 -MaxFile 1024 -FileMode Circular
# 2. Reboot, let boot complete
# 3. Stop trace: xperf -stop
# 4. Analyze with Windows Performance Analyzer (WPA)
```

#### Step 4: Remediation

| Cause | Fix |
|---|---|
| **Too many startup programs** | Disable non-essential items in Task Manager → Startup tab |
| **Slow HDD** | Upgrade to an SSD — the single most impactful performance improvement |
| **Outdated drivers** | Update chipset, storage controller, and BIOS/UEFI firmware |
| **Heavy services** | Check `services.msc` for unnecessary services set to "Automatic" |
| **Pending updates** | Let Windows Update complete: `Settings → Update & Security → Check for Updates` |
| **Fast Startup issues** | Disable Fast Startup if causing problems: `powercfg -h off` |

---

## Scenario 10: Disk Space Exhaustion & Cleanup

### The Problem
The user receives a warning: `"Low Disk Space — You are running out of disk space on Local Disk (C:)"`. Applications crash, Windows Update fails, and the system becomes unstable. In extreme cases, the system cannot boot properly.

### Understanding the Cause (Beginner-Friendly)
Disk space fills up gradually from:
- **Windows Update cache:** Downloaded updates accumulate in `C:\Windows\SoftwareDistribution`.
- **Temporary files:** Application crashes and installations leave orphaned temp files.
- **User data:** Downloads folder, desktop, and browser caches grow without limit.
- **System Restore points:** Each restore point consumes several gigabytes.
- **Hibernation file:** `hiberfil.sys` consumes RAM-sized space (e.g., 16 GB RAM = 16 GB file).
- **WinSxS (Component Store):** Windows keeps old versions of updated system files for rollback.

### Step-by-Step Diagnostic Procedure

#### Step 1: Identify What's Consuming Space
```powershell
# Check drive space
Get-PSDrive -PSProvider FileSystem | Select-Object Name,
    @{N="Used(GB)";E={[math]::Round($_.Used/1GB,2)}},
    @{N="Free(GB)";E={[math]::Round($_.Free/1GB,2)}},
    @{N="Total(GB)";E={[math]::Round(($_.Used+$_.Free)/1GB,2)}}

# Find largest folders on C: drive
Get-ChildItem -Path "C:\" -Directory -Force -ErrorAction SilentlyContinue |
    ForEach-Object { [PSCustomObject]@{
        Folder = $_.FullName
        SizeGB = [math]::Round((Get-ChildItem $_.FullName -Recurse -Force -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum/1GB, 2)
    }} | Sort-Object SizeGB -Descending | Select-Object -First 15 | Format-Table -AutoSize
```

#### Step 2: Run Disk Cleanup (Built-In)
```cmd
:: Launch Disk Cleanup with system file options
cleanmgr /d C: /sageset:1
:: Check all options including Windows Update Cleanup and Previous Installations
cleanmgr /d C: /sagerun:1
```

```powershell
# Automated cleanup via DISM
DISM /Online /Cleanup-Image /StartComponentCleanup /ResetBase

# Clear Windows temp files
Remove-Item -Path "$env:TEMP\*" -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item -Path "C:\Windows\Temp\*" -Recurse -Force -ErrorAction SilentlyContinue
```

#### Step 3: Check and Reduce Specific Space Consumers
```powershell
# Check hibernation file size and disable if not needed
Get-Item "C:\hiberfil.sys" -Force -ErrorAction SilentlyContinue | Select-Object Length
# Disable hibernation to free space:
powercfg -h off

# Check System Restore usage
vssadmin list shadowstorage
# Reduce System Restore allocation:
vssadmin resize shadowstorage /for=C: /on=C: /maxsize=5GB

# Check WinSxS (Component Store) size
DISM /Online /Cleanup-Image /AnalyzeComponentStore
```

#### Step 4: Remediation

| Space Consumer | Fix |
|---|---|
| **Windows Update cache** | Run Disk Cleanup with "Windows Update Cleanup" checked |
| **Temp files** | Delete `%TEMP%` and `C:\Windows\Temp` contents |
| **Downloads folder** | Review and delete old downloads |
| **Hibernation** | `powercfg -h off` (saves RAM-equivalent space) |
| **System Restore** | Reduce allocation or delete old restore points |
| **WinSxS** | `DISM /Online /Cleanup-Image /StartComponentCleanup /ResetBase` |
| **Browser cache** | Clear cache in Chrome/Edge settings, or enable auto-clear on exit |

---

## Scenario 11: Printer & Peripheral Troubleshooting

### The Problem
A user reports that their printer is not working. Symptoms include:
- Print jobs sit in the queue but never print.
- The printer is listed as "Offline" even though it's powered on and connected.
- The printer produces blank pages or garbled text.
- A newly connected USB device (scanner, headset, webcam) is not recognized.

### Step-by-Step Diagnostic Procedure

#### Step 1: Check Printer Queue for Stuck Jobs
```powershell
# View all print jobs in the queue
Get-PrintJob -PrinterName "HP LaserJet Pro" | Format-Table Id, DocumentName, JobStatus

# Clear a stuck print queue
Stop-Service Spooler -Force
Remove-Item -Path "C:\Windows\System32\spool\PRINTERS\*" -Force
Start-Service Spooler
```

#### Step 2: Verify Printer Connectivity
```powershell
# For network printers — test connectivity
Test-NetConnection -ComputerName "192.168.1.100" -Port 9100   # Raw printing port
Test-NetConnection -ComputerName "192.168.1.100" -Port 631    # IPP (Internet Printing Protocol)

# Check printer status
Get-Printer | Select-Object Name, PortName, PrinterStatus, DriverName | Format-Table
```

#### Step 3: Fix Common Issues

| Symptom | Diagnosis | Fix |
|---|---|---|
| **"Offline" status** | Network issue or WSD port mismatch | Re-add printer using direct IP port instead of WSD |
| **Jobs stuck in queue** | Print Spooler service hung | Clear spooler: `Stop-Service Spooler; Remove-Item C:\Windows\System32\spool\PRINTERS\*; Start-Service Spooler` |
| **Garbled output** | Wrong driver or corrupt driver | Uninstall and reinstall the printer driver from the manufacturer website |
| **Blank pages** | Empty cartridge or hardware issue | Check ink/toner levels; run printer's built-in cleaning utility |
| **USB device not recognized** | Missing driver or bad port | Try a different USB port; check Device Manager for unknown devices; install drivers |

#### Step 4: Reinstall a Printer from Scratch
```powershell
# Remove existing printer
Remove-Printer -Name "HP LaserJet Pro"

# Add printer with direct IP port (more reliable than WSD)
Add-PrinterPort -Name "IP_192.168.1.100" -PrinterHostAddress "192.168.1.100"
Add-Printer -Name "HP LaserJet Pro" -DriverName "HP Universal Printing PCL 6" -PortName "IP_192.168.1.100"
```

---

## Scenario 12: Application Crashes & Compatibility Issues

### The Problem
An application freezes, displays `"[Application] has stopped working"`, or crashes silently. Some older applications that worked on Windows 10 fail on Windows 11 with errors about missing DLLs or incompatible versions.

### Step-by-Step Diagnostic Procedure

#### Step 1: Check Event Viewer for Crash Details
```powershell
# Find recent application crash events
Get-WinEvent -LogName Application -MaxEvents 50 |
    Where-Object { $_.Id -eq 1000 -or $_.Id -eq 1026 } |
    Select-Object TimeCreated, Id,
        @{N="AppName";E={$_.Properties[0].Value}},
        @{N="AppVersion";E={$_.Properties[1].Value}},
        @{N="FaultModule";E={$_.Properties[3].Value}},
        @{N="ExceptionCode";E={$_.Properties[6].Value}} |
    Format-Table -AutoSize

# Event ID 1000 = Application Error (crash with exception)
# Event ID 1026 = .NET Runtime Error
```

#### Step 2: Check Reliability Monitor
```
1. Open: perfmon /rel
2. This shows a timeline of application crashes, Windows failures, and software installs
3. Click on a red X to see which application crashed and the error details
4. Useful for finding patterns (e.g., app crashes every day at 2 PM = scheduled task conflict)
```

#### Step 3: Run in Compatibility Mode
For older applications that don't work on newer Windows versions:
```
1. Right-click the application → Properties → Compatibility tab
2. Check "Run this program in compatibility mode for:"
3. Select the OS version the app was designed for (e.g., Windows 7, Windows 8)
4. Also try: "Run as administrator" and "Disable fullscreen optimizations"
```

#### Step 4: Repair or Reinstall the Application
```powershell
# Check if the app has a built-in repair option
# Settings → Apps → Installed Apps → Select app → Modify / Repair

# For Microsoft Store apps:
Get-AppxPackage *appname* | Reset-AppxPackage

# For Office apps:
# Control Panel → Programs → Microsoft 365 → Change → Quick Repair (or Online Repair)
```

---

## Scenario 13: Group Policy Not Applying (Domain Environments)

### The Problem
In a corporate Active Directory environment, a Group Policy setting (mapped drive, software installation, security setting, or desktop restriction) is not taking effect on a user's computer. The policy works for other users or computers in the same OU.

### Step-by-Step Diagnostic Procedure

#### Step 1: Check Which Policies Are Applied
```powershell
# Generate a full Group Policy results report
gpresult /R
# Scroll through the output to see:
# - Applied Group Policy Objects (GPOs)
# - Denied Group Policy Objects (and the reason)

# For a detailed HTML report:
gpresult /H C:\Temp\GPReport.html
# Open the HTML file — it shows every setting and whether it succeeded or failed
```

#### Step 2: Force a Group Policy Update
```cmd
:: Force an immediate Group Policy refresh (doesn't require reboot)
gpupdate /force

:: If policies still don't apply, try with a reboot:
gpupdate /force /boot /logoff
```

#### Step 3: Common Reasons GPO Doesn't Apply

| Reason | Diagnostic Check | Fix |
|---|---|---|
| **Computer not in the correct OU** | `gpresult /R` shows OU path | Move computer to the correct OU in ADUC |
| **Security filtering excludes the user/computer** | Check GPO → Scope → Security Filtering | Add the user/group to Security Filtering |
| **WMI filter blocking** | GPO has a WMI filter that evaluates to false | Check the WMI query; test manually: `wmic path Win32_OperatingSystem get Caption` |
| **GPO link disabled** | GPO is linked to OU but the link is disabled | Enable the link in GPMC |
| **Loopback processing** | Computer and user are in different OUs | Configure Loopback Processing Mode if needed |
| **DNS/DC connectivity** | Client can't reach a domain controller | Check `nltest /dsgetdc:corp.com`; fix DNS |
| **Slow link detection** | Client on VPN detected a "slow link" and skipped GPO | Adjust slow link threshold or configure GPO to apply over slow links |

#### Step 4: Detailed Troubleshooting
```powershell
# Check DC connectivity and site assignment
nltest /dsgetdc:corp.com
nltest /dsgetsite

# Check if the client can read the SYSVOL share (GPO files)
dir \\corp.com\SYSVOL\corp.com\Policies

# Test GPO replication between DCs
repadmin /replsummary
```

---

## Scenario 14: Remote Desktop (RDP) Connection Failures

### The Problem
An administrator or remote worker attempts to connect to a machine via Remote Desktop and receives one of these errors:
- `"Remote Desktop can't connect to the remote computer"`
- `"The connection was denied because the user account is not authorized for remote login"`
- `"An authentication error has occurred. The function requested is not supported"` (CredSSP error)
- Connection hangs at `"Configuring remote session..."` then drops

### Step-by-Step Diagnostic Procedure

#### Step 1: Verify RDP is Enabled on the Target Machine
```powershell
# Check if Remote Desktop is enabled
Get-ItemProperty -Path "HKLM:\System\CurrentControlSet\Control\Terminal Server" -Name fDenyTSConnections
# fDenyTSConnections = 0 means RDP is ENABLED
# fDenyTSConnections = 1 means RDP is DISABLED

# Enable RDP via PowerShell (if disabled):
Set-ItemProperty -Path "HKLM:\System\CurrentControlSet\Control\Terminal Server" -Name fDenyTSConnections -Value 0
Enable-NetFirewallRule -DisplayGroup "Remote Desktop"
```

#### Step 2: Test Network Connectivity to RDP Port
```powershell
# RDP uses TCP port 3389 by default
Test-NetConnection -ComputerName "server01.corp.com" -Port 3389

# If TcpTestSucceeded = False:
# 1. Check if Windows Firewall is blocking: Get-NetFirewallRule -DisplayName "*Remote Desktop*"
# 2. Check if a network firewall is blocking port 3389
# 3. Check if the RDP port was changed: Get-ItemProperty -Path "HKLM:\System\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp" -Name PortNumber
```

#### Step 3: Fix Common RDP Errors

| Error | Cause | Fix |
|---|---|---|
| **"User account not authorized"** | User not in "Remote Desktop Users" group | Add user: `net localgroup "Remote Desktop Users" jdoe /add` |
| **CredSSP / NLA error** | Network Level Authentication mismatch or outdated CredSSP | Apply Windows updates on both client and server; or temporarily disable NLA |
| **Black screen after connecting** | Display driver issue or session conflict | Try `Ctrl+Alt+End` → Sign out; connect with `/admin` switch: `mstsc /v:server01 /admin` |
| **"Remote session disconnected"** | Licensing issue (RD Session Host) | Check RDS licensing: `licmgr.exe`; install valid CALs |
| **Slow/laggy session** | Bandwidth or display settings | Reduce color depth; disable visual effects; use UDP transport (RDP 8+) |

#### Step 4: Connect Using Command Line
```cmd
:: Quick RDP connection from command line
mstsc /v:server01.corp.com

:: Connect to admin session (bypasses normal session limit)
mstsc /v:server01.corp.com /admin

:: Connect with specific screen size
mstsc /v:server01.corp.com /w:1920 /h:1080
```

---

## Scenario 15: Windows Sign-In Fails or a Temporary User Profile Loads

### The Problem
A person can reach the Windows sign-in screen but sees **“We can’t sign in to your account,”** is placed in a temporary profile, finds an empty desktop, or receives **“The User Profile Service failed the sign-in.”** The profile may work on a different device, and the original files are often still on the disk.

### Understanding the Cause (Beginner-Friendly)
A Windows account and its **profile** are related but different. The account proves who the person is; the profile is the local folder and settings Windows loads for that person. A full disk, bad permissions, antivirus lock, interrupted update, or damaged profile registry entry can stop Windows from loading the profile even when the password is correct.

> **Data-safety rule:** A temporary profile does not mean the original files are gone. Do not delete `C:\Users\<name>`, reset the account, or create a replacement profile until an authorized administrator has located and backed up the original data.

### Step-by-Step Diagnostic Procedure

#### Step 1: Confirm What Loaded

1. Note the full message and the account name.
2. Check whether the desktop looks new and whether the expected user folder is still present under `C:\Users`.
3. Sign out and try once more. If it is a managed device, also confirm that the user is using the correct work account rather than a personal Microsoft account.
4. Check that the system drive has free space; a full drive can prevent profile and sign-in services from writing required files.

```powershell
# Check current identity and profile path
whoami
$env:USERPROFILE

# Check free space on local drives
Get-PSDrive -PSProvider FileSystem | Select-Object Name,
    @{N='FreeGB';E={[math]::Round($_.Free / 1GB, 2)}}
```

#### Step 2: Read the Profile Service Events

Open **Event Viewer → Windows Logs → Application** and filter for source **User Profile Service**, or use:

```powershell
Get-WinEvent -LogName Application -MaxEvents 100 |
    Where-Object { $_.ProviderName -eq 'Microsoft-Windows-User Profiles Service' } |
    Select-Object TimeCreated, Id, LevelDisplayName, Message |
    Format-List
```

Useful event IDs include `1500`, `1508`, `1511`, and `1515`. Read the message: it commonly names a file, registry location, permission, or disk-space condition that is preventing the profile from loading.

#### Step 3: Rule Out the Common, Reversible Causes

| Finding | Meaning | Safe next action |
|---|---|---|
| Only one failed sign-in, no profile errors | Transient sign-in or network issue | Restart normally, then retry once |
| Drive nearly full | Profile cannot write settings | Free space using approved cleanup; do not delete user files blindly |
| Filesystem or disk errors | Storage may be unreliable | Back up data and follow the file-system/disk-health scenario |
| Endpoint security quarantined a profile file | A security product may be blocking load | Ask the security administrator to review the detection; do not add a broad exclusion |
| Temporary profile appears every time | Profile is damaged or inaccessible | Escalate for backup and profile repair/migration |

#### Step 4: Repair or Rebuild Under an Approved Support Process

Profile registry and permissions changes can make a working account unusable. An authorized administrator should first back up the user’s documents, desktop, browser data, and application-specific data; then follow the organization’s profile-repair procedure or migrate the user to a newly created profile. Reinstalling the operating system is a last resort, not the first repair.

#### Step 5: Verify the Result

Have the user sign in, open a known file, check desktop/documents, and launch the affected application. Confirm that the profile path is the intended one and that no temporary-profile warning remains.

---

## Scenario 16: A Windows Service Will Not Start or Stops Immediately

### The Problem
An application reports that its service is unavailable, a printer queue never processes jobs, a web server cannot listen, or Services shows **Stopped**, **Start Pending**, or **“Error 1053: The service did not respond.”**

### Understanding the Cause (Beginner-Friendly)
A service is an application that runs in the background, usually before anyone signs in. It can fail because of a bad configuration, a missing dependency, a denied service account, a port conflict, insufficient disk space, or an application crash. Repeatedly clicking **Start** does not identify which of these caused the failure.

### Step-by-Step Diagnostic Procedure

#### Step 1: Inspect Status, Startup Type, and Dependencies

```powershell
# Replace ContosoService with the service's real service name (not necessarily its display name)
Get-Service -Name 'ContosoService' | Format-List Name, DisplayName, Status, StartType

# See the process ID and last status reported by the Service Control Manager
sc.exe queryex ContosoService

# List services that must be available first
Get-CimInstance Win32_DependentService |
    Where-Object { $_.Dependent -match 'ContosoService' } |
    Select-Object Antecedent, Dependent
```

If a dependency is stopped, investigate **why** that dependency stopped before changing the dependent service.

#### Step 2: Read the Exact Failure Event

```powershell
# Service Control Manager events from the last 24 hours
Get-WinEvent -FilterHashtable @{ LogName = 'System'; ProviderName = 'Service Control Manager'; StartTime = (Get-Date).AddDays(-1) } |
    Select-Object TimeCreated, Id, LevelDisplayName, Message |
    Format-List
```

Also check the application’s own log. Event `7000`, `7001`, `7009`, `7031`, or `7034` is a clue, not a complete diagnosis; the adjacent message normally identifies the failed dependency, timeout, or executable.

#### Step 3: Check the Service’s Basic Requirements

| Check | Why it matters | Example evidence |
|---|---|---|
| Configuration syntax | A malformed config can cause an immediate exit | Service/application log names a line or file |
| Service account | Password, “Log on as a service,” or file permission may be wrong | Event log shows logon failure or access denied |
| Port availability | Two services cannot listen on the same IP/port | `netstat -ano` shows another PID using the port |
| Disk space and file path | The service must read binaries and write logs/data | Missing path, access denied, or full volume |
| Recent change | Update, certificate renewal, or policy may be the trigger | Change record matches first failure time |

```powershell
# Example: find which process is using TCP port 8080
Get-NetTCPConnection -LocalPort 8080 -ErrorAction SilentlyContinue |
    Select-Object LocalAddress, LocalPort, State, OwningProcess
```

#### Step 4: Restart Only When It Is Safe

For a non-production or approved maintenance window, a restart can confirm whether the failure is transient:

```powershell
# This interrupts the service. Use only with authorization.
Restart-Service -Name 'ContosoService'
Get-Service -Name 'ContosoService'
```

If it stops again, preserve the logs and escalate with the event IDs, service name, startup type, account type (not password), dependency status, and any recent changes. Do not change a service account to Local System or disable security controls merely to make it start.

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
| **Boot Trace** | `Get-WinEvent -LogName "Microsoft-Windows-Diagnostics-Performance/Operational"` | Detailed boot timing |
| **Disk Space** | `Get-PSDrive -PSProvider FileSystem` | Drive usage summary |
| **Print Queue** | `Get-PrintJob -PrinterName "printer"` | View and manage print jobs |
| **Group Policy** | `gpresult /R` or `gpresult /H report.html` | GPO application status |
| **RDP Status** | `Test-NetConnection -Port 3389` | Remote Desktop connectivity |
| **App Crashes** | `Get-WinEvent -LogName Application -Id 1000` | Application error events |
| **Profile Load** | User Profile Service events; `$env:USERPROFILE` | Identify temporary/damaged profile without deleting data |
| **Service Failure** | `Get-Service`, `sc.exe queryex`, Service Control Manager events | Identify dependency, account, configuration, or port failure |

---

*End of Windows Troubleshooting Guide*
