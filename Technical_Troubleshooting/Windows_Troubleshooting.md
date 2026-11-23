# Windows Incident Scenarios & Troubleshooting Guide

Follows the [Troubleshooting Documentation Standard](../Troubleshooting_Standards.md).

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
