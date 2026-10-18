# macOS Troubleshooting — Real-World Scenarios & Diagnostic Procedures

> **"macOS combines modern UNIX diagnostic rigor with proprietary Apple silicon and security frameworks. Troubleshooting effectively requires mastering the Mach-BSD hybrid kernel, the unified logging subsystem, APFS storage containers, and hardware root-of-trust guardrails."**

**New to troubleshooting?** Begin with the shared [Troubleshooting Foundations field guide](../../1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) for safe first checks, data-protection warnings, and an escalation checklist.

**Scenario convention:** Follow the [Troubleshooting Documentation Standard](../../Troubleshooting_Standards.md) for levels, safety labels, verification, and escalation evidence.

---

## Scenario 1: Kernel Panic & System Crash Analysis (Mach Traps & Kext Crashes)

### The Problem
A Mac workstation unexpectedly freezes, restarts with a black screen displaying a multilingual warning message ("Your computer restarted because of a problem..."), or halts abruptly during heavy graphics, virtualization, or audio processing workloads.

```text
Anonymous UUID:       A1B2C3D4-E5F6-7890-ABCD-1234567890AB

Sun Oct 12 14:22:18 2026

*** Panic Report ***
panic(cpu 4 caller 0xfffffe0018a42b10): "Kernel trap at 0xfffffe0019b248a0, type 14=page fault"
Debugger called: <panic>
Backtrace (CPU 4), Frame : Return Address
0xfffffe1048b237c0 : 0xfffffe001890e4f0 mach_kernel : _panic + 0x1c4
0xfffffe1048b23810 : 0xfffffe0018a42b10 mach_kernel : _kernel_trap + 0x768
0xfffffe1048b23990 : 0xfffffe00188ef394 mach_kernel : _trap_from_kernel + 0x134
Kernel Extensions in backtrace:
   com.vendor.driver.virtualaudio(2.4.1)[E4B1A0...]->kext sub-slice
BSD process name corresponding to current thread: coreaudiod
```

---

### Understanding the Cause
A **macOS Kernel Panic** occurs when the XNU kernel detects an unrecoverable condition in Ring 0 (kernel space) or EL1 on Apple Silicon. Common root causes:
1. **Third-Party Kernel Extensions (`.kext`):** Legacy out-of-tree drivers (VPN clients, virtualization hypervisors, audio capture devices) executing invalid pointer dereferences.
2. **Apple Silicon Hardware Faults:** Unrecoverable memory controller bit errors or GPU command queue timeouts.
3. **APFS Metadata Corruption:** Structural inconsistencies in the storage container during paging.
4. **Sleep/Wake Failures:** Thunderbolt docks or USB-C controllers failing to respond to kernel power management transitions.

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Locate and Extract the Panic Log
macOS automatically saves panic logs in the unified diagnostic directory:
```bash
# List recent kernel panic diagnostic reports
ls -la /Library/Logs/DiagnosticReports/panic-*.ips
ls -la /Library/Logs/DiagnosticReports/Kernel-*.ips

# View the most recent panic report
cat /Library/Logs/DiagnosticReports/panic-*.ips | head -50
```

#### Step 2: Decode the Panic Header
Inspect the first 30 lines of the crash report:
1. **`panic(...)` string:** Identifies the trap category:
   - `type 14=page fault`: Kernel code tried to access unmapped or protected memory.
   - `Mach reboot / watchdog`: System watchdog triggered due to an un-interruptible lockup.
   - `PPL violation` (Page Protection Layer): Attempt to modify kernel page tables without authorization (security violation).
2. **`Kernel Extensions in backtrace`:**
   - If an extension appears under this line (e.g., `com.vendor.driver.virtualaudio`), that third-party extension caused the crash!
   - If only `mach_kernel` appears, suspect hardware RAM, Apple internal graphics drivers, or corrupted storage.

