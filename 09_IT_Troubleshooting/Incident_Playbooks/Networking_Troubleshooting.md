# Networking Incident Scenarios & Troubleshooting Guide

Follows the [Troubleshooting Documentation Standard](../../Troubleshooting_Standards.md).

---

## Incident Case 1: Internet Connectivity Issue on a Personal Laptop

### 1. Incident Summary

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

### 2. Troubleshooting and Resolution Procedure

#### Step 1: Understand the Issue (1 minute)

I would ask the user a few quick questions:

- Is Wi-Fi connected, or does the laptop show "No Internet"?
- Are other devices, such as a mobile phone, able to access the internet using the same Wi-Fi?
- Is the issue affecting all websites or only the meeting application?
- Is the user connected to a home Wi-Fi network or a mobile hotspot?

**Purpose:** Quickly determine whether the issue is related to the laptop, Wi-Fi network, or internet connection.

#### Step 2: Perform Basic Troubleshooting (2 minutes)

I would guide the user through these steps:

1. Verify that Wi-Fi is enabled and Airplane Mode is turned off.
2. Disconnect from the current Wi-Fi network and reconnect.
3. Confirm that the correct Wi-Fi password is being used, if prompted.
4. Open a browser and try accessing a reliable website.
5. If the issue persists, check whether other devices can access the internet through the same network.

**Expected outcome:** Identify and resolve common connectivity issues without making unnecessary system changes.

#### Step 3: Try an Alternative Connection (2 minutes)

Since the meeting starts in 10 minutes, I would prioritize getting the user connected rather than spending too much time diagnosing the underlying problem.

**Recommended option: Mobile hotspot**

1. Enable the mobile hotspot on the user's smartphone.
2. Connect the laptop to the hotspot using Wi-Fi.
3. Open the meeting application or meeting link.
4. Verify that the connection is stable enough for audio and video.

If the laptop's Wi-Fi is not working, I would consider a USB tethering connection, provided the phone and laptop support it.

**Expected outcome:** Restore internet access through an alternative network.

#### Step 4: Perform Additional Troubleshooting (3 minutes)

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

#### Step 5: Verify Meeting Access (2 minutes)

Once connectivity is restored:

1. Open the meeting link.
2. Confirm that the meeting application loads successfully.
3. Test the microphone and speakers.
4. Ask the user to join the meeting.
5. Confirm that the user can communicate with other participants.

**Priority:** Ensure the user joins the meeting before attempting any further nonessential troubleshooting.

*Time management note: These time allocations are targets, not guaranteed durations. If the hotspot works, stop troubleshooting and help the user join the meeting immediately.*

---

### 3. Root Cause Analysis

The root cause cannot be confirmed until troubleshooting is completed.

Possible causes include:
- Wi-Fi adapter disabled or disconnected.
- Router or ISP connectivity failure.
- Incorrect IP configuration.
- DNS resolution failure.
- Network adapter driver or hardware issue.
- VPN or proxy configuration problems.

### 4. Preventive Measures

After the meeting, I would recommend:

- Check router and ISP stability.
- Update the Wi-Fi adapter driver if necessary.
- Keep a mobile hotspot available as a backup.
- Maintain updated network configurations.
- Document the confirmed root cause and resolution for future reference.

Since this is a **personal laptop**, I would also respect the user's privacy and avoid making administrative changes or installing software without their consent.

---

### 5. Sample Interview Answer

If an interviewer asks how you would handle this situation, you can answer as follows:

First, I would assess the urgency and business impact because the user has an important meeting in 10 minutes.

I would quickly check whether Wi-Fi is enabled, whether the laptop is connected to the network, and whether other devices can access the internet. Based on the results, I would determine whether the problem is with the laptop or the network.

Since time is critical, I would prioritize restoring connectivity over performing extensive troubleshooting. If the primary Wi-Fi connection is unavailable, I would help the user connect through a mobile hotspot or USB tethering, provided the necessary equipment is available.

Once the connection is restored, I would verify that the meeting application opens, test the audio, and ensure the user can join the meeting.

After the meeting, I would investigate the underlying cause using appropriate network diagnostic commands, document the resolution, and recommend preventive measures.

My priority would be to minimize business disruption, restore the service quickly, and ensure the user can attend the meeting on time.

#### Key Interview Point

**Prioritize service restoration over complete root cause analysis when a user faces an immediate business deadline.** Restore connectivity using the fastest safe workaround, then investigate the underlying issue after the user is able to join the meeting.

---

## Incident Case 2: Corporate Laptop Cannot Connect to the Internet

### 1. Incident Summary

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

### 2. Troubleshooting and Resolution

#### Step 1: Assess the Issue (1 minute)

I would ask the employee a few quick questions:

- Is the laptop connected to the corporate Wi-Fi or Ethernet?
- Does it show "Connected, no internet" or "No internet access"?
- Are nearby colleagues experiencing the same issue?
- Can the employee access internal corporate applications?
- Did the issue start after a recent update, VPN connection, or network change?

**Purpose:** Determine whether the problem is isolated to the laptop or affects the office network.

#### Step 2: Perform Basic Network Checks (2 minutes)

I would guide the employee through the following checks:

1. Confirm that Wi-Fi is enabled and Airplane Mode is turned off.
2. If using Ethernet, check that the network cable is securely connected and the link indicator is active.
3. Verify that the laptop is connected to the correct corporate network.
4. Check whether other employees can access the internet.
5. If the laptop is connected to Wi-Fi, disconnect and reconnect only if appropriate and permitted by corporate policy.

**Expected outcome:** Identify simple connectivity issues without making unnecessary changes to the corporate device.

#### Step 3: Restore Connectivity Using an Approved Alternative (2 minutes)

Because the meeting starts in 10 minutes, I would prioritize service restoration.

Depending on company policy and available resources, I would consider:

- **Alternative network connection:** Move the employee to an approved working Ethernet port or another authorized corporate network connection.
- **Meeting room device:** Help the employee join using an available authorized meeting room system or another managed corporate device.
- **Corporate IT assistance:** Contact the network support team if the issue appears to affect multiple users or requires access to network infrastructure.

I would **not connect the corporate laptop to an unauthorized personal hotspot** or bypass corporate security controls without explicit authorization.

#### Step 4: Perform Network Diagnostics (3 minutes)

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

#### Step 5: Escalate and Verify (2 minutes)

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

### 3. Root Cause Analysis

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

### 4. ITSM Ticket Resolution Notes

Use the following template after performing the actual troubleshooting.

**Incident:** Employee unable to access the internet on a corporate laptop at the office.

**Business Impact:** The employee may be unable to attend an upcoming meeting.

