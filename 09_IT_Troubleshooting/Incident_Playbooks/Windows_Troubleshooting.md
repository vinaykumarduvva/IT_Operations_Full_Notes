# Windows Incident Scenarios & Troubleshooting Guide

Follows the [Troubleshooting Documentation Standard](../../Troubleshooting_Standards.md).

---

## Incident Case 1: Laptop Powers On but Display Remains Blank

### 1. Incident Summary

**User Issue:** The laptop powers on, and the status and power indicators flash, but the display remains completely blank.

**Objective:** Identify whether the issue is related to power delivery, the display, memory, BIOS/firmware, or another hardware component, then restore functionality or escalate for hardware repair.

| Incident Field | Details |
|---|---|
| Incident Type | Hardware / Laptop Startup Failure |
| Category | Display / Boot / Hardware |
| Affected Device | Laptop |
| Initial Priority | P2, Medium to High, depending on business impact |
| User Impact | Unable to use the laptop |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

**Important:** Flashing indicator patterns can represent specific hardware errors. Their meaning varies by manufacturer and model, so the exact pattern must be identified before drawing conclusions.

### 2. Troubleshooting Procedure

#### Step 1: Gather Initial Information (1 minute)

I would ask the user:

1. Is the laptop completely blank, or is the screen backlight visible?
2. Do the fans spin, or can you hear any startup sounds?
3. Are the power and status indicators flashing in a specific pattern?
4. Did the issue begin after a drop, liquid spill, power interruption, or recent update?
5. What is the laptop's manufacturer and model?

**Purpose:** Determine whether the laptop is failing to start or whether it starts successfully but cannot display an image.

#### Step 2: Perform Basic Power Checks (2 minutes)

I would guide the user through these steps:

1. Disconnect the laptop from its charger and remove connected peripherals, such as USB drives, docking stations, and external monitors.
2. Inspect the charger, cable, and charging port for visible damage.
3. If there is no indication of liquid damage or another electrical hazard, reconnect the original compatible charger.
4. Check whether the charging and power indicators behave normally.
5. If the manufacturer supports a power reset, follow its instructions. For a laptop with a removable battery, this may involve removing the battery. For models with an internal battery, use only the manufacturer's approved procedure.

**Expected outcome:** Rule out a temporary power-state issue or a problem caused by a connected peripheral.

**Safety precaution:** Do not open the laptop, disconnect an internal battery, or attempt hardware repairs without authorization and appropriate technical training.

#### Step 3: Check the Display (2 minutes)

The laptop may be running while its internal display is not working.

**A. Check screen brightness**
- Use the keyboard brightness controls to increase the brightness.
- Check whether the display shows a faint image or any backlight.

**B. Check for signs of startup**
- Listen for startup sounds.
- Observe whether the keyboard indicators respond.
- Check whether the laptop appears to complete startup.

These observations can help, but they do not conclusively prove that the operating system has booted.

**C. Test an external monitor**
- Connect a known-working external monitor using a compatible HDMI or DisplayPort connection.
- Select the correct input on the monitor.
- Use the laptop's supported display-switching controls if necessary.

**Interpretation:**

- **External monitor works:** The internal display, display cable, or related components may be faulty.
- **Both displays remain blank:** The issue may involve the boot process, firmware, memory, graphics hardware, or another component.
- **A manufacturer logo appears, but Windows does not load:** Investigate the operating system startup process.

An external display test is useful, but a failed test alone does not establish that the motherboard or graphics hardware is defective.

#### Step 4: Interpret the Flashing Indicators (2 minutes)

Observe and record the indicator pattern.

For example:
- Number of flashes before the pause.
- Whether the power indicator or another status light flashes.
- Whether the pattern repeats.
- Whether the laptop produces beep codes.

Next, identify the manufacturer and exact model, then consult its official hardware diagnostic documentation.

Common possibilities include:

| Possible Cause | Symptoms or Evidence |
|---|---|
| Power delivery issue | Charging problems or abnormal power-indicator behavior |
| Memory (RAM) issue | Startup failure or a manufacturer-specific diagnostic code |
| Display or display-cable issue | Laptop appears to start, but the internal screen remains blank |
| BIOS or firmware issue | Failure during the initial startup process or a documented firmware error code |
| Motherboard or graphics hardware issue | Persistent startup failure with supporting diagnostic evidence |

**Important:** These are possible causes, not confirmed diagnoses. The indicator code and manufacturer documentation should guide the next step.

#### Step 5: Perform Manufacturer-Approved Diagnostics (2 minutes)

If the issue persists, I would:

1. Record the exact flashing pattern.
2. Consult the manufacturer's troubleshooting guide for the specific laptop model.
3. Run built-in hardware diagnostics if the laptop supports them and the diagnostic interface is accessible.
4. Check whether the device can display the BIOS/UEFI setup screen.
5. If the laptop remains unresponsive, arrange hardware diagnostics through the authorized IT support team or service provider.

I would not repeatedly force the laptop to restart, attempt an unverified BIOS recovery, or reseat RAM without confirming that the procedure is appropriate for the model.

If there are signs of liquid damage, a burning smell, unusual heat, or a swollen battery, I would stop attempting to power on the device and arrange professional inspection.

---

### 3. Root Cause Analysis

The root cause is **not yet confirmed**.

The most useful next step is to identify the manufacturer and interpret the flashing indicator pattern.

For example, some manufacturers use specific combinations of power and battery light flashes to identify memory, BIOS, or motherboard errors. These codes are not universal.

### 4. Resolution and Validation

Once the cause has been identified, I would apply the appropriate corrective action.

| Confirmed Issue | Potential Corrective Action |
|---|---|
| Temporary power-state issue | Perform a manufacturer-approved power reset |
| External peripheral causing startup problems | Disconnect the problematic peripheral |
| Display hardware failure | Arrange display or cable repair |
| Memory hardware failure | Have an authorized technician inspect and replace faulty memory, if applicable |
| Firmware issue | Follow the manufacturer's approved recovery procedure |
| Motherboard failure | Escalate for authorized hardware repair or replacement |

After the repair, I would verify that:
- The laptop powers on normally.
- The manufacturer logo and operating system load.
- The internal display functions correctly.
- The hardware diagnostic checks pass, where available.
- The user can sign in and access the required applications.

### 5. Sample ITSM Ticket Notes

**Incident Summary:** Laptop powers on with flashing status and power indicators, but the display remains blank.

**Impact:** User is unable to access the laptop.

**Initial Checks:** Recorded the indicator behavior, checked the power supply, disconnected external peripherals, and inspected the display response.

**Troubleshooting Performed:** Document the power reset, external display test, diagnostic checks, and their actual results.

**Root Cause:** Pending manufacturer-specific indicator-code analysis and hardware diagnostics.

**Resolution:** Pending identification of the faulty component or startup issue.

