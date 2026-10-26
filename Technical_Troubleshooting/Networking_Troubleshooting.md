# Task 1: Internet Connectivity Issue on a Personal Laptop

## 1. Incident Summary

**Issue:** The user reports that they cannot access the internet on their personal laptop and have an important meeting in 10 minutes.

**Objective:** Restore internet connectivity as quickly as possible or provide an alternative connection so the user can join the meeting on time.

| Field | Details |
|---|---|
| Incident Type | Network Connectivity |
| Affected Device | Personal Laptop |
| Priority | High, due to the time-sensitive meeting |
| Business Impact | User may be unable to attend the scheduled meeting |
| Initial Status | Open |
| Target Resolution | Within 10 minutes, if feasible |

## 2. Troubleshooting and Resolution Procedure

### Step 1: Understand the Issue (1 minute)

I would ask the user a few quick questions:

- Is Wi-Fi connected, or does the laptop show "No Internet"?
- Are other devices, such as a mobile phone, able to access the internet using the same Wi-Fi?
- Is the issue affecting all websites or only the meeting application?
- Is the user connected to a home Wi-Fi network or a mobile hotspot?

**Purpose:** Quickly determine whether the issue is related to the laptop, Wi-Fi network, or internet connection.

### Step 2: Perform Basic Troubleshooting (2 minutes)

I would guide the user through these steps:

1. Verify that Wi-Fi is enabled and Airplane Mode is turned off.
2. Disconnect from the current Wi-Fi network and reconnect.
3. Confirm that the correct Wi-Fi password is being used, if prompted.
4. Open a browser and try accessing a reliable website.
5. If the issue persists, check whether other devices can access the internet through the same network.

**Expected outcome:** Identify and resolve common connectivity issues without making unnecessary system changes.

### Step 3: Try an Alternative Connection (2 minutes)

Since the meeting starts in 10 minutes, I would prioritize getting the user connected rather than spending too much time diagnosing the underlying problem.

**Recommended option: Mobile hotspot**

1. Enable the mobile hotspot on the user's smartphone.
2. Connect the laptop to the hotspot using Wi-Fi.
3. Open the meeting application or meeting link.
4. Verify that the connection is stable enough for audio and video.

If the laptop's Wi-Fi is not working, I would consider a USB tethering connection, provided the phone and laptop support it.

**Expected outcome:** Restore internet access through an alternative network.

### Step 4: Perform Additional Troubleshooting (3 minutes)

If the user still cannot connect, I would perform the following checks, provided an alternative connection is not already working.

**A. Run the Windows Network Troubleshooter**
- Open **Settings → Network & Internet**.
- Navigate to the available network troubleshooting options.
- Run the relevant troubleshooter and follow its recommendations.

**B. Check the IP configuration**
Open Command Prompt and run:

```cmd
ipconfig
```

Check whether the Wi-Fi adapter has a valid IP address and default gateway.

**C. Test connectivity**

```cmd
ping 8.8.8.8
```

If this succeeds but websites do not load, DNS resolution may be the issue.

Test DNS using:

```cmd
nslookup google.com
```

Interpret the results:
- **Ping succeeds and DNS lookup fails:** Investigate DNS resolution.
- **Ping fails:** Check the local network, gateway, and internet connection. Note that some networks block ICMP traffic, so a failed ping alone does not prove that internet access is unavailable.
- **Both succeed but the browser fails:** Investigate browser settings, proxy configuration, VPN interference, or application-specific issues.

### Step 5: Verify Meeting Access (2 minutes)

Once connectivity is restored:

1. Open the meeting link.
2. Confirm that the meeting application loads successfully.
3. Test the microphone and speakers.
4. Ask the user to join the meeting.
5. Confirm that the user can communicate with other participants.

**Priority:** Ensure the user joins the meeting before attempting any further nonessential troubleshooting.

*Time management note: These time allocations are targets, not guaranteed durations. If the hotspot works, stop troubleshooting and help the user join the meeting immediately.*

---

## 3. Root Cause Analysis

The root cause cannot be confirmed until troubleshooting is completed.

Possible causes include:
- Wi-Fi adapter disabled or disconnected.
- Router or ISP connectivity failure.
- Incorrect IP configuration.
- DNS resolution failure.
- Network adapter driver or hardware issue.
- VPN or proxy configuration problems.

## 4. Preventive Measures

After the meeting, I would recommend:

- Check router and ISP stability.
- Update the Wi-Fi adapter driver if necessary.
- Keep a mobile hotspot available as a backup.
- Maintain updated network configurations.
- Document the confirmed root cause and resolution for future reference.