**Initial Checks:** Verified network connection status, checked whether other users were affected, and reviewed the laptop's IP configuration.

**Troubleshooting Performed:** Document the diagnostic tests, findings, and corrective actions actually performed.

**Root Cause:** Pending investigation until confirmed by diagnostic evidence.

**Resolution:** Record the fix or approved workaround used to restore connectivity.

**Validation:** Confirmed that internet access was restored and the employee could access the required meeting application.

**Status:** Resolved after successful validation. Otherwise, keep the incident open or escalated according to the service desk procedure.

### 5. Sample Interview Answer

If the interviewer asks, "How would you handle this situation?", you can respond:

First, I would assess the urgency because the employee has an important meeting in 10 minutes. My immediate priority would be to restore connectivity or provide an approved alternative so the employee can join the meeting on time.

I would quickly check whether the laptop is connected through corporate Wi-Fi or Ethernet and whether other employees are experiencing the same issue. This would help me determine whether the problem is isolated to the device or related to the office network.

Next, I would check the laptop's IP configuration using the `ipconfig /all` command and perform appropriate gateway, connectivity, and DNS tests. Based on the results, I would narrow down the possible cause.

Since this is a corporate device, I would follow company security policies and avoid unauthorized network changes. If the issue cannot be resolved quickly, I would contact the network support team and help the employee use an approved alternative to join the meeting.

After the meeting, I would continue investigating the root cause, document the troubleshooting steps and resolution in the incident ticket, and verify that connectivity is stable.

My approach would be to minimize business disruption, maintain corporate security, and follow the incident management process.

#### Key Difference: Personal Laptop vs. Corporate Laptop

| Personal Laptop | Corporate Laptop |
|---|---|
| Personal hotspot may be an option with the user's consent. | Use only company-approved alternative connections. |
| The user may have administrative control. | Follow corporate change and security policies. |
| Troubleshooting can include user-approved configuration changes. | Configuration changes may require IT authorization. |
| Escalation may involve the ISP or device manufacturer. | Escalation may involve the service desk, network team, or security team. |

**Remember for interviews:** Demonstrate three priorities: **restore service quickly, protect corporate security, and document the incident accurately.**

---

## Incident Case 3: IP Address Conflict After Router Reboot

### 1. Incident Summary

**User Issue:** An employee loses access to network shares and local network printers after a router reboot. Windows displays an "IP Address Conflict" warning.

**Objective:** Identify the duplicate IP address, restore proper network configuration, and re-establish access to shared resources and printers without disrupting other devices.

| Incident Field | Details |
|---|---|
| Primary Category | Networking |
| Subcategory | TCP/IP / DHCP / IP Address Conflict |
| Affected Device | Windows Workstation |
| Priority | P2, depending on business impact |
| Business Impact | Unable to access network shares and network printers |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Gather Initial Information (2 minutes)

I would ask the employee:
- Did the issue begin immediately after the router reboot?
- Are other employees experiencing similar connectivity issues?
- Is the workstation connected through Ethernet or Wi-Fi?
- Are both network shares and printers inaccessible?
- Has the workstation been configured with a static IP address?

**Purpose:** Determine whether the issue is caused by DHCP, a duplicate static IP address, or a broader network configuration problem.

#### Step 2: Verify IP Configuration (2 minutes)

Open Command Prompt and run:

```cmd
ipconfig /all
```

Check the following:
- IPv4 address and subnet mask.
- Default gateway.
- DHCP Enabled status.
- DHCP server address.
- DNS server configuration.
- Whether the assigned IP address matches the expected corporate subnet.

**Expected outcome:** Identify incorrect addressing or evidence of a duplicate IP configuration.

#### Step 3: Resolve the IP Address Conflict (3 minutes)

If the workstation uses DHCP, I would attempt to renew its address after confirming that the DHCP service is available.

Run:

```cmd
ipconfig /release
ipconfig /renew
```

These commands release and request a new DHCP lease. They may temporarily interrupt connectivity and should be performed only on the affected adapter with appropriate authorization.

Next, run:

```cmd
ipconfig /all
```

Verify that the workstation has received a valid IP address.

If the conflict persists:
- Check DHCP server logs and lease records.
- Verify that the DHCP scope has available addresses.
- Identify whether another device has been manually configured with the same IP.
- Check DHCP reservations and address exclusions.
- Escalate to the network administrator to correct duplicate static addressing or DHCP configuration.

> **Important:** Do not manually assign an arbitrary IP address or modify corporate router settings without authorization.

#### Step 4: Verify Network Connectivity (3 minutes)

**A. Test the default gateway**
```cmd
ping <default-gateway-IP>
```

**B. Test the file server**
```cmd
ping <file-server-IP>
```

**C. Verify DNS resolution**
```cmd
nslookup <file-server-hostname>
```

A failed ping does not conclusively establish that the host is unreachable because ICMP may be blocked.

For Windows file-sharing connectivity, an additional test is:
```powershell
Test-NetConnection <file-server-hostname> -Port 445
```

**Expected outcome:** Confirm that the workstation can communicate with the required network services.

#### Step 5: Restore Network Shares and Printers (3 minutes)

After correcting the IP configuration:
1. Open File Explorer and access the required network share using its approved UNC path, such as `\\fileserver\sharedfolder`.
2. Verify that mapped network drives reconnect successfully.
3. Check that the required network printers are available.
4. Confirm that printer IP addresses and ports are correctly configured.
5. Print a test page.
6. Ask the employee to verify access to the required resources.

If the printer remains inaccessible, I would investigate its network configuration, print server connectivity, and spooler status.

#### Step 6: Validate and Close the Incident

I would confirm that:
- Windows no longer displays an IP conflict warning.
- The workstation has a valid, unique IP address.
- Network shares are accessible.
- Network printers work correctly.
- Other devices are not affected by the corrective action.
- The user confirms that normal functionality has been restored.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Duplicate static IP address | Identify devices configured with the same address |
| DHCP scope misconfiguration | Review DHCP scope, exclusions, and reservations |
| DHCP lease or server issue | Check DHCP lease records and server logs |
| Router reboot configuration issue | Review router and DHCP service configuration |
| Incorrect network settings | Verify subnet mask, gateway, and DNS |
| Printer or file server address conflict | Verify server and printer IP assignments |

**Root Cause Status:** Pending confirmation. The router reboot may have triggered or exposed the issue, but it does not independently prove that the router caused the duplicate address.

---

### 4. Resolution and Validation

The corrective action depends on the confirmed cause.

For example, if a duplicate static IP is identified, the network administrator should correct the addressing conflict. If DHCP is assigning conflicting addresses, the DHCP configuration must be investigated and corrected before renewing affected clients.

