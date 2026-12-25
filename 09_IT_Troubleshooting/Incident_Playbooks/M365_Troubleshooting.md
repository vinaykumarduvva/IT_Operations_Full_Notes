# M365 Incident Scenarios & Troubleshooting Guide

Follows the [Troubleshooting Documentation Standard](../../Troubleshooting_Standards.md).

---

## Incident Case 1: Outlook Repeated Password Prompts and Modern Authentication Loop

### 1. Incident Summary

**User Issue:** An employee reports that Microsoft Outlook on their Windows laptop continuously prompts for their password or displays a repeating "Need Password" / sign-in pop-up loop. The user enters their credentials, but the prompt reappears within seconds, and Outlook shows "Disconnected" or "Need Password" in the status bar.

**Objective:** Isolate whether the issue is related to account status, multi-factor authentication (MFA), cached credentials, modern authentication tokens, or client corruption, and restore email service quickly.

| Incident Field | Details |
|---|---|
| Incident Type | Microsoft 365 / Identity & Mail Client Access |
| Category | Outlook / Modern Authentication / Exchange Online |
| Affected Device / App | Corporate Windows Laptop / Microsoft 365 Apps for Enterprise (Outlook) |
| Initial Priority | P3 (Medium) — Can become P2 if user is an executive or VIP |
| User Impact | Unable to send or receive emails via the desktop client |
| Initial Status | Open |
| Target Resolution | 10–15 minutes |

---

### 2. Troubleshooting Procedure

#### Step 1: Isolate Account vs. Client using Outlook on the Web (2 minutes)

The first step in any M365 desktop client issue is determining whether the problem lies with the user's account/tenant or the local Windows application.

1. Ask the user to open a private browser window (e.g., Microsoft Edge InPrivate) and navigate to `https://outlook.office.com`.
2. Have the user sign in with their corporate email and password, completing the Microsoft Authenticator / MFA prompt.
3. Observe the outcome:
   - **User can sign in and send/receive emails in OWA:** The account is active, the password is correct, and the mailbox is healthy. The issue is isolated to the local device, cached credentials, or the Outlook desktop client.
   - **Sign-in fails in OWA:** The issue is account-level (e.g., expired password, account locked out in Entra ID / Active Directory, Conditional Access policy blocking access, or MFA device desynchronization). Escalate or resolve at the identity layer first.

**Expected outcome:** Immediately isolate whether troubleshooting should focus on the desktop client or user identity.

#### Step 2: Check Account Status and Multi-Factor Authentication (2 minutes)

If OWA works, perform quick administrative and account-level verification:

1. Check whether the user recently changed their domain or Microsoft 365 password. If changed on another device, cached credentials on the laptop may be sending stale authentication attempts.
2. Verify if the user receives an Authenticator push notification or if the prompt fails before triggering MFA.
3. Check the Microsoft Entra admin center (`entra.microsoft.com`) sign-in logs for the user to see if Conditional Access policies are flagging the device as non-compliant or requiring a compliant/hybrid Azure AD joined device.

#### Step 3: Clear Stale Windows Credentials and Modern Auth Tokens (3 minutes)

The most common cause of repeated Outlook password prompts is corrupted or outdated identity tokens stored in Windows Credential Manager or the Office identity broker.

1. Close all Microsoft 365 applications (Outlook, Teams, Word, Excel, OneDrive).
2. Open **Control Panel → User Accounts → Credential Manager → Windows Credentials**.
3. Under **Generic Credentials**, look for entries related to:
   - `MicrosoftOffice16_Data:ADAL:...`
   - `MicrosoftOffice16_Data:SSO_...`
   - `MS.Outlook:...`
   - Any credentials matching the user's corporate email address.
4. Select the stale entries and click **Remove**.
5. Check Windows Settings:
   - Go to **Windows Settings → Accounts → Access work or school**.
   - Verify if the work account is connected. If the connection shows an error or "Fix now", select it and complete authentication.

**Safety precaution:** Removing generic Office credentials only clears local cached authentication tokens; it does not delete user data, emails, or personal passwords.

#### Step 4: Test Outlook in Safe Mode and Check Add-ins (2 minutes)

Third-party add-ins or antivirus integration can intercept authentication dialogs and cause loops.

1. Press `Windows Key + R` to open the Run dialog.
2. Run:
   ```cmd
   outlook.exe /safe
   ```
3. If prompted, select the default Outlook profile and click **OK**.
4. If Outlook opens and connects without prompting in Safe Mode:
   - Navigate to **File → Options → Add-ins**.
   - In the **Manage** drop-down at the bottom, select **COM Add-ins** and click **Go...**.
   - Disable non-Microsoft third-party add-ins (e.g., anti-spam, CRM plugins, PDF utilities) one by one to identify the interfering component.

#### Step 5: Verify Exchange Connection Status and Profile (3 minutes)

If the prompt persists in normal and safe modes:

1. Hold `Ctrl` and right-click the Outlook icon in the Windows notification area (system tray).
2. Select **Connection Status**:
   - Check if the protocol shows `HTTP` or `RPC/HTTP` connecting to Exchange Online.
   - Check if authentication type is `Bearer*` (Modern Authentication).
3. If the profile itself is corrupted:
   - Close Outlook.
   - Open **Control Panel → Mail (Microsoft Outlook)**.
   - Click **Show Profiles → Add...** to create a fresh test profile named `Work_New`.
   - Configure the user's M365 account using modern authentication and set "Prompt for a profile to be used".
   - Launch Outlook with the new profile.

---

### 3. Root Cause Analysis

In modern Microsoft 365 environments, authentication relies on OAuth 2.0 / Modern Authentication (ADAL/MSAL) and the Windows Web Account Manager (WAM). Common root causes include:

| Root Cause | Evidence / Diagnostic Indicator |
|---|---|
| Stale Windows Credentials | Password was changed recently; Generic Credentials in Credential Manager contain old password hashes. |
| Corrupted WAM Identity Token | Identity tokens in `%LocalAppData%\Packages\Microsoft.AAD.BrokerPlugin_cw5n1h2txyewy` or token cache become invalidated. |
| Conditional Access Block | Entra ID sign-in logs show `Failure` with error code `53000` (Device not compliant) or `50076` (MFA requirement). |
| Conflicting Add-ins | Outlook connects cleanly in `outlook.exe /safe` but fails during normal launch. |
| Corrupted Outlook Mail Profile | Connection Status fails to reach Exchange Online endpoints or Autodiscover returns cached XML errors. |

---

### 4. Resolution and Validation

1. **Resolution:**
   - Cleared stale entries from Windows Credential Manager.
   - Reconnected the work account under Windows Settings → Access work or school.
   - Launched Outlook, entered credentials once, and approved the Microsoft Authenticator notification.
2. **Validation:**
   - Verify Outlook status bar changes from "Need Password" / "Disconnected" to **"Connected to: Microsoft Exchange"**.
   - Check Send/Receive progress (`F9`) — all folders synchronize successfully with 0 errors.
   - Send an internal test email to the user's own address and confirm receipt within 30 seconds.
   - Close and reopen Outlook to ensure credentials persist without prompting again.

---

### 5. Sample ITSM Ticket Notes