#### Step 3: Boot into Safe Mode
Safe Mode disables all third-party kernel extensions, forces directory checks, and clears dynamic kernel caches:

##### On Apple Silicon (M1/M2/M3/M4):
1. Shut down the Mac completely.
2. Press and hold the **Power Button** until you see **"Loading startup options"**.
3. Select your startup disk (e.g., `Macintosh HD`).
4. Press and hold the **Shift key**, then click **"Continue in Safe Mode"**.

##### On Intel Macs:
1. Restart the Mac and immediately press and hold the **Shift key**.
2. Release the key when the login window appears.

#### Step 4: Remove Problematic Legacy Kernel Extensions
If a third-party `.kext` is identified as the root cause:
```bash
# Check all non-Apple kernel extensions currently loaded
kextstat | grep -v com.apple

# Inspect third-party extensions directory
ls -la /Library/Extensions/

# Remove the offending extension (requires SIP configuration or Safe Mode)
sudo rm -rf /Library/Extensions/OffendingDriver.kext

# Rebuild the auxiliary kernel collection (AKC)
sudo kmutil clear-staging
```

#### Step 5: Execute Apple Hardware Diagnostics
- **On Apple Silicon:** Shut down -> Hold Power Button -> Press **Command + D**.
- **On Intel:** Restart -> Hold the **D** key immediately.
- This tests internal unified memory (RAM), GPU registers, power delivery controllers, and flash storage.

---

## Scenario 2: Runaway CPU Spikes (`kernel_task` & `WindowServer`)

### The Problem
The Mac's fans roar at maximum RPM, battery percentage plummets, and the mouse cursor lags across the desktop. Opening Activity Monitor reveals `kernel_task` consuming **500% to 1000% CPU**, or `WindowServer` constantly consuming multiple CPU cores.

---

### Understanding the Mystery of `kernel_task`
Many users mistakenly assume `kernel_task` has a software bug. In reality, **`kernel_task` high CPU utilization is an intentional thermal protection design feature of macOS**:
- When internal hardware temperature sensors detect that the CPU, GPU, or charging circuitry is overheating, the macOS power management daemon instructs `kernel_task` to generate **high-priority dummy threads**.
- These dummy threads occupy CPU cycles so that user applications cannot run, allowing the physical silicon to **cool down** without shutting down abruptly!
- Common triggers: Charging via left-side USB-C ports on older Intel MacBooks, dust accumulation inside fan radiators, blocked ventilation, or high ambient room temperatures.

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Diagnose Thermal Throttling State
Inspect thermal and power assertions via `pmset`:
```bash
# Check CPU thermal throttling limit
pmset -g therm

# Look for output:
# CPU_Speed_Limit = 50   <-- CPU is throttled to 50% capacity due to heat!
# CPU_Scheduler_Limit = 100

# Check active power assertions preventing sleep or throttling
pmset -g assertions
```

#### Step 2: Diagnose `WindowServer` CPU Contention
`WindowServer` is the single display compositor process that composites all application windows onto the screen using the Metal GPU pipeline.
- **Why WindowServer spikes:**
  - Non-native fractional display scaling on high-resolution 4K/5K external monitors (forces the GPU to render at 5K and downsample to 4K).
  - Web browsers or Electron apps (Slack, Discord, VS Code) running infinite CSS animations on hidden background windows.
  - Excessive desktop icons (each icon is an independent transparent composited layer).

##### Sample WindowServer to identify hot call stacks:
```bash
# Capture a 5-second stack trace profile of WindowServer
sudo sample WindowServer 5 -file /tmp/windowserver_trace.txt

# Inspect where time was spent
grep -E "Metal|Render|Draw" /tmp/windowserver_trace.txt | head -20
```