After remediation, verify that the IP conflict warning has disappeared and all affected resources are accessible.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Employee lost access to network shares and network printers after a router reboot. Windows displayed an IP Address Conflict warning.

**Category:** Networking / TCP/IP / DHCP.

**Business Impact:** Employee unable to access shared files and network printing services.

**Initial Checks:** Reviewed network connectivity, IP configuration, DHCP status, and affected resources.

**Troubleshooting Performed:** Document the IP configuration checks, DHCP lease investigation, duplicate-address findings, and corrective actions performed.

**Root Cause:** Pending confirmation of the duplicate IP address source.

**Resolution:** Record the DHCP or static IP configuration correction performed.

**Validation:** Confirm that the workstation has a unique IP address and the user can access network shares and print successfully.

**Status:** Open until the issue is resolved and validated.

---

### 6. Sample Interview Answer

First, I would classify this as a networking issue related to an IP address conflict.

I would ask the employee whether the issue started immediately after the router reboot and whether other users are experiencing similar problems.

Next, I would open Command Prompt and run `ipconfig /all` to check the workstation's IP address, default gateway, DNS configuration, and DHCP status.

If the workstation uses DHCP, I would attempt to renew the IP address using `ipconfig /release` and `ipconfig /renew`, provided the DHCP service is functioning correctly.

If the conflict continues, I would investigate DHCP leases and check whether another device has been assigned the same IP address. I would coordinate with the network team to correct any duplicate static addressing or DHCP configuration issues.

Once the IP conflict is resolved, I would verify connectivity to the file server and network printers. I would confirm that shared folders are accessible and perform a test print.

Finally, I would document the confirmed root cause, troubleshooting steps, and resolution in the incident ticket before closing it.

My priority would be to restore network access while preventing the IP conflict from affecting other devices.

#### Key Interview Takeaway

**An IP address conflict requires identifying and eliminating duplicate addressing.** Renewing the DHCP lease may restore connectivity, but the underlying conflict must also be corrected.

---

## Incident Case 4: VPN Disconnects Every 15 Minutes

### 1. Incident Summary

**User Issue:** A remote employee experiences frequent VPN disconnections approximately every 15 minutes while connected to the corporate Wi-Fi network.

**Objective:** Identify whether the VPN disconnections are caused by network instability, VPN client configuration, session timeout policies, authentication failures, or firewall restrictions, and restore stable VPN connectivity.

| Incident Field | Details |
|---|---|
| Primary Category | Networking |
| Subcategory | VPN / Remote Connectivity |
| Affected Service | Corporate VPN |
| Priority | P2 or P3, depending on business impact |
| Business Impact | Frequent interruptions to corporate applications and remote access |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Gather Initial Information (2 minutes)

I would ask the employee:
- Which VPN client are you using, such as Cisco Secure Client, GlobalProtect, or FortiClient?
- Does the VPN disconnect exactly every 15 minutes or at irregular intervals?
- Does the Wi-Fi connection also disconnect when the VPN drops?
- Are other employees experiencing similar issues?
- Does the issue occur on another approved network?
- Are any VPN error messages displayed?

**Purpose:** Determine whether the problem is caused by the local network, VPN client, or corporate VPN infrastructure.

A consistent 15-minute interval is particularly useful because it may indicate a configured session timeout, reauthentication problem, or network device idle timer.

#### Step 2: Verify Network Connectivity (3 minutes)

First, I would check whether the underlying internet connection remains stable when the VPN disconnects.

**A. Check IP configuration**
```cmd
ipconfig /all
```
Verify that the workstation has a valid IP address, default gateway, and DNS configuration.

**B. Test connectivity to the default gateway**
```cmd
ping -t <default-gateway-IP>
```

**C. Test general internet connectivity**
```cmd
ping -t 8.8.8.8
```
Stop continuous ping tests using `Ctrl + C`.

These tests can help identify packet loss or connectivity interruptions, although some networks block ICMP.

**Expected outcome:** Determine whether the underlying network connection drops at the same time as the VPN.

#### Step 3: Check VPN Client and Connection Logs (3 minutes)

I would review the VPN client's connection history and diagnostic logs.

**Actions:**
- Verify the installed VPN client version.
- Check whether the VPN client is running a company-approved version.
- Review logs around the disconnection time.
- Identify any session timeout, authentication, network timeout, or gateway errors.
- Check whether the VPN reconnects automatically.
- Compare the timing of the disconnections.

**Expected outcome:** Identify whether the VPN client is disconnecting because of a local issue or a server-side event.

#### Step 4: Investigate Session Timeout and Authentication Policies (3 minutes)

Since the disconnections occur approximately every 15 minutes, I would ask the VPN or network administration team to review:
- VPN session timeout configuration.
- Idle timeout settings.
- Authentication token validity.
- MFA or reauthentication requirements.
- VPN gateway logs.
- Firewall session timeout policies.
- Network Address Translation (NAT) timeout settings.

> **Important:** I would not disable MFA, bypass security controls, or increase VPN session limits without authorization.

**Expected outcome:** Determine whether an enforced policy or network timeout is causing the recurring disconnections.

#### Step 5: Check Wi-Fi and Power Management (3 minutes)

If the VPN client and gateway logs do not indicate a server-side problem, I would investigate local connectivity.

**A. Check Wi-Fi stability**
- Verify wireless signal strength.
- Check whether the laptop frequently switches access points.
- Review wireless adapter driver status.
- Check for packet loss or intermittent connectivity.

**B. Review power management**
In Device Manager:
1. Open **Network adapters**.
2. Select the wireless adapter.
3. Open **Properties**.
4. Review available power management settings.

If power-saving behavior is identified as the cause, I would apply the organization's approved configuration.

*Note: Not every Windows 11 wireless adapter exposes the same power management options.*

#### Step 6: Apply the Corrective Action

| Confirmed Issue | Recommended Resolution |
|---|---|
| Unstable Wi-Fi | Restore stable wireless connectivity |
| Outdated VPN client | Update to the approved VPN client version |
| VPN idle timeout | Review and correct timeout configuration through authorized change management |
| Authentication failure | Investigate and resolve the identity or reauthentication issue |
| Firewall or NAT timeout | Coordinate with the network team to correct the relevant session handling |
| Wireless driver issue | Install an approved driver update |
| VPN gateway issue | Escalate to the VPN infrastructure team |

#### Step 7: Validate the Resolution

After remediation:
1. Reconnect to the corporate VPN.
2. Verify access to required corporate applications.
3. Monitor the VPN connection for at least 30 to 45 minutes, covering multiple previous failure intervals.
4. Confirm that no unexpected disconnections occur.
5. Review VPN logs for recurring errors.
6. Obtain user confirmation.