```text
Incident Summary: User experienced repeated Modern Authentication password prompts in desktop Outlook; status showed "Need Password".

Priority: P3 - Standard Incident
User Impact: Unable to access Exchange Online via desktop client; OWA confirmed functional as interim workaround.

Initial Checks:
- Verified account status in Entra ID: Account active, password valid, MFA enabled and registered.
- Tested Outlook on the Web (OWA): User successfully authenticated and accessed mailbox.

Troubleshooting Performed:
- Closed Office suite; checked Windows Credential Manager under Generic Credentials.
- Removed stale MicrosoftOffice16 and ADAL identity tokens.
- Re-authenticated work account under Windows Settings -> Accounts -> Access work or school.
- Launched Outlook in normal mode; user prompted once for MFA, approved via Microsoft Authenticator app.

Root Cause: Stale OAuth 2.0 token in Windows Credential Manager following recent corporate password rotation.

Resolution: Cleared cached Generic Office credentials and re-authenticated M365 identity token.

Validation:
- Outlook status bar shows "Connected to: Microsoft Exchange".
- Successful Send/Receive synchronization across all folders.
- Test message sent and received successfully.
- Application restarted with zero prompt recurrence.

Status: Resolved / Closed
```

---

### 6. Sample Interview Answer

If asked in an interview: *"A user reports that Outlook keeps asking for their password continuously. How do you troubleshoot this?"*

> "When a user faces continuous Outlook password prompts, my first step is always to **isolate whether the problem is account-level or client-level**.
>
> I ask the user to open a private browser window and sign into **Outlook on the Web (OWA)**.
> - If they **cannot sign in to OWA**, I know the issue is at the identity or tenant layer — such as an expired password, account lockout, or a Conditional Access policy blocking them.
> - If **OWA works fine**, that confirms their account, password, and Exchange mailbox are healthy, so the problem is isolated to their local laptop and client configuration.
>
> For client-side issues, the most common cause is **stale cached credentials** or **OAuth modern authentication token mismatches**, especially if the user recently updated their password. I close Outlook, open **Windows Credential Manager**, and clear any old `MicrosoftOffice16` or `ADAL` tokens under Generic Credentials. I also verify that their corporate account is healthy under **Windows Settings → Access work or school**.
>
> If the issue persists, I test Outlook in **Safe Mode** (`outlook.exe /safe`) to rule out misbehaving third-party add-ins, verify their Exchange Connection Status, and if necessary, configure a clean Outlook mail profile.
>
> Once resolved, I validate that the status bar shows **'Connected to: Microsoft Exchange'**, test a send/receive cycle, and ensure the prompt does not reappear upon restarting Outlook."

#### Key Interview Takeaways

1. **Always test OWA first:** Demonstrates systematic triage by immediately separating cloud identity from endpoint client issues.
2. **Understand Modern Authentication:** Demonstrates knowledge of modern enterprise M365 infrastructure (OAuth 2.0, tokens, MFA, and Credential Manager vs. basic legacy authentication).
3. **Validate before closing:** Confirm the status bar says "Connected", send a test message, and restart the app to verify persistent resolution.

---

## Incident Case 2: Outlook Credential Prompts and Shared Mailbox Access Failure After Password Reset

### 1. Incident Summary

**User Issue:** An employee cannot open Microsoft Outlook Desktop or access shared mailboxes after resetting their account password. Outlook repeatedly requests credentials despite the user entering the correct password.

**Objective:** Restore Outlook authentication, resolve repeated credential prompts, and verify access to the user's mailbox and authorized shared mailboxes.

| Incident Field | Details |
|---|---|
| Primary Category | M365 (Microsoft 365) |
| Subcategory | Outlook / Authentication / Shared Mailbox |
| Affected Application | Microsoft Outlook Desktop |
| Priority | P2 or P3, depending on business impact |
| Business Impact | Unable to access business email and shared mailboxes |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Gather Initial Information (2 minutes)

I would ask the employee:
- When was the password reset performed?
- Can you sign in to Outlook on the web using the new password?
- Are you experiencing authentication issues with Teams, OneDrive, or other Microsoft 365 applications?
- Does Outlook repeatedly prompt for credentials, or does it display a specific error code?
- Are shared mailboxes also inaccessible through Outlook on the web?
- Is the workstation connected to the corporate network or VPN, if required?

**Purpose:** Determine whether the problem involves account authentication, cached credentials, Outlook configuration, or shared mailbox permissions.

#### Step 2: Verify Microsoft 365 Account Authentication (2 minutes)