#### Step 3: Remediation Checklist
| Culprit | Root Cause | Definitive Remediation |
|---|---|---|
| **`kernel_task`** | Left-port thermal charging spike | Move USB-C charging cable to the **right-side ports**; elevate laptop; clean fan vents. |
| **`kernel_task`** | Broken fan or failed sensor | Run Apple Diagnostics (`Cmd + D`); check fans with `sudo powermetrics`. |
| **`WindowServer`** | Fractional display scaling | Change display resolution in System Settings to native 1x or clean 2x HiDPI. |
| **`WindowServer`** | Runaway desktop/window layers | Clean up desktop icons; close background animated browser tabs. |

---

## Scenario 3: Severe Memory Pressure, Beachballing & Out of Memory Panics

### The Problem
The Mac displays the spinning wait cursor (rainbow beachball) continuously. Applications freeze, and the operating system eventually presents a modal dialog:
```text
Your system has run out of application memory.
To avoid losing your work, quit applications you are not using.
```

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Evaluate the macOS Memory Pressure Metric
In macOS, "Free Memory" is an irrelevant metric because the kernel intentionally uses all free RAM for caching. Instead, monitor **Memory Pressure**:

```bash
# Check real-time memory pressure level
memory_pressure
# Output:
# The system has normal memory pressure. (or WARN / CRITICAL)
```

Look at Activity Monitor's color-coded graph:
- **Green:** Normal. RAM is comfortably holding active code and file caches.
- **Yellow:** Compressed Memory Active. The kernel is compressing inactive pages in RAM.
- **Red:** Swapping to SSD. Physical RAM is completely exhausted; applications are being stalled waiting for SSD swap read/writes.

#### Step 2: Inspect Swap File Allocation on Storage
When RAM pressure enters the Red zone, macOS allocates dynamic swap files in `/var/vm/`:
```bash
# Inspect active swap file sizes and total disk usage
sysctl vm.swapusage
# Output:
# vm.swapusage: total = 16384.00M  used = 14200.50M  free = 2183.50M  (encrypted)

# List physical swap files on disk
ls -lh /var/vm/
```
*Critical Danger:* If your primary SSD has less than **15 GB of free space**, the kernel cannot create new swap files, leading to immediate system lockup or kernel panic!

#### Step 3: Find Memory Leaks Using Developer CLI Tools
Identify which process is consuming uncompressed gigabytes:
```bash
# Sort processes by physical memory footprint
ps -axo pid,pmem,rss,comm | sort -k3 -nr | head -15

# Inspect detailed memory footprint of the suspicious PID
vmmap -summary <PID>

# Detect active memory leaks inside the application
leaks <PID>
```

#### Step 4: Remediation
1. Terminate runaway processes:
   ```bash
   kill -9 <PID>
   ```
2. Free up at least 25 GB of physical SSD space to allow APFS dynamic swap files to expand safely.
3. Restart memory-heavy background daemons (e.g., Docker Desktop, language servers).

---

## Scenario 4: APFS File System Corruption, Snapshot Recovery & First Aid

### The Problem
During boot, the Mac stalls on a folder with a blinking question mark, an external drive fails to mount with an `error -69842` code, or Disk Utility First Aid reports:
```text
Checking the container superblock.
error: container superblock at balloc: invalid o_xid (0x12a4b, expected 0x12a50)
The volume /dev/rdisk3s1 could not be verified completely.
File system check exit code is 8.
```

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Inspect APFS Containers via Terminal
Boot into macOS Recovery (`Cmd + R` or hold Power Button -> Options -> Utilities -> Terminal):
```bash
# List all physical and logical APFS storage containers
diskutil list

# Inspect detailed APFS container topology
diskutil apfs listContainers
```

#### Step 2: Run Low-Level `fsck_apfs`
Never run `fsck_apfs` on a live mounted read-write volume! Unmount the target volume first:
```bash
# Unmount all volumes in the container
diskutil unmountDisk /dev/disk3

# Run deep APFS filesystem check and repair (-y = yes to all, -x = don't mount)
fsck_apfs -y -x /dev/disk3

# If repairing a specific volume:
fsck_apfs -y -x /dev/disk3s1
```