---

### 3. Root Cause Analysis

| Possible Root Cause | Investigation |
|---|---|
| VPN session timeout | Review gateway session policies |
| Authentication token expiration | Review identity and authentication logs |
| Wi-Fi instability | Monitor signal strength and packet loss |
| Firewall or NAT timeout | Review session logs and timeout settings |
| VPN client issue | Check client logs and software version |
| Network adapter driver issue | Review driver version and event logs |
| VPN gateway issue | Compare logs and reports from other users |

**Root Cause Status:** Pending confirmation.

---

### 4. ITSM Ticket Resolution Notes

**Incident Summary:** Remote employee experiences recurring VPN disconnections approximately every 15 minutes while connected to the corporate Wi-Fi network.

**Category:** Networking / VPN Connectivity.

**Business Impact:** Frequent interruptions to corporate applications and remote access.

**Initial Checks:** Reviewed Wi-Fi connectivity, VPN client configuration, connection logs, and disconnection intervals.

**Troubleshooting Performed:** Document the connectivity tests, VPN log findings, authentication checks, and corrective actions performed.

**Root Cause:** Pending confirmation through VPN client and gateway diagnostics.

**Resolution:** Record the corrective action taken to restore stable VPN connectivity.

**Validation:** Verify continuous VPN connectivity for at least 30 to 45 minutes and confirm access to corporate applications.

**Status:** Open until stable connectivity is confirmed.

---

### 5. Sample Interview Answer

First, I would classify this as a networking issue related to VPN connectivity.

I would ask the employee whether the VPN disconnects at exactly 15-minute intervals and whether the Wi-Fi connection remains stable when the VPN drops.

Next, I would check the IP configuration using `ipconfig /all` and monitor network connectivity using ping tests to determine whether there is packet loss or an underlying network interruption.

If the internet connection remains stable, I would review the VPN client logs for session timeout, authentication, or gateway errors.

Since the disconnection occurs every 15 minutes, I would investigate VPN session timeout policies, MFA reauthentication, and firewall or NAT timeout settings with the network team.

I would also check the VPN client version, wireless adapter drivers, and power management settings.

Once the cause is identified, I would apply the approved corrective action and monitor the VPN connection for at least 30 to 45 minutes.

Finally, I would confirm that corporate applications are accessible and document the root cause, corrective action, and validation results in the incident ticket.

#### Key Interview Takeaway

**VPN disconnections occurring at regular intervals often suggest a timer-related or reauthentication issue.** Verify that the underlying network remains stable before investigating VPN session policies and gateway logs.

---

## Incident Case 5: Unable to Connect to Corporate Wi-Fi After Returning From Leave

### 1. Incident Summary

**User Issue:** A user cannot connect to the corporate Wi-Fi after returning from leave. Windows displays "Unable to connect to this network."

**Category:** Networking / Wireless Connectivity / Authentication

**Priority:** P3, or P2 if the employee cannot work and has no approved alternative connection.

**Objective:** Restore access to the corporate wireless network while maintaining organizational authentication and security requirements.

| Incident Field | Details |
|---|---|
| Primary Category | Networking |
| Subcategory | Corporate Wi-Fi / Authentication |
| Affected Device | Corporate Laptop |
| Priority | P3, or P2 if business-critical work is blocked |
| Business Impact | Employee cannot connect wirelessly to corporate network resources |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Gather Information (2 minutes)
- Determine how long the employee was on leave.
- Check whether their corporate Active Directory / Entra password expired while away.
- Verify whether other employees can connect to the same Wi-Fi access point.
- Check whether the device is corporate-managed, healthy, and compliant in Intune.
- Identify whether the wireless network uses WPA2/WPA3-Enterprise (802.1X), user certificates, or machine certificates.

#### Step 2: Check Basic Connectivity (2 minutes)
- Confirm that Wi-Fi is enabled and Airplane Mode is disabled.
- Verify that the correct corporate SSID is selected.
- Toggle the wireless adapter off and on.
- Check wireless interfaces and saved profiles using Command Prompt:
```cmd
netsh wlan show interfaces
netsh wlan show profiles
```

#### Step 3: Verify Authentication and Certificates (3 minutes)
- Check user account status in Active Directory or Microsoft Entra ID.
- Check whether user or computer certificates have expired (open `certmgr.msc` and `certlm.msc`).
- Check whether the device meets compliance policies required by Network Access Control (NAC).
- Review RADIUS / NPS authentication event logs for reject codes (e.g., Code 16 - authentication failure).
- If permitted by policy, remove and re-add the Wi-Fi profile:
```cmd
netsh wlan delete profile name="Corporate-SSID"
```

#### Step 4: Test and Restore Connectivity (2 minutes)
- Reconnect to the corporate SSID with updated credentials or renewed certificate.
- Verify that the workstation receives valid IP configuration:
```cmd
ipconfig /all
```

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Expired user domain password | Check account status in Active Directory / Entra ID |
| Expired device 802.1X certificate | Check Certificate Manager (`certlm.msc` -> Personal) |
| Device marked non-compliant in Intune/NAC | Review Intune device compliance status |
| Corrupted cached Wi-Fi profile | Inspect `netsh wlan show profile` details |
| Wireless adapter driver out of date | Review Device Manager and update drivers |

---

### 4. Resolution and Validation
- Restore the affected credentials, renew the device certificate, or redeploy the approved Wi-Fi profile.
- Verify that the employee can connect to corporate Wi-Fi, obtain a corporate IP, and access internal resources.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Corporate Wi-Fi connection failure after employee returned from leave.

**Category:** Networking / Wireless Authentication.

**Troubleshooting Performed:** Checked wireless adapter status, saved Wi-Fi profile, account authentication, device compliance, and network configuration.

**Root Cause:** Pending authentication and connectivity diagnostics.

**Resolution:** Document the corrective action performed to restore corporate Wi-Fi access.

**Validation:** Confirm successful corporate Wi-Fi authentication and access to required network resources.

**Status:** Open until connectivity is restored and validated.

---

### 6. Sample Interview Answer
First, I would classify this as a networking issue related to corporate Wi-Fi authentication.
I would check whether the issue affects only one employee or multiple users. Since the employee recently returned from leave, I would investigate whether their password, device certificate, or network access permissions have expired.
Next, I would verify the Wi-Fi adapter status, corporate SSID, and saved wireless profile using `netsh wlan`. I would also review authentication logs and device compliance in Intune.
After identifying the cause, I would restore the approved network configuration or coordinate with the identity and network teams.
Finally, I would verify that the employee can connect to corporate Wi-Fi and access required applications before documenting and closing the incident.

