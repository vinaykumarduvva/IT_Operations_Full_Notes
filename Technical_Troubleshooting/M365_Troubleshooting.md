# M365 Incident Scenarios & Troubleshooting Guide

Follows the [Troubleshooting Documentation Standard](../Troubleshooting_Standards.md).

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