Since this is a **personal laptop**, I would also respect the user's privacy and avoid making administrative changes or installing software without their consent.

---

## 5. Sample Interview Answer

If an interviewer asks how you would handle this situation, you can answer as follows:

First, I would assess the urgency and business impact because the user has an important meeting in 10 minutes.

I would quickly check whether Wi-Fi is enabled, whether the laptop is connected to the network, and whether other devices can access the internet. Based on the results, I would determine whether the problem is with the laptop or the network.

Since time is critical, I would prioritize restoring connectivity over performing extensive troubleshooting. If the primary Wi-Fi connection is unavailable, I would help the user connect through a mobile hotspot or USB tethering, provided the necessary equipment is available.

Once the connection is restored, I would verify that the meeting application opens, test the audio, and ensure the user can join the meeting.

After the meeting, I would investigate the underlying cause using appropriate network diagnostic commands, document the resolution, and recommend preventive measures.

My priority would be to minimize business disruption, restore the service quickly, and ensure the user can attend the meeting on time.

### Key Interview Point

**Prioritize service restoration over complete root cause analysis when a user faces an immediate business deadline.** Restore connectivity using the fastest safe workaround, then investigate the underlying issue after the user is able to join the meeting.

---

# Incident Case 2: Corporate Laptop Cannot Connect to the Internet

## 1. Incident Summary

**Issue:** An employee cannot access the internet on their corporate laptop while working from the office. They have an important meeting in 10 minutes.

**Objective:** Restore network connectivity as quickly as possible, help the employee join the meeting on time, and follow corporate IT security policies.

| Incident Field | Details |
|---|---|
| Incident Type | Network Connectivity |
| Affected Device | Corporate Laptop |
| Location | Office |
| Priority | High, depending on business impact |
| Business Impact | Employee may be unable to attend the scheduled meeting |
| Initial Status | Open |
| Target | Restore connectivity or provide an approved alternative before the meeting |

## 2. Troubleshooting and Resolution

### Step 1: Assess the Issue (1 minute)

I would ask the employee a few quick questions:

- Is the laptop connected to the corporate Wi-Fi or Ethernet?
- Does it show "Connected, no internet" or "No internet access"?
- Are nearby colleagues experiencing the same issue?
- Can the employee access internal corporate applications?
- Did the issue start after a recent update, VPN connection, or network change?

**Purpose:** Determine whether the problem is isolated to the laptop or affects the office network.

### Step 2: Perform Basic Network Checks (2 minutes)

I would guide the employee through the following checks:

1. Confirm that Wi-Fi is enabled and Airplane Mode is turned off.
2. If using Ethernet, check that the network cable is securely connected and the link indicator is active.
3. Verify that the laptop is connected to the correct corporate network.
4. Check whether other employees can access the internet.
5. If the laptop is connected to Wi-Fi, disconnect and reconnect only if appropriate and permitted by corporate policy.

**Expected outcome:** Identify simple connectivity issues without making unnecessary changes to the corporate device.

### Step 3: Restore Connectivity Using an Approved Alternative (2 minutes)

Because the meeting starts in 10 minutes, I would prioritize service restoration.

Depending on company policy and available resources, I would consider:

- **Alternative network connection:** Move the employee to an approved working Ethernet port or another authorized corporate network connection.
- **Meeting room device:** Help the employee join using an available authorized meeting room system or another managed corporate device.
- **Corporate IT assistance:** Contact the network support team if the issue appears to affect multiple users or requires access to network infrastructure.

I would **not connect the corporate laptop to an unauthorized personal hotspot** or bypass corporate security controls without explicit authorization.

### Step 4: Perform Network Diagnostics (3 minutes)

If the issue remains unresolved, I would perform basic diagnostics on the Windows laptop.

**A. Check IP configuration**

Open Command Prompt and run:

```cmd
ipconfig /all
```

Check:
- Whether the network adapter is enabled.
- Whether the laptop has a valid IP address.
- Whether a default gateway is configured.
- Whether the DNS servers are correctly assigned.

A `169.254.x.x` IPv4 address may indicate that the laptop failed to obtain an address through DHCP.

**B. Test the network gateway**

```cmd
ping <default-gateway-IP>
```

Replace `<default-gateway-IP>` with the actual gateway address shown by `ipconfig`.

If the gateway is unreachable, investigate the local network connection, VLAN, Wi-Fi association, or network access configuration. A failed ping alone is not conclusive because ICMP traffic may be blocked.

**C. Test internet connectivity**

```cmd
ping 8.8.8.8
```

If the gateway is reachable but this test fails, investigate upstream connectivity, routing, or corporate firewall restrictions.