#### Key Interview Takeaway
**Returning from leave is a prime indicator for expired passwords, lapsed device certificates, or non-compliant device states in 802.1X enterprise wireless networks.**

---

## Incident Case 6: Intermittent DNS Server Not Responding Errors

### 1. Incident Summary

**User Issue:** A user intermittently receives "DNS Server Not Responding" errors when accessing internal intranet applications.

**Category:** Networking / DNS / Internal Name Resolution

**Priority:** P2 or P3, depending on the number of affected users.

**Objective:** Restore reliable DNS resolution for internal applications.

| Incident Field | Details |
|---|---|
| Primary Category | Networking |
| Subcategory | DNS / Internal Application Access |
| Affected Service | Internal Name Resolution |
| Priority | P2 or P3, depending on the number of affected users |
| Business Impact | Intermittent failures accessing internal intranet and enterprise tools |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Identify the Scope (2 minutes)
- Determine whether the issue affects one employee or multiple users across the subnet.
- Identify which specific internal applications are failing.
- Check whether the issue occurs over Wi-Fi, wired Ethernet, or VPN.
- Record the exact hostname and failure timestamps.

#### Step 2: Verify DNS Configuration (2 minutes)
Run in Command Prompt:
```cmd
ipconfig /all
```
Check the Primary and Secondary DNS servers assigned to the active adapter. Verify that both point to corporate internal DNS servers rather than public resolvers.

#### Step 3: Test DNS Resolution (3 minutes)
Perform name resolution queries against default and specific DNS servers:
```cmd
nslookup intranet.company.com
```
Query each corporate DNS server directly:
```cmd
nslookup intranet.company.com <Primary-DNS-IP>
nslookup intranet.company.com <Secondary-DNS-IP>
```
Compare responses to see if one server fails or times out.

#### Step 4: Check DNS Client Cache (2 minutes)
If stale or corrupted records are suspected on the local PC, clear the resolver cache:
```cmd
ipconfig /flushdns
```
Retest application access in an incognito/InPrivate browser window.

#### Step 5: Investigate DNS Infrastructure (3 minutes)
If multiple users are affected or queries to a specific DNS server fail:
- Check DNS server reachability and DNS service status (`named` or Microsoft DNS Server).
- Review DNS server event logs for replication or forwarding errors.
- Verify conditional forwarders and zone delegation.
- Investigate network latency and packet loss between the client subnet and DNS servers.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Secondary DNS server offline or misconfigured | Query primary and secondary DNS servers independently |
| Stale local DNS resolver cache | Clear cache with `ipconfig /flushdns` and test |
| Incorrect DNS servers assigned via DHCP | Verify DHCP scope options 006 (DNS Servers) |
| Intermittent network packet loss to DNS servers | Run continuous ping against DNS server IP addresses |
| DNS forwarder timeout on the DNS server | Review DNS server forwarding configuration and upstream logs |

---

### 4. Resolution and Validation
- Correct the confirmed DNS server configuration, restart the DNS service, or update DHCP option 006.
- Perform repeated `nslookup` queries to verify 100% resolution success.
- Confirm internal intranet applications load consistently without DNS error prompts.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Intermittent DNS Server Not Responding errors while accessing internal intranet applications.

**Category:** Networking / DNS.

**Troubleshooting Performed:** Reviewed DNS configuration, tested name resolution, checked DNS cache, and investigated DNS server connectivity.

**Root Cause:** Pending DNS and network diagnostics.

**Resolution:** Record the confirmed DNS configuration or infrastructure correction.

**Validation:** Verify consistent internal hostname resolution and application access.

**Status:** Open until stable connectivity is confirmed.

---

### 6. Sample Interview Answer
First, I would classify this as a networking issue related to DNS resolution.
I would check whether the issue affects one employee or multiple users and identify the affected internal applications.
Next, I would run `ipconfig /all` to verify the configured DNS servers and use `nslookup` to test the internal hostnames against each configured DNS server individually.
If the issue appears to involve stale cached records, I would flush the DNS cache and test again.
If the problem persists, I would investigate DNS server availability, forwarding configuration, and network connectivity between the client and DNS infrastructure.
Finally, I would verify that internal applications load consistently and document the root cause and resolution.

#### Key Interview Takeaway
**Always test primary and secondary DNS servers individually with `nslookup <hostname> <server-IP>` to catch silent single-server failures.**

---

## Incident Case 7: High Latency and Packet Loss at Remote Branch Office

### 1. Incident Summary

**User Issue:** Employees at a remote branch office experience high latency and packet loss when accessing cloud applications.

**Category:** Networking / WAN / Network Performance

**Priority:** P2, potentially P1 if critical branch operations are halted.

**Objective:** Identify the source of network degradation, isolate local vs. WAN/ISP bottlenecks, and restore reliable access to cloud services.

| Incident Field | Details |
|---|---|
| Primary Category | Networking |
| Subcategory | Latency / Packet Loss / WAN |
| Affected Location | Remote Branch Office |
| Priority | P2 (or P1 depending on business operations) |
| Business Impact | Branch employees experience severe lag, timeouts, and dropped VoIP/cloud calls |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Determine the Scope (2 minutes)
- Identify how many employees are affected (entire branch vs. specific department).
- Check whether all cloud applications (M365, Salesforce, ERP) are slow or only one.
- Determine whether the issue occurs on Wi-Fi, Ethernet, or both.
- Identify the exact time the performance degradation began.

#### Step 2: Verify Local Network Configuration (2 minutes)
On a sample branch workstation, run:
```cmd
ipconfig /all
```
Verify IP addressing, local default gateway, and DNS configuration.

#### Step 3: Test Latency and Packet Loss (3 minutes)
Test local gateway response:
```cmd
ping -n 50 <default-gateway-IP>
```
Test corporate WAN edge router or approved external destination:
```cmd
ping -n 50 8.8.8.8
```
Compare average latency and packet loss percentages.
- **High latency to local gateway:** Local switch, cabling, Wi-Fi interference, or local loop issue.
- **Normal to local gateway, high latency to WAN/Internet:** WAN link saturation or ISP degradation.

#### Step 4: Trace the Network Path (3 minutes)
Run trace route to pinpoint where latency spikes occur:
```cmd
tracert <approved-destination>
```
Where permitted, run `pathping` for statistical hop-by-hop analysis:
```cmd
pathping <approved-destination>
```