#### Step 3: Recovering from Local APFS Snapshots (Time Machine)
If an update or corruption broke the operating system, you can roll back the entire data volume to a pristine point-in-time APFS snapshot without reinstalling macOS:

```bash
# List all local APFS snapshots available on the root volume
tmutil listlocalsnapshots /

# Output:
# com.apple.TimeMachine.2026-10-10-091420.local
# com.apple.TimeMachine.2026-10-12-140000.local

# Restore to the pre-corruption snapshot in Recovery Terminal
tmutil restore -s com.apple.TimeMachine.2026-10-10-091420.local /
```

#### Step 4: Repairing the Signed System Volume (SSV) Seal
If the cryptographic seal on the read-only system volume has broken:
```bash
# Verify the SSV cryptographic hash seal
diskutil apfs verifyVolume /System/Volumes/Update/mnt1

# Re-bless and create a sealed snapshot from Recovery Mode
sudo bless --mount /System/Volumes/Update/mnt1 --bootefi --create-snapshot
```

---

## Scenario 5: Gatekeeper, Quarantine & TCC Security Permission Blockades

### The Problem
- A downloaded developer tool or binary refuses to launch: `"App is damaged and can't be opened. You should move it to the Trash."` or `"Apple could not verify that this app is free of malware."`
- A script or terminal command fails with `Operation not permitted` even when executed with `sudo`!

---

### Understanding the Cause
1. **Quarantine Extended Attribute (`com.apple.quarantine`):** Web browsers and messaging apps attach an invisible extended metadata attribute to downloaded files. Gatekeeper intercepts these files and refuses execution if notarization signatures are missing.
2. **System Integrity Protection (SIP):** Blocks even `root` from touching `/System`, `/usr/bin`, or attaching debuggers to system processes.
3. **Transparency, Consent, and Control (TCC):** Even `root` cannot read a user's `~/Desktop`, `~/Documents`, `~/Downloads`, or Photos without explicit application permission.

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Inspect Extended Attributes & Quarantine Flag
```bash
# Inspect extended attributes on the blocked binary
xattr -l /Applications/CustomTool.app

# Look for:
# com.apple.quarantine: 0081;65239...;Safari;...
```

#### Step 2: Remove the Quarantine Flag
If you built or trust the application, strip the quarantine attribute:
```bash
# Strip quarantine recursively from the application bundle
sudo xattr -rd com.apple.quarantine /Applications/CustomTool.app
```

#### Step 3: Inspect Code Signing & Notarization
```bash
# Check code signature validity and team ID
codesign --verify --deep --strict --verbose=2 /Applications/CustomTool.app

# Force ad-hoc signature on local development binaries
sudo codesign --force --deep -s - /Applications/CustomTool.app

# Check Gatekeeper policy assessment
spctl --assess --type execute --verbose /Applications/CustomTool.app
```

#### Step 4: Diagnose TCC "Operation Not Permitted" Failures
If a terminal script fails to access directories despite running as `sudo`:
```bash
# Check TCC audit logs in real time
log stream --predicate 'subsystem == "com.apple.TCC"' --level debug
```
**Resolution:**
1. Navigate to **System Settings > Privacy & Security > Full Disk Access**.
2. Click **`+`** and add `/bin/zsh`, `Terminal.app`, or `iTerm.app`.
3. To reset corrupted permissions for an application:
   ```bash
   tccutil reset All com.example.app
   ```

---

## Scenario 6: Launchd Service Crash Loops & Respawn Storms