**Validation:** Confirm that the laptop starts successfully and the display operates normally after corrective action.

**Status:** Open / Escalated until the issue is resolved and validated.

### 6. Sample Interview Answer

First, I would assess the issue and gather information about the laptop's manufacturer, model, and flashing indicator pattern. I would also ask whether the issue started after a hardware incident, power interruption, or recent update.

I would begin with basic troubleshooting by checking the charger, disconnecting external peripherals, and performing a manufacturer-approved power reset if appropriate.

Next, I would check whether the laptop appears to complete startup and connect an external monitor to determine whether the problem is limited to the internal display.

Since the power and status indicators are flashing, I would record the exact pattern and refer to the manufacturer's diagnostic documentation. Depending on the results, I would investigate potential power, memory, display, or firmware issues.

If the problem requires hardware repair, I would escalate it to the authorized hardware support team rather than attempting an unapproved repair.

Finally, I would document the troubleshooting steps, confirmed root cause, and corrective action in the incident ticket. I would close the ticket only after verifying that the laptop starts normally and the display works.

My priority would be to diagnose the issue systematically, avoid unnecessary hardware changes, and restore the user's device safely.

#### Key Interview Takeaway

**Do not assume that a blank screen means the display is faulty.** 

First determine whether the laptop is completing startup, check an external monitor, and identify the manufacturer's flashing-light error code.

---

## Incident Case 2: Laptop Displays a Blue Screen on Startup

### 1. Incident Summary

**User Issue:** The laptop powers on, and the power and status indicators flash, but the screen displays a solid blue screen.

**Objective:** Identify whether the issue is related to a Windows Blue Screen of Death (BSOD), an operating system startup failure, or a hardware problem, and restore the laptop to normal operation.

| Incident Field | Details |
|---|---|
| Incident Type | Operating System / Startup Failure |
| Primary Category | Windows |
| Subcategory | BSOD / Boot Failure |
| Affected Device | Laptop |
| Priority | P2, depending on business impact |
| User Impact | User cannot access the laptop |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

**Important:** A solid blue screen does not always indicate a BSOD. First, determine whether a Windows stop code or error message is displayed.

### 2. Troubleshooting Procedure

#### Step 1: Gather Initial Information (1 minute)

I would ask the user the following questions:

1. Does the blue screen display a stop code or error message?
2. Does the laptop restart automatically, or does it remain on the blue screen?
3. Did the issue start after a Windows update, driver installation, or software change?
4. Was the laptop dropped, exposed to liquid, or affected by a power interruption?
5. Can the user access the BIOS/UEFI setup screen?

**Purpose:** Determine whether the problem is related to Windows startup, a recent system change, or a possible hardware failure.

#### Step 2: Perform Basic Troubleshooting (2 minutes)

I would perform the following checks:

1. Disconnect external peripherals such as USB drives, docking stations, and external monitors.
2. Verify that the laptop has a stable power supply.
3. If the laptop is unresponsive, perform a manufacturer-approved power reset, provided there are no signs of electrical or liquid damage.
4. Restart the laptop and observe whether Windows loads successfully.
5. Record any error message or stop code displayed.

**Expected outcome:** Determine whether the issue is temporary or persists during startup.

**Precaution:** If the device shows signs of liquid damage, unusual heat, or electrical failure, stop troubleshooting and arrange a professional inspection.

#### Step 3: Access Windows Recovery Environment (WinRE) (2 minutes)

If Windows cannot start normally, I would attempt to access Windows Recovery Environment.

Depending on the device and its configuration, WinRE may appear automatically after repeated unsuccessful startups. Alternatively, I would use approved Windows recovery media or the manufacturer's recovery procedure.

Once WinRE is available:

1. Select **Troubleshoot**.
2. Navigate to **Advanced options**.
3. Select **Startup Repair**.
4. Follow the on-screen instructions.
5. Restart the laptop and check whether Windows loads.

**Expected outcome:** Repair startup-related problems without reinstalling Windows or unnecessarily modifying user data.

#### Step 4: Investigate Recent Changes (2 minutes)

If Startup Repair does not resolve the issue, I would investigate recent system changes.

**A. Uninstall recent updates**

Navigate to:

**WinRE → Troubleshoot → Advanced options → Uninstall Updates**

If the issue began immediately after a Windows update, consider uninstalling the latest applicable update.

**B. Use Safe Mode**

If available, navigate to:

**WinRE → Troubleshoot → Advanced options → Startup Settings → Restart**

Select the appropriate Safe Mode option.

If Windows starts in Safe Mode, I would investigate:
- Recently installed drivers.
- Recently installed applications.
- Windows updates.
- Device Manager errors.
- System logs and crash information, where available.

**C. Identify the stop code**

If a BSOD is displayed, record the stop code, such as `INACCESSIBLE_BOOT_DEVICE` or `CRITICAL_PROCESS_DIED`.

The stop code helps narrow down the investigation, but it does not independently confirm the root cause.

#### Step 5: Perform Advanced Troubleshooting (2 minutes)

If the issue persists, I would proceed with further diagnostics based on the available evidence.

**A. Check system files**

If Windows can start in Safe Mode, open Command Prompt as an administrator and run:

```cmd
sfc /scannow
```

This checks protected Windows system files and attempts to repair corrupted files.

If system image corruption is suspected, use the appropriate DISM repair procedure for the Windows installation.

**B. Check hardware**

If the issue continues, run the manufacturer's hardware diagnostics to check memory, storage, and other components.

**C. Review crash information**

If available, examine Windows crash dumps and relevant event logs to identify possible driver, operating system, or hardware-related failures.

**Important:** I would avoid resetting or reinstalling Windows until less disruptive recovery options have been considered and the user's data has been protected. Before advanced repair procedures, I would also check whether BitLocker recovery credentials may be required.

#### Step 6: Verify the Resolution (1 minute)

After applying the corrective action, I would:

1. Restart the laptop.
2. Confirm that Windows loads to the sign-in screen.
3. Verify that the user can sign in.
4. Check that essential applications and network connectivity work.
5. Confirm that the blue screen does not recur during the initial validation.

If the problem persists or hardware failure is suspected, I would escalate the incident to the appropriate support team.

*The time allocations are estimates. Recovery and hardware diagnostics may take longer than the available troubleshooting window.*

---

### 3. Root Cause Analysis

The root cause cannot be confirmed until the error message and diagnostic results have been reviewed.

| Possible Cause | Investigation |
|---|---|
| Corrupted Windows system files | Run System File Checker and appropriate DISM checks |
| Faulty or incompatible driver | Review recent driver changes and Safe Mode behavior |
| Problematic Windows update | Review update history and consider uninstalling the relevant update |
| Boot configuration issue | Run Startup Repair and inspect boot-related errors |
| Memory or storage failure | Run manufacturer-approved hardware diagnostics |
| BIOS/firmware issue | Check manufacturer documentation and relevant firmware updates |
| Unknown BSOD stop code | Review crash dumps and system logs |