#### Step 5: Investigate Branch Network Infrastructure (4 minutes)
Check the branch router/firewall dashboard:
- WAN circuit bandwidth utilization (is the link at 100% saturation?).
- Router and switch interface error counters (CRC errors, dropped packets).
- Firewall CPU and memory utilization.
- VPN or SD-WAN tunnel health and jitter metrics.
- ISP circuit status and known outage advisories.
- Quality of Service (QoS) queue configuration.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| WAN circuit bandwidth saturation (e.g., large backup or download) | Check NetFlow / bandwidth monitoring on branch router |
| ISP circuit degradation or fiber cut | Review ISP SLA metrics and contact carrier support |
| Interface physical errors (bad cable, failing SFP) | Inspect interface CRC and packet drop counters |
| SD-WAN tunnel degradation / packet drop | Review SD-WAN controller path quality stats |
| Local switch loop or broadcast storm | Check switch CPU utilization and spanning tree logs |

---

### 4. Resolution and Validation
- Apply rate limiting or QoS prioritization to non-critical traffic during peak hours.
- If ISP circuit issues are confirmed, escalate to the telecommunications carrier with trace route and packet loss logs.
- Re-run 50-packet ping tests to verify latency and packet loss have returned to normal baseline.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** High latency and packet loss affecting cloud applications at a remote branch office.

**Category:** Networking / WAN Performance.

**Troubleshooting Performed:** Reviewed affected users, latency measurements, packet loss, WAN utilization, and network device health.

**Root Cause:** Pending WAN and network diagnostics.

**Resolution:** Document the network configuration, circuit, or infrastructure correction performed.

**Validation:** Confirm improved network performance and cloud application access.

**Status:** Open until performance is restored and validated.

---

### 6. Sample Interview Answer
First, I would classify this as a networking performance issue.
I would identify whether the problem affects the entire branch or specific employees and applications.
Next, I would check IP configuration and use `ping`, `tracert`, and `pathping` to investigate latency and packet loss hop by hop.
I would also review router interfaces, WAN utilization, firewall performance, and VPN or SD-WAN connectivity.
If the issue is related to the ISP or WAN circuit, I would escalate it to the network team or service provider with diagnostic evidence.
After the corrective action, I would compare network performance measurements and confirm that employees can access cloud applications normally.

#### Key Interview Takeaway
**Systematically isolate local network performance from WAN circuit performance using hop-by-hop latency and bandwidth monitoring.**

---

## Incident Case 8: Ethernet Network Printer Shows Offline for All Accounting Users

### 1. Incident Summary

**User Issue:** A network printer connected through Ethernet repeatedly displays "Offline" for all employees in the accounting department.

**Category:** Networking / Network Printing

**Priority:** P2 or P3, depending on business impact.

**Objective:** Restore printer availability and identify whether the problem involves network connectivity, the printer, or the print server.

| Incident Field | Details |
|---|---|
| Primary Category | Networking |
| Subcategory | Network Printer / Print Server |
| Affected Device | Network Printer / Print Server |
| Priority | P2 or P3, depending on business impact |
| Business Impact | Entire accounting team unable to print invoices or financial checks |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Identify the Scope (1 minute)
- Confirm whether all accounting users are affected.
- Check whether other departmental printers are functioning normally.
- Determine whether the printer is mapped through a centralized print server or installed as a direct IP printer.
- Check whether the physical printer display shows an error (paper jam, low toner, sleep mode).

#### Step 2: Check Physical and Layer 1/2 Connectivity (2 minutes)
- Verify that the printer is powered on and not in an unrecoverable sleep state.
- Inspect the Ethernet cable, RJ-45 link lights, and switch port status.
- Print a network configuration page directly from the printer menu to verify its current IP address, subnet mask, and MAC address.

#### Step 3: Test Network Connectivity (2 minutes)
From the print server or a workstation, test basic ICMP reachability:
```cmd
ping <printer-IP>
```
Test the standard raw printing port (TCP 9100) or LPR (port 515):
```powershell
Test-NetConnection <printer-IP> -Port 9100
```

#### Step 4: Check Print Server Configuration (3 minutes)
- On the print server, open `printmanagement.msc`.
- Check the print queue status and ensure "Use Printer Offline" is not checked.
- Review the configured printer port (Standard TCP/IP Port) and verify the IP address matches the configuration sheet.
- Inspect the Print Spooler service status on the server.
- Check for corrupted print jobs stuck in the queue blocking other jobs.

#### Step 5: Restore Printing (2 minutes)
- If the printer's DHCP lease expired and received a new IP, update the printer port on the server or re-establish a DHCP reservation.
- Clear any corrupt print jobs from `C:\Windows\System32\spool\PRINTERS` after stopping the Print Spooler service, then restart the service.
- Bring the printer online in the management console.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Printer IP address changed via DHCP | Compare printer configuration page IP with print server port IP |
| Physical Ethernet disconnection or bad switch port | Check link lights on printer NIC and switch port |
| Print Spooler service stalled on print server | Check service status and event logs on print server |
| Corrupt print job blocking queue | Inspect print queue for error jobs with 0 bytes |
| Subnet routing or VLAN restriction | Verify workstation/server VLAN routing to printer VLAN |

---

### 4. Resolution and Validation
- Print a test page from the print server.
- Print test documents from multiple accounting workstations.
- Verify that the printer status remains "Ready / Online" across all client devices.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Ethernet-connected network printer repeatedly appears offline for all accounting users.

**Category:** Networking / Network Printing.

**Troubleshooting Performed:** Checked printer power, Ethernet connectivity, IP address, print-server configuration, and print queue status.

**Root Cause:** Pending printer and network diagnostics.

**Resolution:** Document the confirmed printer, network, or print-server correction.

**Validation:** Confirm successful test printing from multiple affected workstations.

**Status:** Open until stable printing functionality is restored.

---

### 6. Sample Interview Answer
First, I would classify this as a network printing issue.
Since all accounting users are affected, I would investigate the shared printer and network infrastructure before troubleshooting individual workstations.
I would check the printer's power, Ethernet connection, link lights, and print a configuration sheet to verify its IP address.
Next, I would test network reachability using `ping` and `Test-NetConnection` on port 9100.
Then I would review the print server, verify that the printer port IP matches the physical printer, and check for stuck spooler jobs.
If the printer's IP address changed due to an unreserved DHCP lease, I would work with the network team to set a static DHCP reservation and update the port.
Finally, I would send test prints from multiple workstations and confirm the printer stays online.

#### Key Interview Takeaway
**When an entire department cannot access a network printer, always isolate the shared print server and printer network connection before touching individual client PCs.**

---

## Incident Case 9: Static IP Address Resets to DHCP After Reboot

### 1. Incident Summary

**User Issue:** A workstation's manually configured static IP address changes back to DHCP after every restart.