### The Problem
A background service (e.g., MySQL, Redis, custom daemon) repeatedly crashes immediately after starting, restarting thousands of times per minute. The system fans speed up, and unified logs are flooded with millions of lines.

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Identify Runaway Services via `launchctl`
```bash
# List all running launchd jobs with status codes
sudo launchctl list | grep -v "^-"
```
Output columns: `PID`, `Last Exit Status`, `Label`:
```text
PID     Status   Label
-       78       com.example.database
-       1        com.vendor.crasher
1482    0        com.apple.Spotlight
```
- **Exit Status `78`:** Configuration / Permission error! Launchd cannot read the plist.
- **Exit Status `1`:** Runtime fatal crash or missing file path.

#### Step 2: Validate Plist Syntax & File Permissions
Launchd enforces strict security rules:
- Any file in `/Library/LaunchDaemons/` **MUST** be owned by `root:wheel`.
- File permissions **MUST** be `644` (`-rw-r--r--`). If permissions are `777` or owned by a normal user, **launchd will refuse to execute it!**

```bash
# Validate XML / Binary plist syntax
plutil -lint /Library/LaunchDaemons/com.example.database.plist

# Fix ownership and permissions
sudo chown root:wheel /Library/LaunchDaemons/com.example.database.plist
sudo chmod 644 /Library/LaunchDaemons/com.example.database.plist
```

#### Step 3: Prevent Respawn Storms (Throttling)
Edit the plist to add a throttle interval so launchd does not spin in a tight loop:
```xml
<key>ThrottleInterval</key>
<integer>30</integer>
```

#### Step 4: Unload and Reload Service (Modern Syntax)
```bash
# Stop and boot out service
sudo launchctl bootout system /Library/LaunchDaemons/com.example.database.plist

# Re-bootstrap and kickstart with debugging
sudo launchctl bootstrap system /Library/LaunchDaemons/com.example.database.plist
sudo launchctl kickstart -kp system/com.example.database
```

---

## Scenario 7: Network Stack, DNS Resolution & mDNSResponder Failures

### The Problem
Wi-Fi is connected with a valid IP address and gateway, but web browsers return `DNS_PROBE_FINISHED_NXDOMAIN`. Pinging external IP addresses (`ping 1.1.1.1`) works, but pinging hostnames (`ping google.com`) fails immediately with `cannot resolve host`. Alternatively, local network device discovery via AirDrop or Bonjour stops functioning.

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Inspect System DNS Resolver Tables
macOS does not use `/etc/resolv.conf` as its primary resolver engine; it uses the Dynamic Store configuration managed by `configd`:
```bash
# View active system DNS resolver configuration
scutil --dns
```
Check the output for `resolver #1`:
- Ensure valid IP addresses are listed under `nameserver[0]`.
- Check if a broken VPN adapter has injected unreachable internal nameservers into resolver #1.

#### Step 2: Query the Directory Service Cache (`dscacheutil`)
Test hostname resolution through the native macOS resolution subsystem:
```bash
dscacheutil -q host -a name google.com
# If this times out or returns empty, the local mDNSResponder cache is corrupted!
```

#### Step 3: Flush the DNS Cache & Restart `mDNSResponder`
```bash
# Atomically flush directory service cache and send SIGHUP to mDNSResponder
sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder

# Verify mDNSResponder restarted cleanly
sudo log show --predicate 'process == "mDNSResponder"' --last 1m
```

#### Step 4: Complete Network Configuration Reset
If network preferences are corrupted:
```bash
# 1. Back up and remove corrupted system configuration plists
sudo mkdir /Library/Preferences/SystemConfiguration_Backup
sudo mv /Library/Preferences/SystemConfiguration/preferences.plist /Library/Preferences/SystemConfiguration_Backup/
sudo mv /Library/Preferences/SystemConfiguration/NetworkInterfaces.plist /Library/Preferences/SystemConfiguration_Backup/

# 2. Reboot the Mac
sudo reboot
# Upon restart, macOS automatically regenerates pristine default network configurations.
```

---

## Scenario 8: Apple Silicon Rosetta 2 Translation & Architecture Incompatibilities