### 4. Resolution and Validation

The corrective action will depend on the confirmed cause.

| Identified Issue | Recommended Resolution |
|---|---|
| Startup files are corrupted | Run Startup Repair |
| Recent Windows update caused the issue | Uninstall the relevant update if appropriate |
| Faulty driver | Roll back or update the driver using an approved procedure |
| Corrupted system files | Run SFC and, where appropriate, DISM |
| Memory or storage hardware failure | Escalate for hardware repair or replacement |
| Persistent operating system failure | Consider recovery or reinstallation after protecting user data |

#### Validation Checklist

Before closing the incident, confirm that:

- The laptop starts without displaying the blue screen.
- Windows reaches the sign-in screen successfully.
- The user can sign in.
- Essential applications function normally.
- No recurring startup errors are observed during validation.
- The user confirms that the issue is resolved.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Laptop powers on, but the screen displays a solid blue screen and Windows does not start normally.

**Category:** Windows / Operating System / Startup Failure.

**Business Impact:** User is unable to access the laptop and perform regular work.

**Initial Checks:** Checked the power status, disconnected external peripherals, and recorded the displayed error message or stop code, if available.

**Troubleshooting Performed:** Document the recovery procedures, startup repair attempts, recent update checks, system diagnostics, and actual results.

**Root Cause:** Pending confirmation based on the BSOD stop code and diagnostic findings.

**Resolution:** Record the corrective action taken after identifying the cause.

**Validation:** Verify that Windows starts successfully, the user can sign in, and the system operates normally.

**Status:** Open or Escalated until the issue is resolved and validated.

### 6. Sample Interview Answer

First, I would identify whether the blue screen is a Windows Blue Screen of Death or a display issue. I would ask the user whether an error message or stop code is displayed and whether the problem started after a recent Windows update or driver installation.

I would begin with basic troubleshooting by disconnecting external peripherals and checking the power supply. If Windows cannot start normally, I would access Windows Recovery Environment and run Startup Repair.

If the issue persists, I would investigate recent updates and drivers, attempt Safe Mode if available, and run appropriate system file checks. I would also review crash information and perform hardware diagnostics if necessary.

If the issue cannot be resolved through standard troubleshooting, I would escalate it to the appropriate support team with the error code and diagnostic findings.

After applying the fix, I would verify that Windows starts normally, the user can sign in, and essential applications work correctly. Finally, I would document the root cause, corrective action, and validation results in the incident ticket.

My priority would be to restore the user's system safely while protecting their data and following standard IT incident management procedures.

#### Key Interview Takeaway

**Classify this incident under Windows, specifically Operating System / Startup Troubleshooting.** Identify the stop code first, use the least disruptive recovery option, protect user data, and validate the system before closing the ticket.

---

## Incident Case 3: Windows 11 Continuously Reboots with CRITICAL_PROCESS_DIED BSOD

### 1. Incident Summary

**User Issue:** A Windows 11 workstation continuously restarts with the Blue Screen of Death (BSOD) error `CRITICAL_PROCESS_DIED` following a recent Windows update.

**Objective:** Identify the cause of the boot failure, recover Windows safely, protect user data, and restore workstation functionality.

| Incident Field | Details |
|---|---|
| Primary Category | Windows |
| Subcategory | BSOD / Windows Update / Startup Failure |
| Affected Device | Windows 11 Workstation |
| Error Code | CRITICAL_PROCESS_DIED (0x000000EF) |
| Priority | P2, depending on business impact |
| Business Impact | Employee cannot access the workstation |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Gather Initial Information (2 minutes)

I would ask the employee:
- Did the reboot loop begin immediately after the Windows update?
- Does the BSOD appear before or after the Windows sign-in screen?
- Was any driver or software installed recently?
- Can the workstation access Windows Recovery Environment?
- Is the device protected by BitLocker?

**Purpose:** Identify whether the update triggered the issue and determine which recovery options are available.

#### Step 2: Perform Basic Troubleshooting (2 minutes)

1. Disconnect nonessential USB devices and external peripherals.
2. Verify that the workstation has a stable power supply.
3. Record the exact BSOD stop code.
4. Attempt a normal restart if the system is not already continuously rebooting.
5. If the issue persists, proceed to Windows Recovery Environment.

**Expected outcome:** Rule out peripheral-related startup issues and establish a safe recovery path.

#### Step 3: Access Windows Recovery Environment (WinRE) (3 minutes)

If Windows cannot boot, access WinRE using the manufacturer's supported recovery method or approved recovery media.

Navigate to:
```text
Troubleshoot → Advanced options → Startup Repair
```
Run Startup Repair and check whether Windows can start. If Startup Repair fails, return to Advanced options.

> **Important:** Some recovery operations require the BitLocker recovery key. I would obtain it through the organization's approved recovery process before proceeding.

#### Step 4: Uninstall the Recent Windows Update (5 minutes)

Since the issue began after a Windows update, I would investigate whether the update caused the boot failure.

Navigate to:
```text
Troubleshoot → Advanced options → Uninstall Updates
```
1. Select the appropriate recent update removal option.
2. Follow the recovery instructions.
3. Restart the workstation.
4. Check whether Windows loads successfully.

If Windows starts after removing the update, I would record the update identifier and review its known issues.

> **Security precaution:** I would coordinate with endpoint management before delaying or blocking security updates. Removing an update is a recovery action, not a permanent patch management strategy.

#### Step 5: Troubleshoot in Safe Mode (3 minutes)

If the issue persists, attempt to start Windows in Safe Mode.

Navigate to:
```text
Troubleshoot → Advanced options → Startup Settings → Restart
```
Select the appropriate Safe Mode option.

If Safe Mode loads successfully:
- Open Device Manager.
- Review recently installed drivers.
- Check Windows Update history.
- Review Event Viewer and available crash information.
- Investigate any recent software or driver changes.

**Expected outcome:** Determine whether a driver or software component is contributing to the startup failure.

#### Step 6: Repair Windows System Files (5 minutes)

If Windows starts in Safe Mode, open Command Prompt as administrator.

Run:
```cmd
sfc /scannow
```

If system image corruption is suspected, run:
```cmd
DISM /Online /Cleanup-Image /RestoreHealth
```
Then run SFC again.

> **Important:** These commands apply to a running Windows installation. If Windows cannot boot, offline repair requires the correct Windows installation path and appropriate offline servicing commands.

If the system still fails, I would investigate storage health, memory diagnostics, and available crash dumps.

#### Step 7: Validate the Resolution

After recovery:
1. Confirm that Windows 11 starts normally.
2. Verify that the user can sign in.
3. Confirm that the BSOD does not recur during multiple controlled restarts.
4. Check essential applications and network connectivity.
5. Review Windows Update status.
6. Confirm functionality with the employee.