**Category:** Networking / TCP/IP / Network Configuration

**Priority:** P2 or P3, depending on business impact.

**Objective:** Identify why the static IP configuration is not being retained and restore the approved network settings.

| Incident Field | Details |
|---|---|
| Primary Category | Networking |
| Subcategory | Static IP / DHCP Configuration |
| Affected Device | Windows Workstation |
| Priority | P2 or P3, depending on business impact |
| Business Impact | IP changes intermittently disrupt network share access and static firewall rules |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Gather Information (2 minutes)
- Confirm whether the device is domain-joined or managed through Microsoft Intune / SCCM.
- Identify who configured the static IP and why it was required.
- Determine whether the issue started after a Group Policy update, endpoint management script, or OS upgrade.
- Check whether the static IP address is approved and reserved in DHCP.

#### Step 2: Review Network Configuration (2 minutes)
Run in Command Prompt:
```cmd
ipconfig /all
```
Check DHCP status and current IP settings.
Inspect adapter configurations using PowerShell:
```powershell
Get-NetIPInterface
Get-NetIPAddress -AddressFamily IPv4
```

#### Step 3: Check Configuration Persistence (3 minutes)
- Verify that the static IP is configured on the physical network adapter rather than a virtual or temporary adapter.
- Check whether multiple network adapters or switching profiles are involved.
- Review whether the configuration is overwritten during system startup.
- Inspect Task Scheduler, startup scripts, and third-party network management utilities.

#### Step 4: Review Management Policies (3 minutes)
Investigate:
- Group Policy Objects (GPOs) applying network configuration scripts.
- Microsoft Intune device configuration profiles (Network or Wi-Fi settings).
- Endpoint management agent scripts enforcing DHCP.
- Third-party network adapter software or OEM connection utilities (e.g., Intel Killer Control Center, HP Network Optimizer).
- Network adapter driver corruption or power-saving resets.

#### Step 5: Apply Corrective Action
- If static configuration is approved, modify the responsible policy or script to prevent overwriting the adapter settings, or configure a DHCP reservation instead.
- If corporate standards require DHCP, create an official DHCP reservation on the DHCP server mapped to the workstation's MAC address.
> **Important:** Do not repeatedly reapply the static IP manually without identifying what is overwriting it.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Centralized GPO or Intune policy enforcing DHCP | Review applied GPOs (`gpresult /h gpreport.html`) and Intune profiles |
| Startup script resetting adapter configuration | Inspect Task Scheduler and startup batch files |
| OEM network management software overriding settings | Check running background services and OEM tray applications |
| Corrupted network adapter driver resetting on sleep/boot | Reinstall manufacturer-certified network adapter driver |
| Unapproved static IP conflicting with corporate DHCP policy | Migrate workstation to an approved DHCP reservation |

---

### 4. Resolution and Validation
- Restart the workstation and verify that the approved IP configuration persists.
- Confirm persistent network connectivity to required corporate shares, servers, and gateways.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Workstation static IP configuration reverts to DHCP after each reboot.

**Category:** Networking / TCP/IP Configuration.

**Troubleshooting Performed:** Reviewed IP settings, adapter configuration, startup scripts, and endpoint management policies.

**Root Cause:** Pending configuration diagnostics.

**Resolution:** Document the policy or configuration correction performed.

**Validation:** Confirm that the approved static IP persists after reboot and network connectivity works.

**Status:** Open until configuration persistence is verified.

---

### 6. Sample Interview Answer
First, I would classify this as a networking configuration issue.
I would verify the current IP configuration using `ipconfig /all` and check whether the static address was applied to the correct adapter.
Since the configuration resets after every reboot, I would investigate Group Policy, Intune configuration, startup scripts, and network management tools.
I would also confirm that the static IP address is approved and does not conflict with DHCP assignments. In most corporate environments, a DHCP reservation is preferred over a manual static IP.
Once I identify the setting or policy that is overwriting the configuration, I would coordinate the appropriate correction.
Finally, I would restart the workstation, verify that the approved IP remains configured, and document the resolution.

#### Key Interview Takeaway
**A configuration that reverts after every reboot is almost always governed by a startup script, endpoint management profile, or network policy rather than a hardware fault.**

---

## Incident Case 10: VPN Connects but Internal Servers Are Inaccessible by Hostname

### 1. Incident Summary

**User Issue:** The VPN client connects successfully, but the employee cannot ping or access internal network servers using their hostnames.

**Category:** Networking / VPN / DNS / Routing

**Priority:** P2 or P3, depending on business impact.

**Objective:** Determine whether the issue involves internal DNS resolution, VPN routing, firewall restrictions, or access permissions, and restore access.

| Incident Field | Details |
|---|---|
| Primary Category | Networking |
| Subcategory | VPN / DNS / Internal Routing |
| Affected Service | Remote Server Access via VPN |
| Priority | P2 or P3, depending on business impact |
| Business Impact | Employee unable to access internal intranet, database, or file servers by hostname |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Verify VPN Connectivity (2 minutes)
- Confirm that the VPN client reports an active, established tunnel.
- Check whether the correct corporate VPN profile is selected.
- Verify that the client received an appropriate internal VPN IP address.
- Check whether other VPN users can access the same servers.

#### Step 2: Check Network Configuration (2 minutes)
Open Command Prompt and inspect VPN adapter details:
```cmd
ipconfig /all
```
Review the VPN virtual adapter's assigned IP address, subnet mask, and DNS server configuration.

#### Step 3: Test DNS Resolution (2 minutes)
Attempt to resolve the internal server hostname:
```cmd
nslookup server.company.com
```
Check whether the query is answered by the internal corporate DNS server or redirected to public DNS.

#### Step 4: Test Connectivity Using the IP Address (3 minutes)
Test raw IP connectivity:
```cmd
ping <server-IP>
```
If the server uses Windows file sharing (SMB), test port 445:
```powershell
Test-NetConnection <server-IP> -Port 445
```

**Interpretation:**
- **IP access works but hostname access fails:** Problem is isolated to internal DNS resolution or DNS search suffixes.
- **Both IP and hostname access fail:** Investigate VPN routing tables, split tunneling, firewall rules, or server availability.
- **DNS resolves correctly but application access fails:** Investigate specific application port, service status, or permissions.

#### Step 5: Verify VPN Routing (2 minutes)
Inspect the client's routing table to verify corporate subnets route through the VPN adapter:
```cmd
route print
```