### The Problem
On an M1/M2/M3/M4 Apple Silicon Mac, attempting to run a legacy developer CLI tool, Python package, or Docker container fails with:
```text
zsh: bad CPU type in executable: ./legacy_tool
```
Or a Python / C extension crashes dynamically with:
```text
dyld[18420]: mach-o file, but is an incompatible architecture (have 'arm64', need 'x86_64')
```

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Inspect Binary Architecture Slices
Use `file` and `lipo` to inspect the Mach-O binary format:
```bash
# Inspect binary target architectures
file $(which legacy_tool)
# Output: Mach-O 64-bit executable x86_64

# Check universal binary slices
lipo -info ./legacy_tool
# Output: Non-fat file: ./legacy_tool is architecture: x86_64
```
The binary is strictly Intel **`x86_64`**! It cannot execute directly on ARM64 hardware without Rosetta 2.

#### Step 2: Verify and Install Rosetta 2
Check if the Rosetta translation daemon is installed on the machine:
```bash
# Check package receipt
pkgutil --pkg-info com.apple.pkg.RosettaUpdateAuto

# If not installed, install Rosetta 2 silently via CLI:
softwareupdate --install-rosetta --agree-to-license
```

#### Step 3: Force x86_64 Translation via the `arch` Utility
You can force any command, terminal session, or script to run under x86_64 translation:
```bash
# Execute binary under x86_64 translation
arch -x86_64 ./legacy_tool

# Spawn a complete x86_64 Zsh sub-shell
arch -x86_64 /bin/zsh

# Verify current shell architecture
arch
# Output: i386 (designates x86_64 translated mode)
```

#### Step 4: Managing Separate Homebrew Environments (ARM64 vs. Intel)
On Apple Silicon, Homebrew uses two strictly isolated directory trees:
- **ARM64 Native:** Installed in `/opt/homebrew` (Binaries compiled for `arm64`).
- **x86_64 Translated:** Installed in `/usr/local` (Binaries compiled for `x86_64`).

```bash
# Configure shell aliases in ~/.zshrc for dual-architecture workflows:
alias ibrew="arch -x86_64 /usr/local/bin/brew"
alias abrew="/opt/homebrew/bin/brew"
```

---

## Scenario 9: Mac Will Not Start, Cannot Sign In, or Is Stuck at the Login Window

### The Problem
A Mac shows a black screen, question-mark folder, progress bar that never finishes, repeated login prompt, FileVault recovery screen, or a user account that accepts the password but returns to the login window. This scenario covers the safe first response before advanced APFS, kernel, or security analysis.

### Understanding the Cause (Beginner-Friendly)
Startup and sign-in are separate stages. The Mac must find a bootable system volume, unlock it if FileVault is enabled, start macOS, and then load the user account and profile. The symptom tells you which stage is failing; a FileVault screen is not proof that the password is wrong, and an empty desktop is not proof that the files were deleted.

> **Data-safety rule:** Do not erase, reinstall over, or remove a user account merely to get past a login problem. If the Mac contains work or irreplaceable data, record the screen shown and use the organization’s recovery or backup process first.

### Step-by-Step Diagnostic Procedure

#### Step 1: Rule Out Power and Display Issues

1. Check the charger, cable, and power source. If possible, use an Apple-approved or known-good charger.
2. Disconnect docks, drives, hubs, and external displays; then try a normal startup once.
3. For a portable Mac, allow it to charge for several minutes before retrying.
4. If there is no display but signs of power, test the built-in display without a dock and, if appropriate, a known-good external display.

Stop and arrange hardware support for liquid damage, a swollen battery, unusual heat, burning smell, or repeated unexpected shutdowns.

#### Step 2: Identify the Startup Stage