---

### 3. Root Cause Analysis

| Possible Root Cause | Investigation |
|---|---|
| Problematic Windows update | Review update history and recovery results |
| Corrupted Windows system files | Run SFC and DISM |
| Incompatible device driver | Review drivers and crash information |
| Storage errors | Run approved disk diagnostics |
| Faulty memory | Run manufacturer-approved memory diagnostics |
| Third-party software conflict | Investigate recent software changes |
| System service failure | Review event logs and crash dumps |

**Root Cause Status:** Pending confirmation. The timing suggests a possible update-related failure, but the update should not be considered the confirmed cause without supporting evidence.

---

### 4. ITSM Ticket Resolution Notes

**Incident Summary:** Windows 11 workstation continuously reboots with BSOD error CRITICAL_PROCESS_DIED following a recent Windows update.

**Category:** Windows / BSOD / Startup Failure.

**Business Impact:** Employee unable to access the workstation or perform assigned tasks.

**Initial Checks:** Recorded the BSOD stop code, reviewed the update timeline, and assessed recovery options.

**Troubleshooting Performed:** Document the Startup Repair results, update removal attempts, Safe Mode diagnostics, and system file repair findings.

**Root Cause:** Pending confirmation through Windows diagnostics and recovery results.

**Resolution:** Record the successful recovery action or hardware/software correction.

**Validation:** Confirm that Windows starts normally, the employee can sign in, and the BSOD does not recur during initial testing.

**Status:** Open until recovery is completed and validated.

---

### 5. Sample Interview Answer

First, I would classify this as a Windows operating system issue related to a BSOD and startup failure.

Since the workstation started rebooting after a Windows update, I would investigate whether the update introduced a compatibility issue or affected critical Windows components.

I would begin by disconnecting unnecessary peripherals and attempting to access Windows Recovery Environment.

Next, I would run Startup Repair. If the problem continues, I would consider uninstalling the recent Windows update using the recovery options, following the organization's approved procedures.

If Windows starts in Safe Mode, I would review recent drivers, Windows updates, and system logs. I would also run SFC and DISM where appropriate to check for corrupted system files.

If the problem remains unresolved, I would investigate crash dumps and hardware diagnostics or escalate to the Windows endpoint support team.

Once the workstation starts normally, I would verify user login, application functionality, and system stability.

Finally, I would document the root cause, corrective action, and validation results in the incident ticket before closing it.

#### Key Interview Takeaway

**For a BSOD following a Windows update, prioritize safe recovery, investigate recent changes, protect user data, and verify system stability before closing the incident.**

---

## Incident Case 4: Active Directory Workstation Trust Relationship Error

### 1. Incident Summary

**User Issue:** An employee cannot sign in to their corporate computer and receives the error:
> *"The security database on the server does not have a computer account for this workstation trust relationship."*

**Category:** Windows / Active Directory / Domain Trust

**Priority:** P2 if the employee cannot sign in or access corporate resources.

**Objective:** Restore the workstation's trust relationship and secure channel with the Active Directory domain without losing user profile data.

| Incident Field | Details |
|---|---|
| Primary Category | Windows |
| Subcategory | Active Directory / Domain Trust |
| Affected Device | Domain-Joined Workstation |
| Error Message | "The trust relationship between this workstation and the primary domain failed." |
| Priority | P2 (High) |
| Business Impact | User cannot authenticate using domain credentials |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Assess the Issue (2 minutes)
- Confirm the exact error message on the logon screen.
- Determine whether the issue affects only this workstation or multiple endpoints.
- Check whether the workstation was recently restored from a backup/VM snapshot, renamed, or left powered off for more than 30-60 days (machine account password expiration).
- Sign in with a local administrator account (`.\administrator` or LAPS credentials).