First, I would ask the user to open [Outlook on the web](https://outlook.office.com).

Then:
1. Sign in using the updated corporate password.
2. Complete any required MFA verification.
3. Confirm that the primary mailbox opens successfully.
4. Check whether the user can send and receive emails.
5. Test access to an authorized shared mailbox.

**Interpretation:**

| Observation | Possible Cause |
|---|---|
| Outlook on the web works, but Desktop fails | Outlook profile, authentication token, or cached credential issue |
| Both web and Desktop fail | Account authentication, Conditional Access, or service issue |
| Primary mailbox works, but shared mailboxes fail | Shared mailbox permissions or Outlook configuration |
| Other Microsoft 365 applications also fail | Broader Microsoft 365 sign-in or device authentication issue |

**Expected outcome:** Identify whether the issue is specific to Outlook Desktop or affects the Microsoft 365 account.

#### Step 3: Investigate Cached Credentials (3 minutes)

If Outlook on the web works but Outlook Desktop repeatedly prompts for credentials, I would investigate stored credentials and authentication tokens.

**A. Close Outlook and related applications**
Close Outlook and other affected Microsoft 365 applications before making approved authentication changes.

**B. Open Windows Credential Manager**
Navigate to:
```text
Control Panel → Credential Manager → Windows Credentials
```

**C. Review saved credentials**
- Identify relevant Outlook or Microsoft 365 credentials.
- Check whether obsolete credentials are associated with the affected account.
- Follow the organization's approved procedure to remove only confirmed stale entries.
- Reopen Outlook and authenticate using the updated password.
- Complete MFA if prompted.

> **Important:** Modern Outlook authentication also uses identity tokens managed by Windows and Microsoft 365 components. Removing entries from Credential Manager may not resolve every authentication issue. I would avoid deleting unrelated credentials or manually clearing token caches without an approved procedure.

#### Step 4: Verify Microsoft Entra ID and MFA (3 minutes)

If the authentication problem persists, I would check the account status through the authorized Microsoft 365 or Microsoft Entra administration tools.

**Actions:**
- Verify that the user account is enabled.
- Check whether the password reset was completed successfully.
- Review relevant Microsoft Entra sign-in logs.
- Identify any Conditional Access or MFA failures.
- Verify whether the device meets applicable sign-in requirements.
- Check whether the user has been blocked or is subject to an authentication restriction.
- If the user is working with a hybrid Active Directory environment, I would also verify whether password synchronization is functioning correctly.

**Expected outcome:** Identify account-level or policy-related authentication failures.

#### Step 5: Troubleshoot Outlook Desktop (4 minutes)

If account authentication works in the browser, I would investigate the Outlook application.

**A. Restart Outlook**
Close and reopen Outlook, then attempt to sign in again.

**B. Check the Outlook profile**
For classic Outlook on Windows, open:
```text
Control Panel → Mail → Show Profiles
```
If the existing profile appears corrupted, I would create a new Outlook profile following the organization's approved procedure.

Before changing the profile, I would confirm that important local Outlook data, including any PST files, is protected.

**C. Check Microsoft 365 application updates**
Verify that Outlook is running a supported version and apply approved updates where appropriate.

**D. Review application diagnostics**
If the issue continues, review available Outlook diagnostic information and authentication errors.

**Expected outcome:** Restore Outlook Desktop functionality without unnecessary changes to the employee's account.

#### Step 6: Verify Shared Mailbox Access (3 minutes)

Once Outlook authentication is restored, I would investigate the shared mailboxes separately.

**A. Check shared mailbox permissions**
In the authorized Exchange Admin Center, verify whether the user has the required permissions.

Common permissions include:
- **Full Access:** Allows the user to open and manage mailbox contents.
- **Send As:** Allows the user to send messages as the shared mailbox.
- **Send on Behalf:** Allows the user to send messages on behalf of the shared mailbox.

**B. Check mailbox mapping**
For classic Outlook, verify whether the shared mailbox is automatically mapped or has been manually added to the profile.

**C. Test shared mailbox access**
1. Open the shared mailbox in Outlook Desktop.
2. Verify access to folders and messages.
3. Test sending a message if the user has the required permissions.
4. Confirm that the shared mailbox operates normally.

> **Important:** A password reset does not ordinarily remove Exchange shared mailbox permissions. I would verify existing permissions before making any changes.

#### Step 7: Validate the Resolution (2 minutes)

After applying the appropriate corrective action, I would:
1. Restart Outlook.
2. Confirm that the user can sign in using the updated credentials.
3. Verify that repeated credential prompts have stopped.
4. Test sending and receiving emails.
5. Verify that authorized shared mailboxes open successfully.
6. Confirm that the user can perform the required shared mailbox operations.
7. Obtain user confirmation before closing the incident.

---

### 3. Root Cause Analysis

The root cause cannot be confirmed until authentication logs and Outlook diagnostics have been reviewed.

| Possible Root Cause | Recommended Investigation |
|---|---|
| Stale cached credentials | Review relevant Windows Credential Manager entries |
| Expired or invalid authentication token | Investigate Microsoft 365 sign-in and token errors |
| Corrupted Outlook profile | Test Outlook with a new profile |
| Microsoft Entra ID authentication issue | Review sign-in logs and account status |
| MFA or Conditional Access failure | Review authentication and access policy results |
| Password synchronization issue | Check hybrid identity synchronization |
| Missing shared mailbox permissions | Verify Exchange mailbox delegation |
| Microsoft 365 service disruption | Check Microsoft 365 service health |

---

### 4. Resolution and Validation

| Confirmed Issue | Recommended Resolution |
|---|---|
| Stale credentials | Remove only the affected obsolete credentials using approved procedures |
| Authentication token issue | Follow the organization's supported sign-in recovery procedure |
| Outlook profile corruption | Create and configure a new Outlook profile |
| MFA authentication issue | Resolve the identified MFA problem through authorized procedures |
| Account restriction | Coordinate with the identity administration team |
| Shared mailbox permission issue | Restore the required permissions with authorization |
| Outlook application issue | Repair or update Outlook as appropriate |

#### Validation Checklist

Before closing the incident, confirm that:
- Outlook Desktop opens successfully.
- The employee can authenticate using the updated credentials.
- No repeated credential prompts occur during validation.
- The primary mailbox is accessible.
- Authorized shared mailboxes are accessible.
- Sending and receiving emails work.
- The employee confirms that normal functionality has been restored.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Employee unable to access Outlook Desktop and shared mailboxes following a password reset. Outlook repeatedly prompts for credentials.

**Category:** M365 / Outlook / Authentication / Shared Mailbox.

**Business Impact:** Employee unable to access business emails and shared mailbox resources.

**Initial Checks:** Verified account authentication, Outlook on the web access, and the reported credential prompts.

**Troubleshooting Performed:** Document the Credential Manager checks, Microsoft Entra sign-in findings, Outlook profile diagnostics, and shared mailbox permission verification.

**Root Cause:** Pending confirmation from authentication and Outlook diagnostics.

**Resolution:** Record the corrective action taken to restore Outlook authentication and shared mailbox access.

**Validation:** Confirm that Outlook opens successfully, credential prompts have stopped, and the user can access the primary and authorized shared mailboxes.

**Status:** Open until the issue is resolved and validated.

---

### 6. Sample Interview Answer

First, I would classify this as a Microsoft 365 authentication issue affecting Outlook Desktop and shared mailbox access.

I would begin by asking the employee when the password was reset and whether they can access Outlook on the web using the new password.

If Outlook on the web works but Outlook Desktop continues prompting for credentials, I would investigate stale credentials in Windows Credential Manager and follow the approved procedure to refresh the affected authentication information.

If the issue persists, I would check Microsoft Entra ID sign-in logs, MFA requirements, and any Conditional Access restrictions.

Next, I would investigate the Outlook profile. If necessary, I would create a new profile and configure the employee's account.

Once the primary mailbox is accessible, I would verify shared mailbox permissions in the Exchange Admin Center and check whether the shared mailboxes are correctly configured in Outlook.

Finally, I would confirm that the employee can open Outlook, send and receive emails, and access the required shared mailboxes without repeated credential prompts.

I would document the confirmed root cause, corrective action, and validation results in the incident ticket before closing it.

My priority would be to restore email access securely while maintaining the organization's authentication and access control policies.

#### Key Interview Takeaway

**When Outlook repeatedly requests credentials after a password reset, first test Outlook on the web to distinguish account authentication problems from Outlook Desktop issues.** Investigate cached credentials, authentication tokens, and profile configuration before changing shared mailbox permissions.

---

## Incident Case 3: Microsoft Teams Screen Sharing and Incoming Video Not Working

### 1. Incident Summary

**User Issue:** Users attending Microsoft Teams channel meetings cannot share their screens or view incoming video streams.

**Objective:** Identify whether the problem is caused by Teams meeting policies, application settings, network restrictions, device configuration, or Microsoft 365 service issues, and restore screen-sharing and video functionality.

| Incident Field | Details |
|---|---|
| Primary Category | M365 |
| Subcategory | Microsoft Teams / Meetings / Audio-Video |
| Affected Application | Microsoft Teams |
| Priority | P2, depending on the number of affected users and business impact |
| Business Impact | Users cannot present or view video content during meetings |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Gather Initial Information (2 minutes)

I would ask the affected users:
- Are all participants experiencing the issue, or only specific users?
- Does the issue occur in every Teams meeting or only channel meetings?
- Are users accessing Teams through the desktop application or web browser?
- Can users hear meeting audio?
- Are any error messages displayed when screen sharing is attempted?
- Did the issue begin after a Teams update or policy change?

**Purpose:** Determine whether the problem is related to meeting permissions, the Teams application, network connectivity, or the Microsoft 365 service.

#### Step 2: Verify Teams Service Health (2 minutes)

I would check whether Microsoft Teams is experiencing a service disruption.

For authorized administrators, navigate to:
```text
Microsoft 365 Admin Center → Health → Service health
```

Review:
- Active Microsoft Teams incidents.
- Meeting and media service advisories.
- Screen-sharing or video-related disruptions.

If a service incident is confirmed, I would communicate the impact to affected users and follow the organization's incident escalation process.

#### Step 3: Check Teams Meeting Policies (3 minutes)

Screen sharing can be restricted by organizational meeting policies or meeting-specific settings.

In the authorized Teams Admin Center, navigate to:
```text
Meetings → Meeting policies
```

I would verify:
- Whether screen sharing is permitted.
- Whether the appropriate screen-sharing mode is configured.
- Whether the affected users have the expected meeting policies assigned.
- Whether recent policy changes could explain the issue.

I would also review the meeting's presenter and attendee permissions.

> **Important:** Attendees may not be permitted to present or share their screens depending on the meeting configuration. I would not change organization-wide policies without authorization.

#### Step 4: Troubleshoot the Teams Application (3 minutes)

If the meeting policies are correct, I would investigate the Teams client.

**A. Restart Microsoft Teams**
1. Close Teams completely.
2. Reopen the application.
3. Sign in if prompted.
4. Rejoin the meeting and test screen sharing.

**B. Check for updates**
In Teams, open the application menu and use the available update-check option. Install approved updates if necessary.

**C. Test Teams on the web**
Open [Microsoft Teams on the web](https://teams.microsoft.com).
Sign in and join a test meeting using a supported browser.

**Interpretation:**

| Observation | Possible Cause |
|---|---|
| Teams web works, but desktop fails | Desktop application or local configuration |
| Both desktop and web fail | Meeting policy, network, or service issue |
| Only one user is affected | User-specific permissions, device, or client issue |
| Multiple users are affected | Shared network, policy, or service problem |

#### Step 5: Verify Device and Video Settings (3 minutes)

I would check the Teams device settings and relevant Windows permissions.

**A. Check Teams device settings**
Navigate to:
```text
Teams → Settings → Devices
```
Verify the configured camera and other media devices.

**B. Check Windows camera permissions**
Navigate to:
```text
Settings → Privacy & security → Camera
```
Verify that the required camera access settings are enabled.

**C. Test incoming video**
Join a test meeting with another user and check whether their video stream is visible.

> **Important:** Camera permissions primarily affect sending local video. If users cannot view incoming video, I would prioritize investigating Teams media connectivity, client rendering, and meeting policies rather than assuming a camera-permission issue.

#### Step 6: Investigate Network Connectivity (4 minutes)

Microsoft Teams relies on network connectivity to deliver meeting media and screen-sharing streams.

I would investigate:
- Network latency and packet loss.
- Firewall and proxy restrictions.
- VPN routing and media connectivity.
- Availability of required Teams endpoints.
- Whether the network permits the necessary Teams media traffic.

For example, I could run:
```cmd
ipconfig /all
```
to review network configuration.

I could also test basic DNS resolution:
```cmd
nslookup teams.microsoft.com
```
However, successful DNS resolution does not confirm that Teams media traffic is functioning correctly.

For deeper investigation, I would use the organization's approved network diagnostic tools and review Microsoft Teams call quality information.

#### Step 7: Review Teams Call Analytics (3 minutes)

If the issue persists, I would review the affected meeting sessions through the authorized Teams administration tools.

In the Teams Admin Center, I would investigate available call analytics and meeting diagnostic information.

Check for:
- Packet loss.
- High latency.
- Network jitter.
- Media connectivity failures.
- Client or device-related errors.
- Patterns affecting multiple users.

**Expected outcome:** Determine whether the issue is caused by network performance, media connectivity, or application-related failures.

#### Step 8: Apply Corrective Actions

| Confirmed Issue | Recommended Resolution |
|---|---|
| Screen sharing disabled by policy | Correct the assigned policy with authorization |
| Attendee lacks presenter permission | Have the organizer assign the appropriate meeting role |
| Outdated Teams application | Update the Teams client |
| Teams application malfunction | Restart, repair, or reset Teams using approved procedures |
| Firewall or proxy restriction | Coordinate with the network team to restore required media connectivity |
| VPN-related media issue | Review VPN routing and approved Teams network configuration |
| Microsoft 365 service disruption | Escalate and monitor the service incident |
| Device-specific rendering issue | Investigate client graphics configuration and approved driver updates |

#### Step 9: Validate the Resolution

Once the corrective action is applied:
1. Join a test Teams channel meeting.
2. Verify that an authorized presenter can share their screen.
3. Confirm that other participants can view the shared content.
4. Enable video from another participant.
5. Verify that incoming video is displayed correctly.
6. Test meeting audio.
7. Confirm functionality with affected users.

---

### 3. Root Cause Analysis

| Possible Root Cause | Investigation |
|---|---|
| Incorrect Teams meeting policy | Review assigned screen-sharing policies |
| Presenter permission restrictions | Check meeting roles and permissions |
| Teams application issue | Compare desktop and web behavior |
| Network restrictions | Review firewall, proxy, and VPN configuration |
| Packet loss or latency | Review Teams call analytics |
| Client graphics issue | Check local rendering and graphics drivers |
| Microsoft Teams service issue | Review Microsoft 365 service health |
| Meeting-specific configuration | Compare affected channel meetings with other meetings |

**Root Cause Status:** Pending confirmation.

---

### 4. ITSM Ticket Resolution Notes

**Incident Summary:** Users are unable to share their screens or view incoming video streams during Microsoft Teams channel meetings.

**Category:** M365 / Microsoft Teams / Meeting and Media Issues.

**Business Impact:** Employees cannot effectively present or view content during collaborative meetings.

**Initial Checks:** Reviewed affected users, meeting types, Teams application behavior, and available service health information.

**Troubleshooting Performed:** Document the meeting policy checks, presenter permissions, Teams client diagnostics, network tests, and call analytics findings.

**Root Cause:** Pending confirmation through Teams administration and media diagnostics.

**Resolution:** Record the corrective action taken to restore screen sharing and incoming video.

**Validation:** Confirm that screen sharing, incoming video, and meeting audio function successfully during a test meeting.

**Status:** Open until functionality is restored and validated.

---

### 5. Sample Interview Answer

First, I would classify this as a Microsoft 365 issue related to Microsoft Teams meetings and media functionality.

I would begin by checking whether the issue affects all participants or only specific users and whether it occurs in every meeting or only channel meetings.

Next, I would review Microsoft 365 service health to determine whether there is an ongoing Teams service disruption.

If the service is functioning normally, I would check Teams meeting policies and presenter permissions to verify that screen sharing is allowed.

I would then troubleshoot the Teams desktop application by restarting it, checking for updates, and testing the same functionality through Teams on the web.

Since users are also unable to view incoming video, I would investigate network connectivity, firewall or proxy restrictions, VPN routing, and media performance.

If necessary, I would review Teams call analytics to identify packet loss, latency, or media connectivity failures.

Once the root cause is identified, I would apply the approved corrective action and conduct a test meeting to verify screen sharing, incoming video, and audio functionality.

Finally, I would document the troubleshooting steps, confirmed root cause, and resolution in the incident ticket before closing it.

#### Key Interview Takeaway

**When multiple users experience screen-sharing and incoming-video issues, investigate meeting policies, service health, and shared network conditions before focusing on individual devices.**

---

## Incident Case 4: Excel Crashes When Opening Large Financial Reports in OneDrive

### 1. Incident Summary

**User Issue:** Microsoft Excel crashes immediately ("Microsoft Excel has stopped working") when opening large financial workbooks (50 MB - 100 MB with macros/pivot tables) stored in OneDrive.

**Category:** M365 / Excel / OneDrive

**Priority:** P2 or P3, depending on the business impact.

**Objective:** Identify whether the crash is caused by workbook corruption, Excel add-ins, memory exhaustion, or OneDrive sync client interactions, and restore stability.

| Incident Field | Details |
|---|---|
| Primary Category | M365 |
| Subcategory | Excel / OneDrive / Application Crash |
| Affected Applications | Microsoft Excel Desktop / OneDrive |
| Priority | P2 (High) if monthly financial close is impacted |
| Business Impact | Finance team unable to process critical financial reporting models |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Identify Scope and Isolate the File (2 minutes)
- Check whether Excel crashes with all workbooks or only specific large financial models.
- Note the file size, file extension (`.xlsx`, `.xlsm`, `.xlsb`), and presence of macros.
- Check whether another authorized user can open the same file on their machine.
- Test opening the file in **Excel for the Web** via OneDrive in a browser to see if the cloud engine can render it.

#### Step 2: Test Excel in Safe Mode (2 minutes)
Third-party COM add-ins (Adobe PDF, financial plugins, Power BI publisher) often crash when scanning large datasets:
Press `Win + R` and run:
```cmd
excel /safe
```
From the Safe Mode window, select **File** -> **Open** and browse to the financial report.
- *If the workbook opens without crashing in Safe Mode:* An installed Excel add-in is the confirmed cause.
- Go to **File** -> **Options** -> **Add-ins** -> Manage: **COM Add-ins** -> click **Go...** and disable third-party plugins.

#### Step 3: Isolate OneDrive Sync Client vs. Local File (2 minutes)
Opening large files directly from cloud-synced folders can cause timeouts during local cache hydration:
1. Make an authorized local test copy on the local drive outside OneDrive (e.g., `C:\Temp\Report_Test.xlsx`).
2. Open the local copy in Excel.
- *If the local copy opens smoothly:* The issue is tied to OneDrive Files On-Demand hydration or sync locking. Right-click the file in OneDrive and select **Always keep on this device** to pre-download the full payload before opening.

#### Step 4: Review System Resources and Bitness (2 minutes)
Open Task Manager (`Ctrl + Shift + Esc`):
- Monitor memory consumption during file loading.
- Check Excel architecture in Excel under **File** -> **Account** -> **About Excel**:
  - **32-bit Excel:** Limited to 2 GB virtual address space; will crash with large datasets or complex data models.
  - **64-bit Excel:** Accesses full physical RAM; required for large enterprise financial models.

#### Step 5: Repair Microsoft 365 Apps (3 minutes)
If crashes occur across multiple workbooks:
1. Open **Settings** -> **Apps** -> **Installed apps**.
2. Locate **Microsoft 365 Apps for enterprise**.
3. Select **Modify** -> run **Quick Repair**.
4. If Quick Repair fails, perform an **Online Repair**.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Incompatible third-party COM add-in crashing on data load | Test with `excel /safe` |
| 32-bit Excel running out of 2GB memory address space | Verify bitness in File -> Account -> About Excel |
| OneDrive Files On-Demand hydration timeout | Pre-download file with "Always keep on this device" |
| Corrupted pivot cache or VBA macro code in workbook | Open in Safe Mode and inspect VBA project |
| Office application binary corruption | Run Quick/Online Repair |

---

### 4. Resolution and Validation
- Disable conflicting COM add-ins, migrate to 64-bit Excel if memory limits were exceeded, or pre-hydrate the file in OneDrive.
- Verify that the employee can open, recalculate, save, and close the financial report without Excel freezing or crashing.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Microsoft Excel crashes when opening large financial reports stored in OneDrive.

**Category:** M365 / Excel / OneDrive.

**Troubleshooting Performed:** Tested Excel Safe Mode, reviewed add-ins, checked system resources, and compared local and OneDrive file behavior.

**Root Cause:** Pending application and workbook diagnostics.

**Resolution:** Document the confirmed corrective action.

**Validation:** Verify that the report opens, edits, saves, and reopens successfully.

**Status:** Open until application stability is confirmed.

---

### 6. Sample Interview Answer
First, I would classify this as a Microsoft 365 issue affecting Excel and OneDrive.
I would start by isolating whether the problem is the workbook itself, an add-in, or OneDrive synchronization.
I test opening Excel in Safe Mode using `excel /safe`. If the report opens cleanly, I know a COM add-in is causing the crash.
Next, I test opening a local copy outside of OneDrive to see if Files On-Demand hydration is timing out. Pre-selecting "Always keep on this device" resolves cloud-sync delays.
I also check the bitness of Office. Large financial models often exceed the 2 GB memory ceiling of 32-bit Excel, requiring an upgrade to 64-bit Microsoft 365 Apps.
Finally, if needed, I perform an Office Quick Repair and verify that the financial report opens, edits, and saves without crashing.

#### Key Interview Takeaway
**Isolate add-ins with `excel /safe`, verify 64-bit architecture for large data models, and pre-hydrate cloud files to prevent sync timeouts.**

---

## Incident Case 5: SharePoint Sync Conflict in OneDrive

### 1. Incident Summary

**User Issue:** Microsoft OneDrive fails to synchronize shared departmental documents from a SharePoint document library and displays a red "X" with the warning "A sync conflict occurred."

**Category:** M365 / OneDrive / SharePoint Synchronization

**Priority:** P2 or P3, depending on the number of affected users and business impact.

**Objective:** Resolve synchronization conflicts while preserving all user edits and preventing data loss.

| Incident Field | Details |
|---|---|
| Primary Category | M365 |
| Subcategory | OneDrive / SharePoint Sync |
| Affected Applications | Microsoft OneDrive Sync Client / SharePoint Online |
| Priority | P2 or P3, depending on team workflow impact |
| Business Impact | Departmental edits are not syncing to the cloud; risk of overwrite |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Identify Affected Documents and Scope (1 minute)
- Check whether the issue affects only one document or multiple files across the library.
- Identify the affected SharePoint document library.
- Check whether multiple colleagues are editing the same document simultaneously without co-authoring enabled.
- Review OneDrive's specific error message in the system tray.

#### Step 2: Check OneDrive Sync Client Status (2 minutes)
1. Click the **OneDrive** cloud icon in the Windows notification area.
2. Select the error banner: **Sync issues / A sync conflict occurred**.
3. Identify the exact file path and file names affected.
4. Confirm the user is logged into OneDrive with the correct corporate M365 account.

#### Step 3: Investigate File Conflict and Version History (3 minutes)
1. Navigate to the document in **SharePoint Online** via a web browser.
2. Select the file -> click the three dots (`...`) -> **Version history**.
3. Compare the timestamp of the latest cloud revision with the local copy on the user's PC (`C:\Users\<user>\<Company>\<Library>`).
4. Check whether another user currently has the document checked out or exclusively locked.

#### Step 4: Safely Preserve and Resolve the Conflict (3 minutes)
> **Data-risk precaution:** Never delete conflicting files or click "Discard changes" without preserving the local version first.
1. Make a manual backup copy of the local unsynced document to the desktop (e.g., `Report_LocalCopy_Nov23.docx`).
2. If OneDrive prompts to resolve conflict:
   - **Keep both changes:** OneDrive renames the local file with the computer/user name appended.
   - **Open in Office to merge:** Open the document in Word/Excel; the Office Upload Center / Co-authoring engine will highlight conflicting paragraphs and allow side-by-side merging.
3. Once reconciled, save the merged file back to the synchronized folder.

#### Step 5: Verify Sync Health (2 minutes)
- Confirm the red "X" icon changes to a blue cloud or green checkmark.
- Check SharePoint Online to verify the merged revision is visible to other team members.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Simultaneous offline edits without active co-authoring | Compare version history and edit timestamps |
| Document checked out exclusively by another user | Inspect SharePoint document checkout status |
| Unsupported characters in filename (`<`, `>`, `:`, `"`, `/`, `\`, `|`, `?`, `*`) | Check file naming conventions |
| OneDrive cache desynchronization | Pause and resume OneDrive sync |
| File size exceeding sync limits | Inspect local file properties |

---

### 4. Resolution and Validation
- Preserve local changes, merge differences using Office co-authoring tools, and resume synchronization.
- Verify that OneDrive reports **"Your files are synced"**.
- Confirm that other users in SharePoint see the latest updated file revision.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** OneDrive synchronization conflict affecting departmental SharePoint documents.

**Category:** M365 / OneDrive / SharePoint.

**Troubleshooting Performed:** Reviewed sync errors, conflicting file versions, document permissions, and OneDrive connectivity.

**Root Cause:** Pending synchronization diagnostics.

**Resolution:** Document how conflicting changes were preserved and reconciled.

**Validation:** Confirm successful synchronization and verify document contents.

**Status:** Open until synchronization and data integrity are confirmed.

---

### 6. Sample Interview Answer
First, I would classify this as a Microsoft 365 issue involving OneDrive and SharePoint synchronization.
My top priority is data protection—I ensure the user does not delete the file or discard changes. I create a local backup copy of their unsynced document on the desktop first.
Next, I inspect the OneDrive sync error and check the version history of the document directly in SharePoint Online to see who made conflicting changes and when.
I then use the built-in Microsoft 365 co-authoring merge feature or choose "Keep both files", which appends the user's name to the filename.
Once the document owner reviews and merges the edits, I save the final file and confirm that OneDrive returns to a green checkmark state.
Finally, I verify that the updated file is accessible to the entire department in SharePoint.

#### Key Interview Takeaway
**Always create a local backup of conflicting documents before resolving sync issues to ensure zero data loss.**

---

## Incident Case 6: Microsoft Authenticator MFA Notifications Not Arriving

### 1. Incident Summary

**User Issue:** A newly onboarded employee does not receive Multi-Factor Authentication (MFA) push approval notifications on their mobile device in Microsoft Authenticator when attempting to sign in.

**Category:** M365 / Microsoft Entra ID / MFA

**Priority:** P2 or P3, depending on whether the employee can access required services.

**Objective:** Restore secure MFA push authentication without bypassing organizational security baselines.

| Incident Field | Details |
|---|---|
| Primary Category | M365 |
| Subcategory | Microsoft Entra ID / MFA |
| Affected Service | Microsoft Authenticator / Entra ID MFA |
| Priority | P2 (High) if onboarding employee cannot access any tools |
| Business Impact | Employee blocked from accessing M365 applications, email, and intranet |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Gather Information (1 minute)
- Confirm whether the employee completed initial Authenticator registration at `https://aka.ms/mfasetup`.
- Determine whether the corporate account is visible inside the Authenticator app.
- Ask whether the mobile device has a working internet connection (cellular data or Wi-Fi).
- Check whether the user receives a number-matching prompt on their PC that never appears on the phone.

#### Step 2: Check Mobile Device Settings (2 minutes)
On the user's mobile device (iOS / Android):
1. **Notifications:** Verify that notifications for Microsoft Authenticator are set to **Allow** and alerts are enabled on the lock screen.
2. **Battery Optimization:** Ensure battery saver / low power mode is not restricting background data for Authenticator.
3. **Date and Time:** Verify the phone's date and time are set to **Automatic / Network-provided** (time drift causes token validation failures).
4. **App Version:** Check that the app is updated to the latest release in Apple App Store or Google Play Store.

#### Step 3: Test In-App Notification Refresh (1 minute)
Open the Microsoft Authenticator app manually:
- Drag down on the screen to refresh accounts.
- Check if the pending notification immediately pops up. If it only appears when the app is open, mobile push notification services (APNs for Apple or FCM for Google) are being delayed by OS battery management.

#### Step 4: Review Microsoft Entra ID Sign-In Logs (3 minutes)
With authorized administrator access in Microsoft Entra Admin Center (`entra.microsoft.com`):
1. Navigate to **Users** -> select employee -> **Sign-in logs**.
2. Locate the failed sign-in attempt.
3. Review the **Authentication Details** tab:
   - Does it show `MFA requirement satisfied by claim`?
   - Or `MFA denied; user did not respond to push notification`?
   - Check if a Conditional Access policy requires a compliant device that the phone cannot satisfy.
4. Check **Authentication methods**:
   - Confirm Microsoft Authenticator is listed as an active method and registered with push notifications enabled.

#### Step 5: Re-register MFA Method (3 minutes)
If the mobile registration is desynchronized or incomplete:
1. Verify the employee's identity following standard service desk security procedures (e.g., manager callback).
2. In Entra ID, select **Require re-register multifactor authentication**.
3. Generate a Temporary Access Pass (TAP) if required.
4. Guide the user to `https://mysignins.microsoft.com/security-info` to delete the broken Authenticator entry and scan a fresh QR code.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| OS notification permissions disabled on phone | Check phone Settings -> Notifications -> Authenticator |
| Phone battery saver blocking background push services | Check battery optimization / background app refresh |
| Incomplete registration during initial onboarding | Inspect Entra ID user authentication methods |
| Time drift between mobile device and NTP servers | Verify mobile device time is set to Automatic |
| Corporate Wi-Fi blocking Apple APNs or Google FCM ports | Test over mobile cellular data |

---

### 4. Resolution and Validation
- Enable background notifications or complete a fresh Authenticator QR registration.
- Initiate a test sign-in from a private browser window on the workstation.
- Confirm the employee receives the push notification immediately, completes number matching, and successfully signs in.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Newly onboarded employee does not receive Microsoft Authenticator MFA notifications.

**Category:** M365 / Microsoft Entra ID / MFA.

**Troubleshooting Performed:** Reviewed Authenticator registration, mobile notifications, device connectivity, and Entra sign-in logs.

**Root Cause:** Pending authentication diagnostics.

**Resolution:** Document the approved notification or MFA registration correction.

**Validation:** Confirm successful MFA authentication during a test sign-in.

**Status:** Open until secure authentication is restored.

---

### 6. Sample Interview Answer
First, I would classify this as a Microsoft 365 identity and MFA authentication issue.
I would start by verifying the mobile device environment: checking that notifications are enabled for the Microsoft Authenticator app, battery optimization is not killing background processes, and the device time is set to automatic.
I would ask the user to open the app and pull down to refresh; if the prompt appears inside the app, the issue is with push notifications from APNs or FCM.
Next, I would check the user's sign-in logs in Microsoft Entra ID to see the exact MFA failure code and verify that Authenticator is registered with push enabled.
If the registration is corrupted, I would follow identity verification protocols, require MFA re-registration in Entra ID, and walk the user through scanning a new QR code.
Finally, I would conduct a live test sign-in to confirm the push notification and number matching work properly.

#### Key Interview Takeaway
**Never bypass MFA or issue temporary exemptions without strict identity verification; troubleshoot notification permissions on the phone and check Entra sign-in logs first.**

---

## Incident Case 7: Outlook Emails Remain Stuck in Outbox

### 1. Incident Summary

**User Issue:** Outgoing emails sent from Microsoft Outlook Desktop remain stuck in the Outbox folder and are never delivered to recipients.

**Category:** M365 / Outlook / Email Sending

**Priority:** P2 or P3, depending on business impact.

**Objective:** Restore outbound email transmission, identify the blocking factor, and verify successful mail delivery.

| Incident Field | Details |
|---|---|
| Primary Category | M365 |
| Subcategory | Outlook / Outbox / Mail Flow |
| Affected Application | Microsoft Outlook Desktop |
| Priority | P2 or P3, depending on business impact |
| Business Impact | Employee cannot send time-sensitive business emails |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Assess the Issue and Scope (1 minute)
- Check whether all emails are stuck or only specific messages with attachments.
- Determine whether Outlook can receive incoming emails.
- Check Outlook's status bar in the bottom right corner (e.g., "Connected", "Working Offline", or "Disconnected").

#### Step 2: Verify Connectivity and Offline Status (2 minutes)
- In the Outlook ribbon, navigate to the **Send / Receive** tab.
- Check whether the **Work Offline** button is highlighted/toggled on. If enabled, click it to return to online mode.
- Verify that the status bar shows **"Connected to: Microsoft Exchange"**.

#### Step 3: Test Outlook on the Web (OWA) (2 minutes)
Open [Outlook on the web](https://outlook.office.com):
- Have the employee log in and send a test email.
- **OWA sends successfully:** Mailbox and Exchange Online routing are healthy; problem is strictly client-side.
- **OWA also fails:** Mailbox problem, tenant mail-flow restriction, outbound spam block, or transport rule issue.

#### Step 4: Inspect the Stuck Messages in the Outbox (2 minutes)
Open the **Outbox** folder:
- Check for messages with massive attachments exceeding the Exchange Online limit (default 25 MB - 35 MB).
- Check if an email was opened while in the Outbox (which changes the font from *italics* to normal font, preventing automated transmission):
  1. Toggle **Work Offline** on.
  2. Drag the stuck email out of the Outbox into the **Drafts** folder.
  3. Re-open the draft, remove or compress oversized attachments.
  4. Toggle **Work Offline** off.
  5. Click **Send** again.

#### Step 5: Troubleshoot Outlook Profile and Add-Ins (3 minutes)
If simple emails without attachments still get stuck:
1. Test Outlook in Safe Mode to isolate antivirus or third-party email inspection add-ins:
```cmd
outlook.exe /safe
```
2. If emails send immediately in Safe Mode, disable third-party security or CRM add-ins under **File** -> **Options** -> **Add-ins**.
3. If still stuck, perform a Send/Receive test (`F9`) and examine the exact error message under **Send/Receive Progress**.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Outlook set to "Work Offline" mode | Check status bar and Send/Receive tab |
| Oversized attachment exceeding transport limits | Check Outbox email size (often > 25MB) |
| Email opened while in Outbox (cleared italics flag) | Move to Drafts, close, and re-send |
| Antivirus add-in intercepting SMTP transmission | Launch Outlook in Safe Mode (`outlook.exe /safe`) |
| Corrupted Outlook data file (`.ost`) | Recreate Outlook profile or rename `.ost` file |

---

### 4. Resolution and Validation
- Move stuck emails to Drafts, reduce attachment size, or take Outlook out of Work Offline mode.
- Send a test email to the user's own address.
- Verify that the message moves from the Outbox to **Sent Items** and is received in the Inbox within seconds.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Outlook Desktop emails remain stuck in the Outbox.

**Category:** M365 / Outlook / Mail Flow.

**Troubleshooting Performed:** Reviewed connection status, offline mode, affected messages, attachments, and Outlook profile behavior.

**Root Cause:** Pending mail-flow and application diagnostics.

**Resolution:** Document the corrective action that restored email sending.

**Validation:** Confirm successful delivery of a test email.

**Status:** Open until outbound email functionality is restored.

---

### 6. Sample Interview Answer
First, I would classify this as a Microsoft 365 Outlook client mail-flow issue.
My first check is the status bar to verify Outlook is not set to "Work Offline" and shows "Connected to: Microsoft Exchange".
Next, I test sending an email via Outlook on the Web (OWA). If OWA works, that isolates the issue to the local Outlook desktop application.
Then, I inspect the Outbox. A very common cause is an email with an attachment that exceeds the tenant's size limit, or a message that was viewed while sitting in the Outbox, which breaks its sending state.
I drag the stuck message to Drafts, ensure attachments are within limits, and re-send.
If the problem persists, I launch Outlook in Safe Mode (`outlook.exe /safe`) to rule out third-party add-ins or antivirus mail scanners.
Finally, I send a test email to verify it moves to Sent Items and arrives in the Inbox.

#### Key Interview Takeaway
**Isolate client vs. cloud using OWA first, then check the Outbox for "Work Offline" status or oversized attachments.**

---

## Incident Case 8: Microsoft 365 License Not Genuine Despite E5 Assignment

### 1. Incident Summary

**User Issue:** Microsoft 365 desktop applications display a yellow banner stating "GET GENUINE OFFICE: There's a problem with your Office license" or "Product Deactivated", even though the user has an active Microsoft 365 E5 license assigned.

**Category:** M365 / Licensing / Activation

**Priority:** P2 or P3, depending on application availability.

**Objective:** Verify license entitlement, clear conflicting legacy product keys, resolve activation problems, and restore legitimate Microsoft 365 Apps access.

| Incident Field | Details |
|---|---|
| Primary Category | M365 |
| Subcategory | Licensing / Activation |
| Affected Applications | Microsoft 365 Apps for Enterprise (Word, Excel, PowerPoint) |
| Priority | P2 or P3, depending on whether read-only mode is imminent |
| Business Impact | Warning banner distracts user; applications risk dropping into reduced functionality mode |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Verify Entitlement in M365 Admin Center (2 minutes)
In Microsoft 365 Admin Center (`admin.microsoft.com`):
1. Navigate to **Users** -> **Active users** -> select the employee.
2. Select **Licenses and apps**.
3. Confirm **Microsoft 365 E5** is assigned.
4. Under **Apps**, verify that the specific sub-plan **Microsoft 365 Apps for enterprise** is checked.
5. Check user sign-in status (ensure account is not blocked).

#### Step 2: Check Application Sign-In and Edition (2 minutes)
Open Microsoft Word:
1. Navigate to **File** -> **Account**.
2. Under User Information, verify that the signed-in user matches the licensed corporate email.
3. Under Product Information, check what product is listed:
   - Does it say **Subscription Product: Microsoft 365 Apps for enterprise**?
   - Or does it list an old retail/OEM license such as **Office Home & Business 2019**?
*A common root cause is pre-installed OEM Office conflicting with enterprise M365 Apps.*

#### Step 3: Check Network and Endpoint Connectivity (2 minutes)
Verify the workstation can reach Microsoft activation and Licensing endpoints:
- Ensure no proxy or SSL inspection certificate is blocking `https://activation.sls.microsoft.com` or `https://login.microsoftonline.com`.

#### Step 4: Remove Conflicting Legacy Product Keys (3 minutes)
Stale KMS or OEM product keys frequently block modern subscription activation:
Open Command Prompt as administrator and run the Office Software Protection script:
```cmd
cscript "C:\Program Files\Microsoft Office\Office16\OSPP.VBS" /dstatus
```
If 32-bit Office on 64-bit Windows:
```cmd
cscript "C:\Program Files (x86)\Microsoft Office\Office16\OSPP.VBS" /dstatus
```
Look for any product key entries ending with a 5-character key (e.g., `Last 5 characters of installed product key: XXXXX`).
If an unapproved or old license key is detected, uninstall it:
```cmd
cscript "C:\Program Files\Microsoft Office\Office16\OSPP.VBS" /unpkey:XXXXX
```

#### Step 5: Clear Identity Tokens and Reactivate (2 minutes)
1. Close all Office applications.
2. Clear stale Office credentials from Windows Credential Manager under Generic Credentials.
3. Re-open Word -> click **Sign In** -> enter corporate credentials and approve MFA.
4. Verify Product Information updates to "Product Activated".

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Conflicting OEM/retail product key stored in OS | Check `ospp.vbs /dstatus` for residual licenses |
| User signed into Office with personal Microsoft Account | Check File -> Account user credentials |
| "Microsoft 365 Apps for enterprise" sub-plan disabled in E5 | Review license app sub-plans in M365 Admin Center |
| Device activation limits reached (max 5 PCs) | Review activated devices under user's M365 account portal |
| Network firewall/proxy blocking activation endpoints | Inspect proxy logs for `activation.sls.microsoft.com` |

---

### 4. Resolution and Validation
- Remove obsolete keys using `ospp.vbs /unpkey`.
- Re-sign into Office with the corporate E5 account.
- Open Word and Excel -> navigate to **File** -> **Account** -> confirm **Subscription Product Microsoft 365 Apps for enterprise: Belongs to user@company.com**.
- Confirm that the yellow license warning banner has disappeared completely.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Microsoft 365 applications display a license validation warning despite an assigned E5 license.

**Category:** M365 / Licensing / Activation.

**Troubleshooting Performed:** Verified assigned license, service plans, application account, installed product, and activation status.

**Root Cause:** Pending licensing and activation diagnostics.

**Resolution:** Document the successful activation or licensing correction.

**Validation:** Confirm activated status and normal application functionality.

**Status:** Open until activation is verified.

---

### 6. Sample Interview Answer
First, I would classify this as a Microsoft 365 licensing and activation issue.
I would begin by verifying in the Microsoft 365 Admin Center that the user has an E5 license and specifically that the "Microsoft 365 Apps for enterprise" service plan is enabled.
Next, I would open Word, check File -> Account, and see which product edition and user account are currently active. Often, pre-installed factory OEM versions of Office conflict with enterprise subscriptions.
To resolve this, I run `ospp.vbs /dstatus` via Command Prompt to check for residual product keys and remove any stale licenses using `/unpkey`.
Then, I clear cached generic Office credentials in Credential Manager and re-authenticate the user's corporate account.
Finally, I confirm that Word and Excel show as "Product Activated" under File -> Account without any warning banners.

#### Key Interview Takeaway
**Having an assigned E5 license in the cloud does not automatically clear conflicting local OEM/retail product keys; inspect local activation status with `ospp.vbs`.**

---

## Incident Case 9: Teams Meeting Option Missing From Outlook Ribbon

### 1. Incident Summary

**User Issue:** An employee cannot schedule Microsoft Teams meetings through Outlook because the "Add Teams Meeting" or "New Teams Meeting" option is missing from the calendar ribbon.

**Category:** M365 / Outlook / Microsoft Teams Integration

**Priority:** P3, or P2 if meeting scheduling is business-critical.

**Objective:** Restore the Microsoft Teams Meeting add-in and scheduling functionality in Outlook Desktop.

| Incident Field | Details |
|---|---|
| Primary Category | M365 |
| Subcategory | Outlook / Teams Meeting Add-in |
| Affected Application | Microsoft Outlook / Microsoft Teams |
| Priority | P3, or P2 if meeting scheduling is business-critical |
| Business Impact | User cannot generate Teams video links directly from Outlook Calendar |
| Initial Status | Open |
| Resolution Status | Pending diagnosis |

---

### 2. Troubleshooting Procedure

#### Step 1: Identify Application Versions and Environment (1 minute)
- Determine whether the employee is running **Classic Outlook** (Win32) or the **New Outlook for Windows** (web-based architecture).
  - *Classic Outlook:* Relies on a COM add-in (`Microsoft Teams Meeting Add-in for Microsoft Office`).
  - *New Outlook:* Integrates Teams natively via cloud services without COM add-ins.
- Check whether the user is signed into both Teams and Outlook with the identical corporate M365 account.

#### Step 2: Check COM Add-Ins in Classic Outlook (2 minutes)
In Classic Outlook:
1. Navigate to **File** -> **Options** -> **Add-ins**.
2. Look at the **Disabled Items** list. If the Teams Meeting Add-in is listed, select **Manage: Disabled Items** -> click **Go...** -> select the Teams add-in and click **Enable**.
3. Next, under **Manage**, select **COM Add-ins** -> click **Go...**.
4. Ensure the checkbox next to **Microsoft Teams Meeting Add-in for Microsoft Office** is checked.
5. Click **OK** and check the calendar ribbon.

#### Step 3: Check LoadBehavior Registry Setting (2 minutes)
If the add-in unchecks itself automatically on every Outlook launch:
- Open Registry Editor (`regedit.exe`).
- Navigate to:
```text
HKCU\Software\Microsoft\Office\Outlook\Addins\TeamsAddin.FastConnect
```
- Verify that `LoadBehavior` is set to `3` (Loaded at Startup). If set to `2` or `0`, change it to `3`.

#### Step 4: Re-register the Teams Add-In DLL (2 minutes)
If the add-in is completely missing from the COM Add-ins list:
1. Completely quit Outlook and Microsoft Teams.
2. Locate `Microsoft.Teams.AddinLoader.dll` in `%LocalAppData%\Microsoft\TeamsMeetingAddin\`.
3. Open an elevated Command Prompt and register the DLL:
```cmd
regsvr32.exe "%LocalAppData%\Microsoft\TeamsMeetingAddin\<version>\x64\Microsoft.Teams.AddinLoader.dll"
```
4. Launch Teams first, sign in, and then launch Outlook.

#### Step 5: Investigate Licensing and Policies (2 minutes)
- Verify in Microsoft 365 Admin Center that the user has an active Teams service plan assigned.
- In Teams Admin Center (`admin.teams.microsoft.com`), verify **Meeting policies** -> ensure "Allow the Outlook add-in" is toggled **On**.

---

### 3. Root Cause Analysis

| Possible Root Cause | Recommended Investigation |
|---|---|
| Outlook disabled slow-loading COM add-in | Check File -> Slow and Disabled COM Add-ins |
| `LoadBehavior` registry key set to 0 or 2 | Inspect registry `TeamsAddin.FastConnect` |
| Teams desktop client not running prior to Outlook launch | Launch order check (Teams must start first) |
| Missing Teams license or policy restriction | Check M365 Admin Center and Teams Admin meeting policy |
| User running 32-bit Outlook with 64-bit Teams add-in mismatch | Verify bitness in Outlook File -> Account -> About |

---

### 4. Resolution and Validation
- Enable the COM add-in and set `LoadBehavior` to `3`.
- Re-register the add-in DLL if missing.
- Open Outlook Calendar, click **New Meeting**, and verify the **Teams Meeting** button appears on the ribbon and inserts a valid meeting link and phone bridge into the invitation body.

---

### 5. ITSM Ticket Resolution Notes

**Incident Summary:** Teams meeting scheduling option is missing from the Outlook ribbon.

**Category:** M365 / Outlook / Teams Integration.

**Troubleshooting Performed:** Reviewed Outlook version, Teams sign-in, add-in configuration, licensing, and relevant policies.

**Root Cause:** Pending Outlook and Teams integration diagnostics.

**Resolution:** Document the successful add-in, application, or configuration correction.

**Validation:** Confirm that a Teams meeting can be created through Outlook and the meeting link is generated successfully.

**Status:** Open until scheduling functionality is restored.

---

### 6. Sample Interview Answer
First, I would classify this as a Microsoft 365 issue involving Outlook and Teams integration.
I would check whether the employee is using Classic Outlook or the New Outlook, as New Outlook handles Teams integration natively in the cloud, whereas Classic Outlook relies on a COM add-in.
For Classic Outlook, I would navigate to File -> Options -> Add-ins and check whether the Teams Meeting Add-in was disabled or marked inactive by Outlook's performance monitor.
If it unchecks itself, I would verify that the `LoadBehavior` registry value is set to 3.
If missing entirely, I would re-register the `Microsoft.Teams.AddinLoader.dll` using `regsvr32`.
Finally, I would launch Teams first, then launch Outlook, create a test calendar invite, and verify the Teams meeting button generates the link correctly.

#### Key Interview Takeaway
**Classic Outlook requires the Teams COM add-in to load with `LoadBehavior = 3` and requires Teams to be running and authenticated before Outlook launches.**
