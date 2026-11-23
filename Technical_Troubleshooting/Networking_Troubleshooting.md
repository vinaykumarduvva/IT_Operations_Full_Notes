# Networking Incident Scenarios & Troubleshooting Guide

Follows the [Troubleshooting Documentation Standard](../Troubleshooting_Standards.md).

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