#### Step 2: Verify Network and Domain Controller Connectivity (2 minutes)
Open Command Prompt and verify DNS and IP configuration:
```cmd
ipconfig /all
```
Verify Domain Controller discovery:
```cmd
nltest /dsgetdc:yourdomain.com
```
*(Replace `yourdomain.com` with the organization's actual domain name).*

#### Step 3: Check Computer Account in Active Directory (2 minutes)
Using RSAT or on a Domain Controller with administrative access:
1. Open **Active Directory Users and Computers** (`dsa.msc`).
2. Search for the affected computer account.
3. Verify that the account exists and is not disabled.
4. Check whether it was moved, deleted, or duplicated.

#### Step 4: Repair the Secure Channel via PowerShell (3 minutes)
Sign in with local admin / LAPS credentials, open an elevated PowerShell prompt, and test the secure channel:
```powershell
Test-ComputerSecureChannel -Verbose
```
If the test returns `False`, repair the secure channel using domain administrator or delegated helpdesk credentials:
```powershell
Test-ComputerSecureChannel -Repair -Credential (Get-Credential)
```
Enter domain admin credentials when prompted.
If the command returns `True`, the secure channel and trust relationship are restored.

#### Step 5: Fallback Remediation (if Repair Fails)
If `Test-ComputerSecureChannel -Repair` fails:
- Disjoin the workstation to a Workgroup (e.g., `WORKGROUP`).
- Restart the machine.
- Rejoin the workstation to the corporate domain using domain admin credentials.
- Restart and test domain sign-in.
> **Safety precaution:** Before rejoining, verify local profile paths in `C:\Users` to ensure the user profile is not orphaned.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Machine account password out of sync with AD | Workstation powered off for >30 days or restored from snapshot |
| Computer account deleted or reset in AD | Search AD tombstone/recycle bin or AD event logs |
| Workstation using incorrect DNS server | Verify `ipconfig /all` points to Domain Controller DNS |
| Duplicate computer name on the network | Check AD computer object GUID and SID |

---

### 4. Resolution and Validation
- Verify that `Test-ComputerSecureChannel` returns `True`.
- Lock the workstation and have the employee sign in with their domain credentials.
- Confirm access to mapped drives, network printers, and internal domain services.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Workstation unable to establish its Active Directory domain trust relationship.

**Category:** Windows / Active Directory / Domain Trust.

**Troubleshooting Performed:** Verified domain connectivity, computer account status, and secure channel health.

**Root Cause:** Pending confirmation through Active Directory and workstation diagnostics.

**Resolution:** Record the approved computer-account or secure-channel repair performed.

**Validation:** Confirm successful domain sign-in and access to authorized corporate resources.

**Status:** Open until domain authentication is restored.

---

### 6. Sample Interview Answer
First, I would classify this as a Windows Active Directory domain trust issue.
I would sign in using local administrator credentials or LAPS and check whether the workstation can communicate with the Domain Controller using `nltest /dsgetdc:domain.com`.
Next, I would verify the computer account in Active Directory to ensure it is present and enabled.
Then, I would run `Test-ComputerSecureChannel -Verbose` in PowerShell to test the secure channel.
If broken, I would repair it directly using `Test-ComputerSecureChannel -Repair -Credential (Get-Credential)` without removing the workstation from the domain.
If the repair fails or the account was deleted, I would disjoin and rejoin the machine to the domain after protecting the user profile.
Finally, I would verify that the user can sign in with their domain credentials and access all network shares.

#### Key Interview Takeaway
**Always attempt `Test-ComputerSecureChannel -Repair` first; disjoining and rejoining the domain should be a last resort to avoid profile mapping complications.**

---

## Incident Case 5: Windows Search Displays a Blank Panel

### 1. Incident Summary

**User Issue:** Windows Search displays a blank, grey panel and fails to return local files, settings, or application results when typing in the Start Menu or Search bar.

**Category:** Windows / Search / Indexing

**Priority:** P3, depending on business impact.

**Objective:** Restore Windows Search functionality without unnecessarily deleting indexed data or user settings.

| Incident Field | Details |
|---|---|
| Primary Category | Windows |
| Subcategory | Windows Search / Indexing |
| Affected Feature | Windows Search / Start Menu Search |
| Priority | P3 (Medium) |
| Business Impact | User cannot quickly launch applications or locate business documents |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Assess the Issue (1 minute)
- Confirm the Windows version and build.
- Check whether the issue affects only one user profile or all users on the workstation.
- Determine whether Search fails for both applications and files.
- Ask whether the problem began immediately after a Windows cumulative update.

#### Step 2: Restart Windows Search Process (1 minute)
Open Task Manager (`Ctrl + Shift + Esc`):
- Under **Background processes**, locate:
  - **Search** or **SearchHost.exe** (Windows 11 / Windows 10 2004+)
  - Or **Cortana** (older Windows 10)
- End the process; Windows will restart it automatically within seconds.
- Test searching again.

#### Step 3: Check Windows Search Service (2 minutes)
Open Services (`services.msc`):
- Locate **Windows Search**.
- Verify that its **Status** is `Running` and **Startup type** is set to `Automatic (Delayed Start)`.
- If stopped, start the service and inspect the event log for failure codes.

#### Step 4: Run Built-In Search Troubleshooter (2 minutes)
Navigate to:
```text
Settings → System → Troubleshoot → Other troubleshooters → Search and Indexing → Run
```
Select the checkbox for "Can't start a search or see results".

#### Step 5: Rebuild the Search Index (3 minutes)
If the index database (`Windows.edb`) is corrupted:
1. Open Control Panel (`control.exe`).
2. Search for and open **Indexing Options**.
3. Click **Advanced**.
4. Under Troubleshooting, click **Rebuild**.
*Note: Rebuilding takes time depending on the volume of indexed files.*

#### Step 6: Check System Integrity (2 minutes)
If SearchHost crashes persistently due to corrupted system libraries:
```cmd
sfc /scannow
```

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| `SearchHost.exe` process hung in an unresponsive state | Terminate in Task Manager and let Windows relaunch it |
| Corrupted search index database (`Windows.edb`) | Rebuild index via Indexing Options |
| Windows Search service (`WSearch`) disabled or stopped | Check service status in `services.msc` |
| Bing web search integration hanging the panel | Test with web search disabled in registry or group policy |
| User profile corruption | Test Search under a newly created local profile |

---

### 4. Resolution and Validation
- Terminate the hung `SearchHost.exe` process or rebuild the index.
- Open the Start Menu, type the name of an installed application (e.g., `Excel`), and verify immediate search results.
- Verify that indexed local files and system settings appear correctly in the search panel.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Windows Search displays a blank panel and fails to return local applications or files.

**Category:** Windows / Search and Indexing.

**Troubleshooting Performed:** Reviewed Search processes, Windows Search service status, indexing configuration, and system integrity.

**Root Cause:** Pending Windows Search diagnostics.

**Resolution:** Record the successful Search component repair or index correction.

**Validation:** Confirm successful searches for applications and local files.

**Status:** Open until normal search functionality is restored.

---

### 6. Sample Interview Answer
First, I would classify this as a Windows Search and indexing issue.
I would confirm whether the problem affects applications, files, or both.
Next, I would open Task Manager and end `SearchHost.exe` to allow Windows to relaunch the search process.
I would also verify that the `Windows Search` service is running in `services.msc`.
If the issue persists, I would run the built-in Search and Indexing troubleshooter, and if necessary, rebuild the search catalog under Indexing Options.
Finally, I would verify that typing in the search bar returns applications and files correctly before documenting the resolution.

#### Key Interview Takeaway
**Restarting `SearchHost.exe` and verifying the `Windows Search` service resolves 90% of blank search panel issues before an index rebuild is required.**

---

## Incident Case 6: Windows Update Error 0x80070002

### 1. Incident Summary

**User Issue:** Windows repeatedly fails to install the monthly cumulative update and displays error `0x80070002`.

**Category:** Windows / Windows Update / Patch Management

**Priority:** P2 or P3, depending on the security severity and deployment scope.

**Objective:** Identify the cause of the update failure, resolve component-store corruption, and install the required cumulative update successfully.

| Incident Field | Details |
|---|---|
| Primary Category | Windows |
| Subcategory | Windows Update / Error 0x80070002 |
| Affected Device | Windows Workstation |
| Error Code | `0x80070002` (ERROR_FILE_NOT_FOUND) |
| Priority | P2 or P3, depending on security compliance |
| Business Impact | Device is out of compliance with enterprise security patch baselines |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Gather Information (1 minute)
- Record the failed update's KB number (e.g., KB5034441).
- Confirm the exact Windows version and OS build (`winver`).
- Check whether other workstations in the organization fail the same update.
- Review Windows Update history for failure patterns.

#### Step 2: Perform Basic Checks (2 minutes)
- Verify sufficient free disk space on the system drive (minimum 20 GB required for staging).
- Confirm the system date, time, and time zone are synchronized with the domain controller.
- Check network reachability to corporate WSUS or Microsoft Update servers.

#### Step 3: Run Windows Update Troubleshooter (2 minutes)
Navigate to:
```text
Settings → System → Troubleshoot → Other troubleshooters → Windows Update → Run
```

#### Step 4: Check Windows Component Store and System Integrity (4 minutes)
Error `0x80070002` translates directly to `ERROR_FILE_NOT_FOUND`, which typically indicates missing or corrupted payload files in the Component Store:
Open Command Prompt as administrator:
```cmd
DISM /Online /Cleanup-Image /RestoreHealth
```
Once DISM completes, repair system files:
```cmd
sfc /scannow
```

#### Step 5: Reset Windows Update Components (3 minutes)
If the update cache in `SoftwareDistribution` is corrupted:
Stop update services:
```cmd
net stop wuauserv
net stop cryptSvc
net stop bits
net stop msiserver
```
Rename the cache folders:
```cmd
ren C:\Windows\SoftwareDistribution SoftwareDistribution.old
ren C:\Windows\System32\catroot2 catroot2.old
```
Restart the services:
```cmd
net start wuauserv
net start cryptSvc
net start bits
net start msiserver
```

#### Step 6: Retry the Update (2 minutes)
Initiate update check and installation via Settings or corporate patch manager.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Missing files in Component Store (`WinSxS`) | Run DISM `/RestoreHealth` |
| Corrupted download payload in `SoftwareDistribution` | Clear cache and re-download |
| Insufficient free disk space | Inspect drive C: storage capacity |
| Antivirus locking temporary installation files | Review endpoint protection logs |

---

### 4. Resolution and Validation
- Confirm that the cumulative update downloads, stages, and installs to 100%.
- Restart the workstation and verify that `winver` reports the new OS build.
- Confirm that Windows Update reports "You're up to date".

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Windows cumulative update repeatedly fails with error 0x80070002.

**Category:** Windows / Windows Update.

**Troubleshooting Performed:** Reviewed update history, disk space, system integrity, update services, and installation logs.

**Root Cause:** Pending update diagnostics.

**Resolution:** Record the successful update component repair or installation action.

**Validation:** Confirm installation of the required cumulative update and correct compliance reporting.

**Status:** Open until installation is verified.

---

### 6. Sample Interview Answer
First, I would classify this as a Windows Update issue.
I would record the error code and failed KB number, then check disk space, update history, and network connectivity.
The error code `0x80070002` means `ERROR_FILE_NOT_FOUND`, which typically indicates missing or corrupted update payload files.
Next, I would run DISM with `/RestoreHealth` followed by `sfc /scannow` to repair the Windows component store.
If the problem continues, I would stop the Windows Update services and rename the `SoftwareDistribution` and `catroot2` folders to force a clean download.
After applying the fix, I would retry the update, restart the PC, and verify that the new build number is reflected in `winver`.
Finally, I would document the root cause, corrective action, and validation results.

#### Key Interview Takeaway
**Error 0x80070002 indicates missing files; repairing the Component Store with DISM and refreshing the SoftwareDistribution cache is the standard resolution path.**

---

## Incident Case 7: Windows 10 Black Screen with Cursor After Sign-In

### 1. Incident Summary

**User Issue:** A Windows 10 workstation displays a black screen with only the mouse cursor visible after the employee signs in.

**Category:** Windows / Login / Desktop Shell

**Priority:** P2 if the employee cannot access the desktop.

**Objective:** Restore the Windows desktop shell (`explorer.exe`) and identify whether the issue involves display drivers, corrupted user profile, or conflicting startup software.

| Incident Field | Details |
|---|---|
| Primary Category | Windows |
| Subcategory | Black Screen / Windows Explorer |
| Affected Device | Windows 10 Workstation |
| Priority | P2 (High) |
| Business Impact | Employee completely locked out of the Windows desktop |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Gather Information (1 minute)
- Determine whether the sign-in screen worked normally and the issue appeared immediately after password entry.
- Check whether the cursor moves and whether keyboard shortcuts respond.
- Check whether the issue started after a recent Windows update or driver update.

#### Step 2: Restart Windows Explorer via Task Manager (2 minutes)
Press:
```text
Ctrl + Shift + Esc
```
If Task Manager opens:
1. Locate **Windows Explorer** under processes and click **Restart**.
2. If Explorer is not running, click **File** -> **Run new task**.
3. Type:
```cmd
explorer.exe
```
4. Click **OK** and check if the taskbar and desktop icons appear.

#### Step 3: Reset the Graphics Driver (1 minute)
Press the Windows display restart hotkey:
```text
Win + Ctrl + Shift + B
```
The screen will flicker, beep briefly, and restart the display graphics subsystem.

#### Step 4: Investigate Safe Mode (3 minutes)
If the black screen persists:
1. Access Windows Recovery Environment (WinRE) by holding `Shift` while selecting Restart from the sign-in screen power icon.
2. Select **Troubleshoot** -> **Advanced options** -> **Startup Settings** -> **Restart** -> press **4** for Safe Mode.
3. If Safe Mode boots with a working desktop:
   - Review recently installed display drivers in Device Manager.
   - Inspect Task Manager **Startup** tab for unapproved or broken third-party utilities.
   - Review Windows update history.

#### Step 5: Check System Files (2 minutes)
From an elevated Command Prompt:
```cmd
sfc /scannow
```

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| `explorer.exe` shell crashed or failed to launch | Launch `explorer.exe` manually via Task Manager |
| Display driver failure or display scaling conflict | Test `Win + Ctrl + Shift + B` and boot to Safe Mode |
| Corrupted `Shell` registry key in Winlogon | Check `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\Shell` (must be `explorer.exe`) |
| Third-party startup application conflict | Disable third-party startup applications via clean boot |
| Corrupted user profile | Test signing in with a different domain account |

---

### 4. Resolution and Validation
- Manually launch or repair `explorer.exe`.
- Reinstall or roll back display drivers in Safe Mode.
- Verify that on subsequent restarts, the user signs in and the desktop, taskbar, and icons load automatically.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Windows 10 displays a black screen with a movable cursor after user sign-in.

**Category:** Windows / Desktop Shell / Login.

**Troubleshooting Performed:** Reviewed Explorer process behavior, graphics driver status, recent updates, and Safe Mode functionality.

**Root Cause:** Pending Windows diagnostics.

**Resolution:** Document the successful Explorer, driver, profile, or operating system correction.

**Validation:** Confirm normal desktop loading and application access after sign-in.

**Status:** Open until successful validation.

---

### 6. Sample Interview Answer
First, I would classify this as a Windows desktop startup issue.
I would check whether the workstation displays a movable cursor and whether Task Manager can be opened using `Ctrl + Shift + Esc`.
If Task Manager works, I would attempt to launch Windows Explorer using `explorer.exe`.
If the desktop does not appear, I would reset the graphics driver using `Win + Ctrl + Shift + B` and investigate the issue through Safe Mode.
I would also review recent Windows updates, display drivers, and check the Winlogon registry key to ensure the default shell is set to `explorer.exe`.
After identifying the cause, I would apply the appropriate fix and verify that the employee can sign in and access the desktop normally.
Finally, I would document the troubleshooting and resolution in the incident ticket.

#### Key Interview Takeaway
**A movable mouse cursor on a black screen proves the Windows kernel and graphics output are functioning; the failure is the shell (`explorer.exe`) failing to initialize.**

---

## Incident Case 8: High CPU Usage Caused by wsappx

### 1. Incident Summary

**User Issue:** The Windows `wsappx` process consumes excessive CPU resources (80-100%), causing the workstation to slow down significantly.

**Category:** Windows / Performance / Microsoft Store Services

**Priority:** P3, or P2 if the workstation becomes unusable.

**Objective:** Identify the activity causing high resource consumption, determine whether it is legitimate background deployment, and restore normal performance.

| Incident Field | Details |
|---|---|
| Primary Category | Windows |
| Subcategory | High CPU / wsappx |
| Affected Service | AppX Deployment Service (`AppXSvc`) |
| Priority | P3, or P2 if system is unresponsive |
| Business Impact | Significant application latency and battery drain |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Check Resource Utilization (1 minute)
Open Task Manager (`Ctrl + Shift + Esc`):
- Expand the `wsappx` entry to see which sub-service is consuming CPU:
  - **AppX Deployment Service (`AppXSvc`)**: Installs, updates, and removes Store apps.
  - **Client License Service (`ClipSVC`)**: Handles licensing for Store apps.
- Note CPU %, Disk MB/s, and duration of high activity.

#### Step 2: Investigate Microsoft Store Activity (2 minutes)
`wsappx` spikes naturally when Windows updates built-in Store applications (Calculator, Photos, Terminal):
- Open **Microsoft Store** -> **Library**.
- Check if multiple applications are actively downloading, installing, or stuck in a loop.
- If legitimate updates are running, allow them 5-10 minutes to complete.

#### Step 3: Review AppX Deployment Event Logs (3 minutes)
If `wsappx` continues indefinitely:
- Open Event Viewer (`eventvwr.msc`).
- Navigate to: `Applications and Services Logs` -> `Microsoft` -> `Windows` -> `AppXDeployment-Server` -> `Operational`.
- Look for error events indicating an app package installation loop or corrupted manifest.

#### Step 4: Repair or Reset Problematic AppX Packages (3 minutes)
If a specific application is failing to install:
- Use PowerShell to reset the Microsoft Store cache:
```cmd
wsreset.exe
```
- Or re-register Store components via elevated PowerShell:
```powershell
Get-AppXPackage *WindowsStore* | Foreach {Add-AppxPackage -DisableDevelopmentMode -Register "$($_.InstallLocation)\AppXManifest.xml"}
```

#### Step 5: Investigate System Integrity (2 minutes)
Check for underlying component store corruption:
```cmd
sfc /scannow
```
> **Safety precaution:** Do not disable the AppXSvc service in the registry, as this will break Windows modern apps, Start Menu functionality, and sysprep operations.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Active background Store app automatic updates | Check Microsoft Store Library for downloading packages |
| Stuck or looping AppX installation | Review Event Viewer `AppXDeployment-Server` log |
| Corrupted Windows Store cache | Run `wsreset.exe` |
| Component store corruption | Run `sfc /scannow` |

---

### 4. Resolution and Validation
- Allow legitimate Store updates to conclude, or cancel and restart looping packages.
- Reset the Store cache using `wsreset.exe`.
- Monitor Task Manager and confirm that `wsappx` CPU consumption drops back to 0-1%.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** High CPU utilization associated with wsappx causes workstation performance degradation.

**Category:** Windows / Performance.

**Troubleshooting Performed:** Reviewed Task Manager, Microsoft Store activity, application deployment logs, and system health.

**Root Cause:** Pending process and application diagnostics.

**Resolution:** Document the successful update, application deployment, or system repair action.

**Validation:** Confirm normal CPU utilization and workstation responsiveness.

**Status:** Open until performance is stable.

---

### 6. Sample Interview Answer
First, I would classify this as a Windows performance issue.
I would open Task Manager and verify CPU, memory, and disk utilization.
Since `wsappx` is associated with Microsoft Store application deployment (`AppXSvc`) and licensing (`ClipSVC`), I would investigate whether applications are legitimately being updated in the background.
Next, I would review Microsoft Store Library activity and check the AppXDeployment event logs in Event Viewer.
If an app update is corrupted or stuck in an infinite loop, I would run `wsreset.exe` or repair the affected package using PowerShell.
I would avoid disabling the service completely since that breaks the Start Menu and modern apps.
Finally, I would monitor CPU usage to confirm it returns to normal baseline before closing the ticket.

#### Key Interview Takeaway
**`wsappx` handles modern app provisioning; never arbitrarily disable the service—first determine if it is performing legitimate updates or stuck in a package loop.**

---

## Incident Case 9: Audio Devices Fail After Windows Resumes From Sleep

### 1. Incident Summary

**User Issue:** Audio devices fail to initialize after Windows resumes from sleep. Restarting the workstation temporarily restores sound.

**Category:** Windows / Audio / Device Drivers / Power Management

**Priority:** P3, or P2 if essential communication applications are affected.

**Objective:** Identify why audio devices fail after sleep and restore reliable sound functionality without requiring repeated restarts.

| Incident Field | Details |
|---|---|
| Primary Category | Windows |
| Subcategory | Audio / Driver / Power Management |
| Affected Hardware | Audio Controller / Headphones / Speakers |
| Priority | P3, or P2 if communication headsets are non-functional |
| Business Impact | Employee unable to participate in meetings without rebooting PC |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Gather Information (1 minute)
- Identify whether the issue affects internal speakers, external USB headsets, 3.5mm analog jacks, or Bluetooth audio.
- Determine whether the failure occurs after every sleep/hibernation cycle.
- Review recent Windows updates and audio driver installations.

#### Step 2: Check Audio Device Settings (2 minutes)
Open Windows Sound Settings (`Win + I` -> System -> Sound):
- Verify whether the output/input device is listed or displayed as "No output devices found".
- Check whether the device is set as the Default Audio Device.

#### Step 3: Review Device Manager (2 minutes)
Open Device Manager (`devmgmt.msc`):
- Expand **Sound, video and game controllers** and **Audio inputs and outputs**.
- Check for yellow warning triangles (Code 10, Code 43).
- Check the audio controller driver version and manufacturer (Realtek, Conexant, Intel High Definition Audio).

#### Step 4: Restart Audio Services (2 minutes)
Open Services (`services.msc`) and check:
- **Windows Audio** (`Audiosrv`)
- **Windows Audio Endpoint Builder** (`AudioEndpointBuilder`)
If restarting these services restores audio without a full system reboot, the issue is directly tied to service wake-up handling.

#### Step 5: Investigate Drivers and Power Management (3 minutes)
- In Device Manager, check if the audio controller or USB Root Hub has an option under **Power Management** for "Allow the computer to turn off this device to save power", and disable it if present.
- Download and install the manufacturer-certified OEM audio driver rather than generic Microsoft High Definition Audio drivers.
- If the issue began after a recent driver update, select **Roll Back Driver** in Device Manager.

#### Step 6: Test Sleep and Resume (2 minutes)
- Put the workstation into sleep mode.
- Resume from sleep after 1 minute.
- Test playback via YouTube, Windows sound test, or a Teams audio test call.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Audio driver failing power-state transition (D3 to D0) | Inspect driver version and system event logs (Kernel-Power) |
| Windows Audio Endpoint Builder service crashing on resume | Review System event log for service crash events |
| USB selective suspend shutting down USB audio interface | Adjust power plan USB settings |
| Fast Startup holding corrupted kernel driver state | Disable Fast Startup in Control Panel Power Options |

---

### 4. Resolution and Validation
- Update to the latest OEM audio driver or roll back to a known-stable version.
- Disable Fast Startup or USB selective suspend if sleep transition states are failing.
- Perform multiple sleep/resume cycles to verify audio initializes reliably without reboots.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Audio devices fail after Windows resumes from sleep mode.

**Category:** Windows / Audio / Power Management.

**Troubleshooting Performed:** Reviewed audio settings, device drivers, Windows Audio services, power management, and event logs.

**Root Cause:** Pending audio driver and power-state diagnostics.

**Resolution:** Document the confirmed driver, service, or power management correction.

**Validation:** Confirm audio functionality after repeated sleep-and-resume tests.

**Status:** Open until audio stability is verified.

---

### 6. Sample Interview Answer
First, I would classify this as a Windows audio and power management issue.
I would check whether the problem affects speakers, headphones, or microphones and whether it occurs after every sleep cycle.
Next, I would verify the audio device settings and check Device Manager for driver errors or Code 10/43 states.
I would also review the Windows Audio services and investigate whether the audio driver fails to transition from low-power state D3 back to active state D0.
If necessary, I would update to the manufacturer's certified audio driver, disable Fast Startup, and review power management settings.
Finally, I would test multiple sleep-and-resume cycles and confirm that audio works without restarting the workstation.

#### Key Interview Takeaway
**Because a reboot temporarily restores sound, the problem is not broken hardware but a driver failing power-state transitions during wake-up.**

---

## Incident Case 10: File Explorer Freezes When Opening Large Media Folders

### 1. Incident Summary

**User Issue:** Windows File Explorer repeatedly freezes or crashes when opening folders containing large image or video files.

**Category:** Windows / File Explorer / Performance

**Priority:** P3, or P2 if essential work is blocked.

**Objective:** Identify whether the issue is caused by thumbnail generation, third-party shell extensions, corrupted media files, storage problems, or system resource limitations.

| Incident Field | Details |
|---|---|
| Primary Category | Windows |
| Subcategory | File Explorer / Performance / Crashes |
| Affected Application | Windows File Explorer (`explorer.exe`) |
| Priority | P3, or P2 if business-critical workflows are blocked |
| Business Impact | User cannot browse, organize, or upload media assets |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Assess the Issue (1 minute)
- Determine whether File Explorer crashes in all folders or only specific media-heavy folders.
- Check whether the affected folder is local (C: or D: drive), on a network share, or synchronized through OneDrive.
- Identify the approximate number and size of files in the folder.
- Review when the problem started.

#### Step 2: Check System Resources (2 minutes)
Open Task Manager (`Ctrl + Shift + Esc`) and review:
- CPU utilization (is an audio/video preview handler maxing out a core?).
- Memory usage.
- Disk activity and response times.
- `explorer.exe` process status and handles.

#### Step 3: Restart Windows Explorer (1 minute)
In Task Manager:
1. Locate **Windows Explorer** under Windows processes.
2. Click **Restart**.
3. Reopen the affected folder.

#### Step 4: Investigate Thumbnail Generation (2 minutes)
File Explorer frequently hangs while extracting previews from massive video containers or high-resolution RAW images:
1. Open File Explorer Options (`Win + R` -> `control.exe folders`).
2. Navigate to the **View** tab.
3. Check **Always show icons, never thumbnails**.
4. Click **Apply** and **OK**.
5. Reopen the media folder.
*If the folder opens instantly without freezing, thumbnail generation or a third-party codec is the confirmed culprit.*

#### Step 5: Investigate Shell Extensions (3 minutes)
Third-party context-menu handlers (cloud sync tools, media players, compression tools) often hook into Explorer and cause unhandled exceptions:
- Review recently installed media or compression applications.
- Use ShellExView (if authorized) or a clean-boot diagnostic test to identify crashing shell extensions.

#### Step 6: Check System and Storage Health (3 minutes)
Verify protected system files:
```cmd
sfc /scannow
```
Inspect the local volume for NTFS filesystem corruption:
```cmd
chkdsk C: /scan
```

#### Step 7: Review Crash Information (2 minutes)
Open Windows Reliability Monitor to inspect crash events:
```cmd
perfmon /rel
```
Examine `explorer.exe` crash events and identify faulting modules (e.g., a specific video codec `.dll` or shell extension).

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Thumbnail extraction hanging on corrupt media file | Test with "Always show icons, never thumbnails" enabled |
| Crashing third-party shell extension or codec | Inspect faulting module in Reliability Monitor (`perfmon /rel`) |
| Disk read errors or bad sectors | Run `chkdsk /scan` and inspect SMART health |
| Network/cloud storage latency generating previews | Compare behavior between local drive and network share |
| Insufficient RAM or disk bandwidth | Monitor Task Manager during folder loading |

---

### 4. Resolution and Validation
- Clear the Windows thumbnail cache (`cleanmgr` -> Thumbnails).
- Update or remove the offending third-party codec pack or shell extension.
- Repair system files with SFC if system components are corrupted.
- Verify that File Explorer opens media folders smoothly without freezing or crashing.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Windows File Explorer freezes or crashes when opening folders containing large image or video files.

**Category:** Windows / File Explorer / Performance.

**Troubleshooting Performed:** Reviewed system resources, Explorer process behavior, thumbnail generation, shell extensions, storage health, and crash logs.

**Root Cause:** Pending File Explorer and system diagnostics.

**Resolution:** Document the successful thumbnail, software, storage, or operating system correction.

**Validation:** Confirm that affected folders open normally and File Explorer remains responsive.

**Status:** Open until application stability is verified.

---

### 6. Sample Interview Answer
First, I would classify this as a Windows File Explorer performance issue.
I would check whether the problem occurs in all folders or only folders containing large image and video files.
Next, I would review CPU, memory, and disk utilization through Task Manager and restart Windows Explorer.
Since the problem occurs specifically with media files, I would temporarily disable thumbnail previews under Folder Options to determine whether thumbnail generation is causing the hang.
If the issue persists, I would investigate third-party shell extensions, corrupted media files, and storage performance.
I would also review Reliability Monitor for File Explorer crash details to identify the faulting DLL module.
After identifying the cause and applying the fix, I would verify that the affected folders open successfully without freezing.
Finally, I would document the root cause and resolution in the incident ticket.

#### Key Interview Takeaway
**When File Explorer crashes only in media-heavy folders, thumbnail generation, media codecs, and third-party shell extensions are the primary investigation targets.**