#### Step 6: Investigate VPN Policies (3 minutes)
Review:
- Split-tunnel configuration and pushed routes.
- Internal DNS server assignments and DNS search suffixes.
- Name Resolution Policy Table (NRPT) rules.
- VPN gateway access control lists (ACLs).
- Firewall restrictions and server-side subnet policies.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Missing DNS suffix or server assignment | Inspect `ipconfig /all` for corporate DNS search list |
| Split-tunnel routing missing destination subnet | Review `route print` for routes targeting corporate subnets |
| Public DNS prioritized over corporate DNS | Check adapter metric and NRPT configuration |
| Perimeter/internal firewall blocking traffic | Review firewall logs for dropped packets |
| Internal server service offline | Test application port directly via IP |

---

### 4. Resolution and Validation
Correct the confirmed DNS, routing, or policy configuration:
- Push the correct DNS search suffixes and internal DNS servers via the VPN profile.
- Add missing internal network subnets to the VPN gateway split-tunnel list.
- Verify that the employee can resolve internal hostnames and access corporate applications seamlessly.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** VPN connection succeeds, but internal servers cannot be accessed using hostnames.

**Category:** Networking / VPN / DNS.

**Troubleshooting Performed:** Reviewed VPN adapter settings, DNS resolution, IP connectivity, routing table, and network access policies.

**Root Cause:** Pending VPN and DNS diagnostics.

**Resolution:** Document the confirmed DNS, routing, or access configuration correction.

**Validation:** Confirm successful hostname resolution and access to authorized internal servers.

**Status:** Open until internal resource access is restored.

---

### 6. Sample Interview Answer
First, I would classify this as a networking issue involving VPN connectivity and internal DNS resolution.
Since the VPN connects successfully, I would check whether the user can access the internal server using its IP address.
Next, I would run `ipconfig /all` to verify DNS settings and `nslookup` to test hostname resolution.
If the server is accessible by IP but not by hostname, I would investigate internal DNS configuration, DNS suffixes, and adapter metrics.
If both fail, I would review VPN routing, split-tunnel configuration, firewall rules, and server availability.
After applying the appropriate correction, I would verify that the user can access the internal server using its hostname.
Finally, I would document the root cause and resolution in the incident ticket.

#### Key Interview Takeaway
**A successful VPN connection establishes the tunnel, but name resolution, split-tunnel routes, and firewall rules must all function together for internal hostnames to be reachable.**

---

## Incident Case 11: SSH Connection Timed Out

### 1. Incident Summary

**User Issue:** A user cannot establish an SSH connection to a remote server and receives "Network error: Connection timed out."

**Category:** Networking / SSH / Remote Server Connectivity

**Priority:** P2 or P3, depending on business impact.

**Objective:** Identify whether the timeout is caused by network reachability, firewall restrictions, SSH service availability, or server configuration.

| Incident Field | Details |
|---|---|
| Primary Category | Networking |
| Subcategory | SSH / TCP Port 22 / Firewall |
| Affected Service | Remote Server SSH Access |
| Priority | P2 or P3, depending on business impact |
| Business Impact | User unable to perform remote server administration |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Gather Information (2 minutes)
I would ask the user:
- What is the remote server's hostname or IP address?
- What SSH port is being used (standard port 22 or custom)?
- Does the connection require an active VPN connection?
- Are other authorized users able to connect to the server?
- When did the connection timeout issue start?

#### Step 2: Verify Network Configuration (2 minutes)
Open Command Prompt and verify local network parameters:
```cmd
ipconfig /all
```
Check whether the workstation has a valid IP address, subnet mask, default gateway, and DNS servers.

#### Step 3: Test Hostname Resolution (2 minutes)
Verify that DNS resolves the server hostname:
```cmd
nslookup <server-hostname>
```

#### Step 4: Test SSH Port Connectivity (2 minutes)
From a Windows client using PowerShell, test TCP port 22 (or the custom approved SSH port):
```powershell
Test-NetConnection <server-IP> -Port 22
```

#### Step 5: Review Network Path (3 minutes)
Trace the routing path to determine where packets are being dropped:
```cmd
tracert <server-IP>
```
Investigate VPN tunnel status, routing tables, and perimeter firewall restrictions.

#### Step 6: Check Server-Side SSH Availability (3 minutes)
With authorized server access or coordination with the server team, verify whether the SSH daemon is running.
On a Linux server using systemd:
```bash
sudo systemctl status sshd
```
Review:
- SSH daemon active status and listening port.
- Server local firewall rules (`ufw status`, `iptables -L`, or `firewalld`).
- Network Security Group (NSG) / cloud firewall rules.
- Server availability and system load.
- SSH authentication and connection logs (`/var/log/auth.log` or `journalctl -u sshd`).

#### Step 7: Apply Corrective Action
Correct the confirmed network, firewall, or SSH service issue through approved change procedures.
> **Security precaution:** Do not disable firewalls or broaden SSH access rules unnecessarily without approval.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Perimeter or cloud firewall restriction | Review firewall logs and security group rules |
| Incorrect SSH destination port | Verify server listening port in `sshd_config` |
| Server offline or unreachable | Check server power, virtualization host, or ping reachability |
| VPN routing / split-tunnel failure | Verify VPN route table and subnets |
| Stopped or crashed SSH daemon | Inspect server service status via console |

*Note: A connection timeout generally points toward a reachability, routing, or firewall drop rather than an authentication failure.*

---

### 4. Resolution and Validation
Verify that the user can establish an SSH session using authorized credentials:
- Confirm that the SSH session opens without delay.
- Verify connection stability while executing permitted administrative tasks.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** SSH connection to remote server fails with "Network error: Connection timed out."

**Category:** Networking / SSH / Remote Connectivity.

**Troubleshooting Performed:** Reviewed DNS resolution, network reachability, TCP port 22 connectivity, VPN routing, firewall policies, and SSH daemon availability.

**Root Cause:** Pending network and server diagnostics.

**Resolution:** Document the confirmed network, firewall, or SSH service correction.

**Validation:** Confirm successful authorized SSH connection to the remote server.

**Status:** Open until remote access is restored and validated.

---

### 6. Sample Interview Answer
First, I would classify this as a networking issue related to SSH connectivity.
I would confirm the server hostname, IP address, SSH port, and whether VPN access is required.
Next, I would test DNS resolution and use `Test-NetConnection` to check whether TCP port 22 is reachable.
If the port is unreachable, I would investigate routing, firewall rules, VPN connectivity, and server availability.
If the network path is working, I would coordinate with the server team to check whether the SSH service is running and listening on the expected port.
Once the issue is resolved, I would verify that the employee can establish an authorized SSH connection.
Finally, I would document the root cause and resolution in the incident ticket.

#### Key Interview Takeaway
**For an SSH timeout, investigate network reachability, routing, and TCP port availability before focusing on credentials or authentication.**