**D. Test DNS resolution**

```cmd
nslookup google.com
```

If IP connectivity works but DNS resolution fails, investigate the assigned corporate DNS servers and their availability.

**Important:** I would avoid resetting network settings, changing DNS servers, disabling security software, or modifying proxy settings without authorization, since these changes may disrupt corporate connectivity or violate security policies.

### Step 5: Escalate and Verify (2 minutes)

If the issue persists:

1. Contact the network support team or service desk.
2. Provide the affected user's details, device name, location, error message, and diagnostic results.
3. Report whether other employees are affected.
4. Request investigation of DHCP, DNS, network access controls, Wi-Fi access points, switches, or upstream connectivity, as indicated by the evidence.
5. Help the employee join the meeting through an approved alternative while the incident is investigated.
6. Once connectivity is restored, verify internet access and confirm that the employee can use the required meeting application.

**Priority:** Ensure the employee can attend the meeting first, then continue root cause analysis.

*The time allocations are targets. If an approved workaround restores access sooner, stop troubleshooting and help the employee join the meeting immediately.*

---

## 3. Root Cause Analysis

The root cause must be confirmed through diagnostic evidence.

| Possible Cause | Recommended Investigation |
|---|---|
| Incorrect or missing IP address | Check DHCP lease and adapter configuration |
| DNS failure | Verify corporate DNS server availability and resolution |
| Office network outage | Check whether multiple employees are affected |
| Wi-Fi or Ethernet connectivity issue | Verify access point association, cable, and network port |
| VPN or proxy issue | Check approved VPN and proxy configuration |
| Network access restriction | Review authentication, NAC, VLAN, or access-control policies |
| Firewall or routing issue | Escalate to the network team to inspect relevant policies and routes |

## 4. ITSM Ticket Resolution Notes

Use the following template after performing the actual troubleshooting.

**Incident:** Employee unable to access the internet on a corporate laptop at the office.

**Business Impact:** The employee may be unable to attend an upcoming meeting.

**Initial Checks:** Verified network connection status, checked whether other users were affected, and reviewed the laptop's IP configuration.

**Troubleshooting Performed:** Document the diagnostic tests, findings, and corrective actions actually performed.

**Root Cause:** Pending investigation until confirmed by diagnostic evidence.

**Resolution:** Record the fix or approved workaround used to restore connectivity.

**Validation:** Confirmed that internet access was restored and the employee could access the required meeting application.

**Status:** Resolved after successful validation. Otherwise, keep the incident open or escalated according to the service desk procedure.

## 5. Sample Interview Answer

If the interviewer asks, "How would you handle this situation?", you can respond:

First, I would assess the urgency because the employee has an important meeting in 10 minutes. My immediate priority would be to restore connectivity or provide an approved alternative so the employee can join the meeting on time.

I would quickly check whether the laptop is connected through corporate Wi-Fi or Ethernet and whether other employees are experiencing the same issue. This would help me determine whether the problem is isolated to the device or related to the office network.

Next, I would check the laptop's IP configuration using the `ipconfig /all` command and perform appropriate gateway, connectivity, and DNS tests. Based on the results, I would narrow down the possible cause.

Since this is a corporate device, I would follow company security policies and avoid unauthorized network changes. If the issue cannot be resolved quickly, I would contact the network support team and help the employee use an approved alternative to join the meeting.

After the meeting, I would continue investigating the root cause, document the troubleshooting steps and resolution in the incident ticket, and verify that connectivity is stable.

My approach would be to minimize business disruption, maintain corporate security, and follow the incident management process.

### Key Difference: Personal Laptop vs. Corporate Laptop

| Personal Laptop | Corporate Laptop |
|---|---|
| Personal hotspot may be an option with the user's consent. | Use only company-approved alternative connections. |
| The user may have administrative control. | Follow corporate change and security policies. |
| Troubleshooting can include user-approved configuration changes. | Configuration changes may require IT authorization. |
| Escalation may involve the ISP or device manufacturer. | Escalation may involve the service desk, network team, or security team. |

**Remember for interviews:** Demonstrate three priorities: **restore service quickly, protect corporate security, and document the incident accurately.**
---

# Incident Case 3: Laptop Powers On but Display Remains Blank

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

### To Narrow Down the Actual Fault

Please provide these three details:

1. **Laptop brand:** Dell, HP, Lenovo, Acer, ASUS, or another brand.
2. **Flashing pattern:** Which indicator flashes, and how many times before the pattern repeats?
3. **Fan behavior:** Does the fan spin, and does the laptop appear to stay powered on?

With these details, I can recommend more specific troubleshooting steps for the device.
---

