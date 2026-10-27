# Incident Case 1: Laptop Powers On but Display Remains Blank

Follows the [Troubleshooting Documentation Standard](../Troubleshooting_Standards.md).

---

## 1. Incident Summary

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

## 2. Troubleshooting Procedure

### Step 1: Gather Initial Information (1 minute)

I would ask the user:

1. Is the laptop completely blank, or is the screen backlight visible?
2. Do the fans spin, or can you hear any startup sounds?
3. Are the power and status indicators flashing in a specific pattern?
4. Did the issue begin after a drop, liquid spill, power interruption, or recent update?
5. What is the laptop's manufacturer and model?

**Purpose:** Determine whether the laptop is failing to start or whether it starts successfully but cannot display an image.

### Step 2: Perform Basic Power Checks (2 minutes)

I would guide the user through these steps:

1. Disconnect the laptop from its charger and remove connected peripherals, such as USB drives, docking stations, and external monitors.
2. Inspect the charger, cable, and charging port for visible damage.
3. If there is no indication of liquid damage or another electrical hazard, reconnect the original compatible charger.
4. Check whether the charging and power indicators behave normally.
5. If the manufacturer supports a power reset, follow its instructions. For a laptop with a removable battery, this may involve removing the battery. For models with an internal battery, use only the manufacturer's approved procedure.

**Expected outcome:** Rule out a temporary power-state issue or a problem caused by a connected peripheral.

**Safety precaution:** Do not open the laptop, disconnect an internal battery, or attempt hardware repairs without authorization and appropriate technical training.

### Step 3: Check the Display (2 minutes)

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

### Step 4: Interpret the Flashing Indicators (2 minutes)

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

### Step 5: Perform Manufacturer-Approved Diagnostics (2 minutes)

If the issue persists, I would:

1. Record the exact flashing pattern.
2. Consult the manufacturer's troubleshooting guide for the specific laptop model.
3. Run built-in hardware diagnostics if the laptop supports them and the diagnostic interface is accessible.
4. Check whether the device can display the BIOS/UEFI setup screen.
5. If the laptop remains unresponsive, arrange hardware diagnostics through the authorized IT support team or service provider.

I would not repeatedly force the laptop to restart, attempt an unverified BIOS recovery, or reseat RAM without confirming that the procedure is appropriate for the model.

If there are signs of liquid damage, a burning smell, unusual heat, or a swollen battery, I would stop attempting to power on the device and arrange professional inspection.

---

## 3. Root Cause Analysis

The root cause is **not yet confirmed**.

The most useful next step is to identify the manufacturer and interpret the flashing indicator pattern.

For example, some manufacturers use specific combinations of power and battery light flashes to identify memory, BIOS, or motherboard errors. These codes are not universal.

## 4. Resolution and Validation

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

## 5. Sample ITSM Ticket Notes

**Incident Summary:** Laptop powers on with flashing status and power indicators, but the display remains blank.

**Impact:** User is unable to access the laptop.

**Initial Checks:** Recorded the indicator behavior, checked the power supply, disconnected external peripherals, and inspected the display response.

**Troubleshooting Performed:** Document the power reset, external display test, diagnostic checks, and their actual results.

**Root Cause:** Pending manufacturer-specific indicator-code analysis and hardware diagnostics.

**Resolution:** Pending identification of the faulty component or startup issue.

**Validation:** Confirm that the laptop starts successfully and the display operates normally after corrective action.

**Status:** Open / Escalated until the issue is resolved and validated.

## 6. Sample Interview Answer

First, I would assess the issue and gather information about the laptop's manufacturer, model, and flashing indicator pattern. I would also ask whether the issue started after a hardware incident, power interruption, or recent update.

I would begin with basic troubleshooting by checking the charger, disconnecting external peripherals, and performing a manufacturer-approved power reset if appropriate.

Next, I would check whether the laptop appears to complete startup and connect an external monitor to determine whether the problem is limited to the internal display.

Since the power and status indicators are flashing, I would record the exact pattern and refer to the manufacturer's diagnostic documentation. Depending on the results, I would investigate potential power, memory, display, or firmware issues.

If the problem requires hardware repair, I would escalate it to the authorized hardware support team rather than attempting an unapproved repair.

Finally, I would document the troubleshooting steps, confirmed root cause, and corrective action in the incident ticket. I would close the ticket only after verifying that the laptop starts normally and the display works.

My priority would be to diagnose the issue systematically, avoid unnecessary hardware changes, and restore the user's device safely.

### Key Interview Takeaway

**Do not assume that a blank screen means the display is faulty.** First determine whether the laptop is completing startup, check an external monitor, and identify the manufacturer's flashing-light error code.
---

### Incident Case 4: Blue Screen on Laptop Startup

**Incident Category:** Windows / Operating System

**Subcategory:** Blue Screen of Death (BSOD) / Startup Failure

**Issue Summary:** The laptop powers on, and the status and power indicators flash, but the display shows a blue screen.

**Recommended Troubleshooting:**
1. Check whether a Blue Screen of Death (BSOD) error message or stop code is displayed.
2. Disconnect external peripherals and restart the laptop if safe to do so.
3. If Windows fails to start, access Windows Recovery Environment (WinRE).
4. Attempt Startup Repair.
5. If the issue persists, investigate recent driver updates, Windows updates, or hardware errors.

**Priority:** Medium to High, depending on business impact and user availability.

**Escalation:** Escalate to the Windows or hardware support team if recovery attempts fail or the flashing indicators suggest a hardware fault.

**Classification Note:** Since the screen displays a blue screen, classify the incident under **Windows / Operating System** initially. If diagnostics identify a hardware failure, reclassify it under **Other / Hardware**.
---
