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