| Screen or symptom | What it usually means | Safe next step |
|---|---|---|
| Question-mark folder | Startup disk cannot be found | Enter macOS Recovery; inspect Disk Utility; do not erase the disk |
| FileVault recovery prompt | Startup disk needs an authorized user or recovery key | Use the verified recovery process; do not guess recovery keys repeatedly |
| Progress bar stalls after sign-in | Login item, profile, disk space, or system extension may be involved | Try Safe Mode and check available storage/logs |
| Password returns to login screen | Account/profile issue or wrong keyboard layout | Verify keyboard/input source; try an approved local-admin recovery path |
| Desktop loads but files seem missing | Different account, temporary environment, or sync issue | Check the logged-in account and home folder before changing anything |

#### Step 3: Start in Recovery or Safe Mode

- **Apple silicon:** Shut down the Mac. Press and hold the power button until **Loading startup options** appears, then choose **Options** for Recovery.
- **Intel Mac:** Start the Mac and immediately hold **Command-R** for Recovery.
- **Safe Mode:** Use the startup options screen on Apple silicon (select the disk, hold **Shift**, then choose **Continue in Safe Mode**). On Intel Macs, hold **Shift** while starting.

Safe Mode is a diagnostic startup that limits third-party items and performs basic checks. If it works, use it to capture evidence and identify a login item or extension; do not assume it has permanently repaired the cause.

#### Step 4: Inspect Storage Without Erasing It

In Recovery, open **Disk Utility → View → Show All Devices**. Select a volume/container and use **First Aid** only after confirming the correct target. In Terminal, the following are read-only checks:

```bash
diskutil list
diskutil apfs list
df -h
```

If Disk Utility reports unrepairable errors, the volume disappears, or the Mac repeatedly asks to initialize a disk, stop. Preserve recovery information and escalate for data recovery or hardware service.

#### Step 5: Recover Account Access Through Approved Channels

Use the organization’s MDM, local-admin, or Apple Account recovery process after validating the user’s identity. A FileVault-enabled Mac may require an authorized Secure Token user or a stored recovery key. Never request, publish, or paste a recovery key into an unapproved system.

#### Step 6: Verify the Outcome

Confirm that the user reaches the intended account, can open a known local file, network services reconnect, and no unexpected recovery prompt remains. Record the macOS version, Mac type (Apple silicon/Intel), first screen observed, and any Disk Utility result for follow-up.

---

## macOS Troubleshooting Quick-Reference Cheat Sheet

| Task | Primary CLI Command / Diagnostic Tool | Expected Output / Action |
|---|---|---|
| **View Kernel Panic Logs** | `cat /Library/Logs/DiagnosticReports/panic-*.ips` | Look for `panicString` and faulting kexts |
| **Check Thermal Throttling** | `pmset -g therm` | Verify `CPU_Speed_Limit = 100` |
| **Inspect Memory Pressure** | `memory_pressure`, `sysctl vm.swapusage` | Ensure state is Green/Normal; monitor swap |
| **Check APFS Health** | `diskutil apfs listContainers`, `fsck_apfs -y /dev/diskXsY` | Check container maps and superblock health |
| **Strip Quarantine Flag** | `sudo xattr -rd com.apple.quarantine /path/to/App.app` | Resolves "App is damaged" Gatekeeper alert |
| **Verify SIP Status** | `csrutil status` | `System Integrity Protection status: enabled` |
| **Flush DNS Cache** | `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder` | Clears stale DNS and resets resolver cache |
| **Inspect Service Crashes** | `sudo launchctl list`, `plutil -lint file.plist` | Status `78` = permissions; status `1` = crash |
| **Install Rosetta 2** | `softwareupdate --install-rosetta --agree-to-license` | Enables Intel x86_64 execution on ARM64 |
| **Real-time Unified Logs** | `log stream --predicate 'process == "kernel"' --info` | Streams live kernel ring buffer events |
| **Startup / Sign-In** | Recovery startup options, Safe Mode, `diskutil list` | Isolate power, boot-volume, FileVault, or profile boundary safely |
