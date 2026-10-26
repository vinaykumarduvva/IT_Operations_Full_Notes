# Incident Case 1: Outlook Repeated Password Prompts and Modern Authentication Loop

Follows the [Troubleshooting Documentation Standard](../Troubleshooting_Standards.md).

---

## 1. Incident Summary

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

## 2. Troubleshooting Procedure

### Step 1: Isolate Account vs. Client using Outlook on the Web (2 minutes)

The first step in any M365 desktop client issue is determining whether the problem lies with the user's account/tenant or the local Windows application.

1. Ask the user to open a private browser window (e.g., Microsoft Edge InPrivate) and navigate to `https://outlook.office.com`.
2. Have the user sign in with their corporate email and password, completing the Microsoft Authenticator / MFA prompt.
3. Observe the outcome:
   - **User can sign in and send/receive emails in OWA:** The account is active, the password is correct, and the mailbox is healthy. The issue is isolated to the local device, cached credentials, or the Outlook desktop client.
   - **Sign-in fails in OWA:** The issue is account-level (e.g., expired password, account locked out in Entra ID / Active Directory, Conditional Access policy blocking access, or MFA device desynchronization). Escalate or resolve at the identity layer first.

**Expected outcome:** Immediately isolate whether troubleshooting should focus on the desktop client or user identity.

### Step 2: Check Account Status and Multi-Factor Authentication (2 minutes)

If OWA works, perform quick administrative and account-level verification:

1. Check whether the user recently changed their domain or Microsoft 365 password. If changed on another device, cached credentials on the laptop may be sending stale authentication attempts.
2. Verify if the user receives an Authenticator push notification or if the prompt fails before triggering MFA.
3. Check the Microsoft Entra admin center (`entra.microsoft.com`) sign-in logs for the user to see if Conditional Access policies are flagging the device as non-compliant or requiring a compliant/hybrid Azure AD joined device.

### Step 3: Clear Stale Windows Credentials and Modern Auth Tokens (3 minutes)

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

### Step 4: Test Outlook in Safe Mode and Check Add-ins (2 minutes)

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

### Step 5: Verify Exchange Connection Status and Profile (3 minutes)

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

## 3. Root Cause Analysis

In modern Microsoft 365 environments, authentication relies on OAuth 2.0 / Modern Authentication (ADAL/MSAL) and the Windows Web Account Manager (WAM). Common root causes include:

| Root Cause | Evidence / Diagnostic Indicator |
|---|---|
| Stale Windows Credentials | Password was changed recently; Generic Credentials in Credential Manager contain old password hashes. |
| Corrupted WAM Identity Token | Identity tokens in `%LocalAppData%\Packages\Microsoft.AAD.BrokerPlugin_cw5n1h2txyewy` or token cache become invalidated. |
| Conditional Access Block | Entra ID sign-in logs show `Failure` with error code `53000` (Device not compliant) or `50076` (MFA requirement). |
| Conflicting Add-ins | Outlook connects cleanly in `outlook.exe /safe` but fails during normal launch. |
| Corrupted Outlook Mail Profile | Connection Status fails to reach Exchange Online endpoints or Autodiscover returns cached XML errors. |

---

## 4. Resolution and Validation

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

## 5. Sample ITSM Ticket Notes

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

## 6. Sample Interview Answer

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

### Key Interview Takeaways

1. **Always test OWA first:** Demonstrates systematic triage by immediately separating cloud identity from endpoint client issues.
2. **Understand Modern Authentication:** Demonstrates knowledge of modern enterprise M365 infrastructure (OAuth 2.0, tokens, MFA, and Credential Manager vs. basic legacy authentication).
3. **Validate before closing:** Confirm the status bar says "Connected", send a test message, and restart the app to verify persistent resolution.
