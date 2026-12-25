# Real-Time IT Administrator Troubleshooting Training

> 📌 **Training Overview**
> - **Target Role:** Prudent Technologies — IT Administrator (**L1 Fundamentals → Advanced L2 Troubleshooting**)
> - **Simulated Company:** VK Technologies
> - **How to Use This Guide:** Don't just read straight through—treat each case like a live support call. Read the ticket, make your own guess at each **Quick Check**, and click the expandable toggles (`▶`) to test your reasoning step by step.
> - **Curriculum Order:** Complete the **Microsoft 365 ecosystem** (M365, Entra ID, Intune, Defender) first, then move on to **Networking** and infrastructure modules.

**Quick Jump:** [Roadmap](#complete-troubleshooting-roadmap) · [M365 Syllabus (0/34)](#module-1-microsoft-365-troubleshooting) · [7-Step Method](#standard-troubleshooting-methodology) · [Case 01](#case-01-outlook-desktop-application-is-not-opening) · [Case 02](#case-02-outlook-is-unable-to-send-or-receive-emails) · [Case 03](#case-03-outlook-repeatedly-asks-for-a-password) · [Case 04](#case-04-outlook-displays-disconnected-or-cannot-connect-to-exchange-online)

---

## Complete Troubleshooting Roadmap

<details>
<summary>🗺️ View Full 12-Module Training Roadmap (Click to expand)</summary>

- [ ] **01 · Microsoft 365 Administration** — Outlook, Exchange Online, Teams, OneDrive, SharePoint, groups, and licensing *(Active Now)*
- [ ] **02 · Microsoft Entra ID** — Authentication, MFA, SSO, Conditional Access, and device identities *(Upcoming)*
- [ ] **03 · Microsoft Intune and Autopilot** — Enrollment, compliance, application deployment, and configuration policies *(Upcoming)*
- [ ] **04 · Microsoft Defender and Patch Management** — Endpoint security, malware incidents, and failed updates *(Upcoming)*
- [ ] **05 · Networking** — TCP/IP, VLANs, subnetting, switching, routing, DNS, DHCP, and IPAM *(Upcoming)*
- [ ] **06 · Firewalls and VPN** — Access rules, CFS, NAT, PAT, and remote connectivity *(Upcoming)*
- [ ] **07 · Windows Server and Active Directory** — Domain joins, user accounts, GPO, permissions, and server roles *(Upcoming)*
- [ ] **08 · Windows Endpoint Troubleshooting** — Hardware, software, boot failures, and remote support *(Upcoming)*
- [ ] **09 · Virtualization** — Hyper-V, VMware, vSphere, storage, and virtual networking *(Upcoming)*
- [ ] **10 · Cloud Infrastructure** — Azure, AWS, virtual machines, storage, networking, and hybrid infrastructure *(Upcoming)*
- [ ] **11 · Linux and macOS** — Operating system administration and connectivity troubleshooting *(Upcoming)*
- [ ] **12 · Enterprise IT Operations** — Monitoring, incident management, documentation, and business continuity *(Upcoming)*

</details>

---

## Module 1: Microsoft 365 Troubleshooting

### Training Levels

| Level | Difficulty | Focus |
| :--- | :--- | :--- |
| **Level 1** | Beginner | Common employee issues and basic diagnostics |
| **Level 2** | Intermediate | Administrator-side troubleshooting |
| **Level 3** | Advanced | Complex service, policy, and integration issues |
| **Level 4** | Enterprise Scenarios | Multiple affected services, escalations, and major incidents |

### Microsoft 365 Case Syllabus

> **Progress Tracker:** `0 / 34` cases mastered *(check off each box as you complete the case and pass its quiz)*

<details open>
<summary>🟢 Level 1: Basic Troubleshooting (0/12 completed)</summary>

- [ ] [Case 01: Outlook not opening](#case-01-outlook-desktop-application-is-not-opening)
- [ ] [Case 02: Outlook not sending or receiving emails](#case-02-outlook-is-unable-to-send-or-receive-emails)
- [ ] [Case 03: Outlook repeatedly asking for a password](#case-03-outlook-repeatedly-asks-for-a-password)
- [ ] [Case 04: Outlook displays Disconnected or Cannot connect to Exchange Online](#case-04-outlook-displays-disconnected-or-cannot-connect-to-exchange-online)
- [ ] Case 05: Outlook profile corruption, OST sync & Autodiscover
- [ ] Case 06: Microsoft 365 password reset
- [ ] Case 07: Office activation failure
- [ ] Case 08: Teams sign-in failure
- [ ] Case 09: Teams microphone and camera issues
- [ ] Case 10: OneDrive not syncing
- [ ] Case 11: SharePoint access denied
- [ ] Case 12: Missing Microsoft 365 license

</details>

<details>
<summary>🟡 Level 2: Intermediate Troubleshooting (0/12 completed)</summary>

- [ ] Case 13: Corrupted Outlook profile
- [ ] Case 14: OST file synchronization issues
- [ ] Case 15: Shared mailbox not appearing
- [ ] Case 16: Send As and Send on Behalf permissions
- [ ] Case 17: Distribution group email delivery failure
- [ ] Case 18: Exchange Online message trace
- [ ] Case 19: Emails going to junk or quarantine
- [ ] Case 20: Teams meeting and screen-sharing issues
- [ ] Case 21: OneDrive synchronization conflicts
- [ ] Case 22: SharePoint external sharing failure
- [ ] Case 23: Microsoft 365 Group membership issues
- [ ] Case 24: Microsoft 365 application installation failure

</details>

<details>
<summary>🔴 Level 3: Advanced Troubleshooting (0/10 completed)</summary>

- [ ] Case 25: Exchange Online mail flow rule issues
- [ ] Case 26: SPF, DKIM and DMARC failures
- [ ] Case 27: External email delivery and NDR errors
- [ ] Case 28: Exchange Online connector issues
- [ ] Case 29: Mailbox delegation and calendar permissions
- [ ] Case 30: Retention policies and deleted email recovery
- [ ] Case 31: Microsoft 365 dynamic group membership
- [ ] Case 32: Hybrid Exchange mail flow issues
- [ ] Case 33: Microsoft 365 service integration failure
- [ ] Case 34: Organization-wide Microsoft 365 outage

</details>

### Standard Troubleshooting Methodology

Every incident in this training follows the same 7-step framework:

1. **Gather information** — Understand the user's issue and symptoms.
2. **Identify scope** — Check whether one user, multiple users, or the entire organization is affected.
3. **Isolate the issue** — Narrow down whether the cause is the device, application, network, identity, or cloud service.
4. **Diagnose** — Use admin tools, commands, and logs to pinpoint the exact cause.
5. **Resolve** — Apply an approved fix with minimal user disruption.
6. **Validate** — Confirm end-to-end service works before closing.
7. **Document** — Record the root cause, fix, and preventive action in the ticket.

---

## Cases

### Case 01: Outlook Desktop Application Is Not Opening

`Level 1 · Beginner` | `L1 Support` | `Application Troubleshooting` | `Classic Outlook (Windows 11)`

#### Incident Ticket: `INC0001001`

| Ticket Detail | Value |
| :--- | :--- |
| **Status** | 🟡 Open (Remote Support) |
| **Reported By** | Rahul Sharma (Human Resources) |
| **Device / OS** | `VK-HR-LT001` · Windows 11 Enterprise |
| **Application** | Classic Microsoft Outlook |
| **Category / Priority** | Microsoft 365 · P3 - Medium *(illustrative)* |

> 💬 **Rahul's Message:**
> *"Good morning, IT team. I am unable to open Outlook on my office laptop. Whenever I click the Outlook icon, nothing happens. I need to access my emails for an upcoming meeting. Could you please help me?"*

---

#### Step 1: Gather Information & Check Scope

**Why this step:** Never jump straight into reinstalling apps or resetting passwords. First, check *what changed*, *who is affected*, and *whether other apps work*.

Check off the questions you would ask Rahul on the call:

- [ ] When did the issue start, and was it working yesterday?
- [ ] Do you see any error messages or pop-ups?
- [ ] Is your internet connection working?
- [ ] Are other Microsoft 365 apps (Teams, Word, Excel) working?
- [ ] Are you using Classic Outlook or New Outlook?
- [ ] Are any coworkers experiencing the same issue?
- [ ] Were any updates or new programs installed recently?

<details>
<summary>📞 Click to Simulate Rahul's Answers & Initial Assessment</summary>

| Question | Rahul's Response |
| :--- | :--- |
| When did it start? | This morning |
| Working yesterday? | Yes |
| Any error message? | No |
| Internet working? | Yes |
| Teams, Word, Excel working? | Yes |
| Other employees affected? | No |
| Recent updates or software? | Not aware of any |

> 📌 **Initial Assessment:** Because other apps and coworkers are unaffected, the issue appears isolated to **Classic Outlook on a single laptop (`VK-HR-LT001`)**.

</details>

---

#### Step 2: Give an Immediate Workaround & Isolate the Problem

**Why this step:** Rahul has a meeting soon, so getting him back into his inbox is urgent. Better yet, testing **Outlook on the web** doubles as a diagnostic test—it shows whether the problem is his account/cloud service or just his desktop app.

Ask Rahul to sign in at [Outlook on the web (`https://outlook.office.com`)](https://outlook.office.com) using his corporate credentials.

> 💭 **Quick Check:** *If Outlook Web opens and sends mail normally, can you rule out a password issue, missing license, or Microsoft 365 outage?*

<details>
<summary>🌐 Click to View Outlook Web Test Results</summary>

| Test | Result |
| :--- | :--- |
| Microsoft 365 sign-in (authentication) | ✅ Working |
| Outlook Web access | ✅ Working |
| Sending & receiving emails on the web | ✅ Working |
| Outlook desktop app | ❌ Not opening |

> 💡 **What This Proves:** Rahul's account, password, license, and Exchange mailbox are all healthy. Focus 100% on the **local Outlook desktop application**—do **not** reset his password or touch his license.

</details>

---

#### Step 3: Check Task Manager for a Stuck Process

**Why this step:** Often when clicking Outlook does nothing, a previous `OUTLOOK.EXE` process is frozen in the background, silently blocking a new window from launching.

Guide Rahul to press `Ctrl + Shift + Esc` to open **Task Manager** and check for **Microsoft Outlook** (`OUTLOOK.EXE`):

```text
Simulated Task Manager — Processes
--------------------------------------------------------
Name                 CPU        Memory
--------------------------------------------------------
Microsoft Teams      1.2%       480 MB
Microsoft Edge       0.5%       320 MB
Microsoft Outlook    0%         210 MB   <-- Stuck / idle
Microsoft Word       0%         180 MB
```

> ⚠️ **Safety Rule:** Always ask the user's permission before ending an app process—forcing it closed can lose unsaved email drafts.

<details>
<summary>🖥️ Click to End OUTLOOK.EXE and Test Relaunch</summary>

**Action:** With Rahul's approval, end `Microsoft Outlook` in Task Manager and click the Outlook icon again.

**Result:** ❌ **Outlook still fails to open.**

A hung background process wasn't the root cause—next, test whether an add-in is crashing Outlook at startup.

</details>

---

#### Step 4: Launch Classic Outlook in Safe Mode

**Why this step:** **Safe Mode** starts Classic Outlook without loading add-ins or custom startup settings. Think of it as a clean diagnostic boot for Outlook.

Press `Win + R` to open the **Run** dialog and run:

```text
outlook.exe /safe
```

> 💭 **Quick Check:** *If Outlook opens normally in Safe Mode, what is the most likely culprit?*

<details>
<summary>🛡️ Click to Launch Safe Mode and View Result</summary>

**Result:** ✅ **Outlook opens successfully in Safe Mode!**

> 💡 **What This Proves:** The core Outlook program and mailbox profile work fine. A **faulty COM add-in or startup customization** is blocking normal startup.

</details>

---

#### Step 5: Isolate the Faulty COM Add-in

**Why this step:** Now that we know an add-in is breaking startup, we need to disable non-essential add-ins and test them one by one to find the exact culprit.

Inside Outlook (running in Safe Mode), go to:

`File` → `Options` → `Add-ins` → `Manage: COM Add-ins` → `Go`

**Simulated COM Add-ins Window (Currently Enabled):**

```text
COM Add-ins
-------------------------------------------------
[✓] Microsoft Teams Meeting Add-in
[✓] Microsoft Exchange Add-in
[✓] Microsoft SharePoint Server Colleague Import Add-in
[✓] Third-party PDF Add-in
```

**Isolation Steps:**
1. Uncheck non-essential, approved add-ins, click **OK**, and restart Outlook normally.
2. Once Outlook opens, re-enable add-ins **one at a time**, restarting Outlook after each one until it fails again.

> 🛑 **Important Caution:** Never disable mandatory security add-ins without explicit authorization.

<details>
<summary>🔎 Click to Run Add-in Isolation Tests & Reveal Root Cause</summary>

| Add-in Configuration Tested | Normal Startup Status |
| :--- | :--- |
| All testable add-ins disabled | ✅ Opens normally |
| Microsoft Exchange Add-in only | ✅ Opens normally |
| Microsoft Teams Meeting Add-in added | ✅ Opens normally |
| SharePoint Colleague Import Add-in added | ✅ Opens normally |
| **Third-party PDF Add-in** added | ❌ **Fails to open** |

> 🎯 **Root Cause Identified:** A faulty **Third-party PDF COM add-in** is crashing Classic Outlook during normal startup.

</details>

---

#### Step 6: Apply the Approved Resolution

Now that the culprit is confirmed:

1. Keep the faulty **Third-party PDF add-in** disabled (with proper approval).
2. Check with software/vendor management whether an **updated, compatible version** of the PDF add-in is available.
3. Restart Classic Outlook normally and confirm Rahul can open his inbox and calendar.

---

#### Step 7: Plan B — What If Safe Mode Also Failed?

Sometimes Safe Mode won't open either. When that happens, work through these supported fixes from **least disruptive → most disruptive**:

| Order | Action | What It Fixes |
| :---: | :--- | :--- |
| **1** | **Reset navigation pane** (`outlook.exe /resetnavpane`) | Fixes corrupted sidebar/folder pane layout settings |
| **2** | **Check Microsoft 365 updates** | Applies Microsoft patches for known startup bugs |
| **3** | **Check Windows Event Viewer** | Shows crash logs and exact failing `.dll` modules |
| **4** | **Create a new Outlook profile** | Fixes corrupted user profile settings |
| **5** | **Run Quick Repair** | Repairs damaged local Office files without internet |
| **6** | **Run Online Repair** | Performs a full re-download and repair of Office |
| **7** | **Reinstall Microsoft 365 Apps** | Last resort if all repairs fail |

<details>
<summary>🧰 Click to Expand Exact Commands & UI Paths for Plan B</summary>

1. **Reset navigation pane:** Press `Win + R` and run:
   ```text
   outlook.exe /resetnavpane
   ```

2. **Check Event Viewer:** Open `Event Viewer` → `Windows Logs` → `Application` and look for `Error` events from `Outlook` or `Application Error`.

3. **Create a new Outlook profile:**
   - Open `Control Panel` → `Mail (Microsoft Outlook)` → `Show Profiles` → `Add`.
   - Set up the user's account in the new profile and **verify it works before deleting the old profile**.
   - ⚠️ Always back up or preserve local `.pst` files and any unsynchronized local data first.

4. **Repair Microsoft 365 Apps:**
   - Open `Settings` → `Apps` → `Installed apps` → `Microsoft 365` → `Modify`.
   - Run **Quick Repair** first (fast, minimal impact).
   - Run **Online Repair** only if Quick Repair fails—and **notify the user first**, as it causes downtime.

</details>

---

#### Step 8: Validate End-to-End Resolution

Never close a ticket just because the window opened. Verify **all 7 checks** with Rahul (`0 / 7` checked):

- [ ] Outlook opens normally (without `/safe`)
- [ ] Mailbox folders synchronize properly
- [ ] Rahul can send a test email
- [ ] Rahul can receive a test email
- [ ] Calendar opens and loads events
- [ ] Outlook reopens cleanly after closing and restarting it
- [ ] Rahul confirms the issue is resolved

---

#### Step 9: Document the Ticket in ServiceNow

Try summarizing the root cause, fix, and preventive step in your own words, then check the completed ticket below.

<details>
<summary>📝 Click to View Completed ServiceNow Ticket (INC0001001 · Resolved)</summary>

| ServiceNow Field | Entry |
| :--- | :--- |
| **Ticket / Status** | `INC0001001` — 🟢 **Resolved** |
| **Short Description** | Microsoft Outlook desktop application fails to open. |
| **Workaround Provided** | Directed user to Outlook on the web (`https://outlook.office.com`) prior to meeting. |
| **Troubleshooting Performed** | Verified Outlook Web access, checked Task Manager for hung `OUTLOOK.EXE`, launched Outlook in Safe Mode (`outlook.exe /safe`), and tested COM add-ins individually. |
| **Root Cause** | Faulty third-party PDF COM add-in prevented Classic Outlook from starting. |
| **Resolution** | Disabled the faulty add-in with approval and restarted Outlook normally. |
| **Validation** | Confirmed normal startup, mailbox sync, send/receive test emails, calendar access, and user confirmation. |
| **Closure Category** | Application software / Add-in failure |
| **Preventive Action** | Review add-in compatibility and deploy an approved updated version where required. |

</details>

---

#### Visual Troubleshooting Decision Tree

Use this map as a quick mental checklist on live calls:

```mermaid
flowchart TD
    A["Rahul reports Outlook won't open"] --> B["Step 1: Gather info & check scope"]
    B --> C["Step 2: Test Outlook Web (Workaround)"]
    C --> D{"Web access working?"}
    D -- "No" --> E["Check internet, Entra ID auth, or M365 outage"]
    D -- "Yes" --> F["Account & mailbox OK -> Troubleshoot local app"]
    F --> G["Step 3: End hung OUTLOOK.EXE in Task Manager"]
    G --> H{"Opens normally?"}
    H -- "Yes" --> Z["Step 8-9: Validate & Document in ServiceNow"]
    H -- "No" --> I["Step 4: Run outlook.exe /safe"]
    I --> J{"Opens in Safe Mode?"}
    J -- "Yes" --> K["Step 5: Disable non-essential COM add-ins & test 1-by-1"]
    K --> L["Step 6: Disable faulty add-in / check for update"]
    L --> Z
    J -- "No" --> M["Step 7 Plan B: Reset nav pane -> Updates / Event Viewer -> New profile -> Quick/Online Repair"]
    M --> Z
```

---

#### Interview Practice Mode

**Interviewer:** *"A user reports that Outlook is not opening. How would you troubleshoot the issue remotely?"*

> 🎯 **Structure Hint (Practice saying these 5 steps out loud before clicking):**
> 1. Gather info & scope → 2. Test Outlook Web (workaround + isolation) → 3. Check Task Manager → 4. Safe Mode (`outlook.exe /safe`) & COM Add-ins → 5. Plan B (Profile / Event Viewer / Repair) + Validate & Document.

<details>
<summary>🎙️ Click to Reveal Sample Interview-Ready Answer</summary>

> "First, I would gather information from the user, check for error messages, identify recent system changes, and determine whether the issue affects a single user or multiple users.
>
> Next, I would verify internet connectivity and ask the employee to access Outlook on the web. If the web version works, I know authentication and the mailbox are healthy, so I would focus on the local desktop application.
>
> I would check Task Manager for unresponsive `OUTLOOK.EXE` processes and restart the application with the user's approval.
>
> If the issue persists, I would launch Outlook in Safe Mode using `outlook.exe /safe`. If Outlook opens successfully, I would disable non-essential COM add-ins and test them individually to isolate the faulty add-in.
>
> If Safe Mode fails, I would check the Outlook profile, application event logs, and Microsoft 365 installation, starting with Quick Repair before Online Repair if needed.
>
> Finally, I would verify that Outlook opens normally, test sending and receiving emails, confirm with the user, and document the root cause and resolution in ServiceNow."

</details>

---

#### Case 01: Knowledge Check (7 Questions)

Pick your answer for each question, then expand **Check Answer** to verify your reasoning:

**1. What should you do first when a user says Outlook is not opening?**

- [ ] A. Reinstall Microsoft 365 immediately
- [ ] B. Gather information and identify the scope
- [ ] C. Reset the employee's password

<details>
<summary>💡 Check Answer 1</summary>

- **Correct:** **B — Gather information and identify the scope**
- **Why:** Always understand symptoms, recent changes, and whether others are affected before making changes.

</details>

**2. Outlook on the web works, but Outlook Desktop does not. What should you investigate first?**

- [ ] A. Local desktop application
- [ ] B. Organization-wide Exchange outage
- [ ] C. Missing mailbox license

<details>
<summary>💡 Check Answer 2</summary>

- **Correct:** **A — Local desktop application**
- **Why:** Successful web access proves the account, license, authentication, and Exchange service are working.

</details>

**3. Which command launches Classic Outlook in Safe Mode?**

- [ ] A. `outlook.exe /repair`
- [ ] B. `outlook.exe /reset`
- [ ] C. `outlook.exe /safe`

<details>
<summary>💡 Check Answer 3</summary>

- **Correct:** **C — `outlook.exe /safe`**
- **Why:** Safe Mode starts Classic Outlook without normal add-ins or startup customizations.

</details>

**4. Outlook opens successfully in Safe Mode. What is the most likely cause?**

- [ ] A. DHCP failure
- [ ] B. Problematic Outlook add-in
- [ ] C. Expired domain name

<details>
<summary>💡 Check Answer 4</summary>

- **Correct:** **B — Problematic Outlook add-in**
- **Why:** Since Outlook runs cleanly without add-ins, a faulty COM add-in or startup customization is likely crashing normal startup.

</details>

**5. Which Microsoft 365 repair option should you generally attempt first?**

- [ ] A. Quick Repair
- [ ] B. Online Repair
- [ ] C. Reinstall Windows

<details>
<summary>💡 Check Answer 5</summary>

- **Correct:** **A — Quick Repair**
- **Why:** Always start with the faster, less disruptive supported repair option before trying Online Repair.

</details>

**6. What should you do before deleting an old Outlook profile?**

- [ ] A. Disable Microsoft Defender
- [ ] B. Preserve local data and verify the replacement profile works
- [ ] C. Remove the user's Microsoft 365 license

<details>
<summary>💡 Check Answer 6</summary>

- **Correct:** **B — Preserve local data and verify the replacement profile works**
- **Why:** Protect local `.pst` files and any unsynchronized mail, and make sure the new profile works properly first.

</details>

**7. What must you verify before closing the ServiceNow ticket?**

- [ ] A. Only that Outlook opens
- [ ] B. Only that Windows starts
- [ ] C. Normal Outlook startup, email/calendar functionality, and user confirmation

<details>
<summary>💡 Check Answer 7</summary>

- **Correct:** **C — Normal Outlook startup, email/calendar functionality, and user confirmation**
- **Why:** Confirming the app opens isn't enough—validate that full business functionality is restored and the user agrees.

</details>

---

### Case 02: Outlook Is Unable to Send or Receive Emails

`Level 1 · Beginner` | `L1 Support` | `Outlook & Exchange Online` | `Classic Outlook (Windows 11)`

> 🎯 **Learning Objective:** Distinguish between **Outlook desktop application** issues, **Exchange Online** mailbox problems, **network connectivity** failures, and **email delivery** issues.

#### Incident Ticket: `INC0001002`

| Ticket Detail | Value |
| :--- | :--- |
| **Status** | 🟡 Open (Remote Support) |
| **Organization** | VK Technologies |
| **Reported By** | Priya Sharma (Finance) |
| **Device / OS** | `VK-FIN-LT002` · Windows 11 Enterprise |
| **Application** | Classic Microsoft Outlook |
| **Email Account** | `priya@vktechnologies.com` |
| **Category / Priority** | Microsoft 365 / Exchange Online · P3 - Medium *(illustrative)* |

> 💬 **Priya's Message:**
> *"Good morning, IT team. Since this morning, I have been unable to send or receive emails through Outlook. All outgoing emails are getting stuck in the Outbox, and I am not receiving any new messages. I need to send an important financial report to my manager. Please help me resolve this issue."*

---

#### How Outlook Email Communication Works

Before jumping into fixes, understand the chain between **Outlook** and **Exchange Online**. A failure in any component below can break sending, receiving, or synchronization:

```mermaid
flowchart LR
    OL["Classic Outlook<br/>(Email Client)"] --> NET["DNS & Internet<br/>(HTTPS TCP 443)"]
    NET --> ENT["Microsoft Entra ID<br/>(Auth & Session Token)"]
    ENT --> EXO["Exchange Online<br/>(Cloud Mailbox & Mail Flow)"]
    EXO --> EOP["EOP & Defender for Office 365<br/>(Spam Filtering & Threat Protection)"]
```

| Component | Responsibility |
| :--- | :--- |
| **Outlook** | Email client (local UI, OST cache, Outbox, Send/Receive) |
| **Exchange Online** | Cloud mailbox and mail flow service |
| **Microsoft Entra ID** | Authentication, MFA, Conditional Access, and session tokens |
| **DNS** | Service hostname resolution (`outlook.office365.com`) |
| **Internet** | Network connectivity to Microsoft 365 cloud endpoints |
| **Microsoft Defender for Office 365** | Email threat protection and quarantine |
| **Exchange Online Protection (EOP)** | Spam filtering and inbound/outbound mail protection |

<details>
<summary>🗂️ View Possible Root Causes (Investigate Simplest & Least Disruptive First)</summary>

| Possible Root Cause | Affected Functionality |
| :--- | :--- |
| **Outlook Work Offline enabled** | Sending and receiving |
| **Internet connectivity failure** | Sending and receiving |
| **Authentication failure** | Sending and receiving |
| **Expired or invalid session token** | Mailbox connectivity |
| **Full mailbox storage** | Sending or both |
| **Large attachment** | Sending |
| **Corrupted Outlook profile** | Sending and receiving |
| **OST synchronization issue** | Desktop mailbox synchronization |
| **Missing Exchange Online license** | Mailbox access |
| **Exchange Online service outage** | Multiple users |
| **Mail flow rule** | Specific messages |
| **Spam or quarantine policy** | Receiving specific messages |
| **Incorrect DNS records** | External mail flow |

</details>

---

#### Step 1: Gather Information & Check Scope

**Why this step:** Confirm when the problem started, whether Outlook opens, where outgoing messages sit, and whether colleagues are affected before changing any settings.

Check off the questions you would ask Priya on the call:

- [ ] When did the issue start?
- [ ] Can you open Outlook?
- [ ] Are you receiving any error messages?
- [ ] Where are outgoing emails located?
- [ ] Can you access previously received emails?
- [ ] Is Microsoft Teams working?
- [ ] Is your internet connection working?
- [ ] Are other employees affected?
- [ ] Have you recently changed your password?

<details>
<summary>📞 Click to Simulate Priya's Responses & Initial Assessment</summary>

| Question | Priya's Response |
| :--- | :--- |
| When did the issue start? | This morning |
| Can you open Outlook? | Yes |
| Are you receiving any error messages? | No |
| Where are outgoing emails located? | Outbox |
| Can you access previously received emails? | Yes |
| Is Microsoft Teams working? | Yes |
| Is your internet connection working? | Yes |
| Are other employees affected? | No |
| Have you recently changed your password? | No |

> 📌 **Initial Assessment:** The issue appears isolated to **one employee (`VK-FIN-LT002`)**. Outlook opens normally, and cached mail is readable, but **mailbox synchronization is not occurring**.

</details>

---

#### Step 2: Verify Network Connectivity

Connect to Priya's laptop using an approved remote support tool (e.g., Remote Help or BeyondTrust) and run read-only network diagnostics:

> **Read-only:** Run these commands to verify IP configuration, gateway reachability, DNS resolution, and HTTPS (`TCP/443`) access to Exchange Online.

```powershell
# 1. Check IP, Gateway, and DNS configuration
ipconfig /all

# 2. Test local gateway reachability
ping 192.168.40.1

# 3. Verify DNS resolution for Exchange Online
nslookup outlook.office365.com

# 4. Test HTTPS port 443 connectivity
Test-NetConnection outlook.office365.com -Port 443
```

<details>
<summary>🌐 Click to View Simulated Command Outputs & Network Assessment</summary>

```text
Windows IP Configuration
   Host Name . . . . . . . . . . . . : VK-FIN-LT002
   DHCP Enabled. . . . . . . . . . . : Yes
   IPv4 Address. . . . . . . . . . . : 192.168.40.55
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 192.168.40.1
   DHCP Server . . . . . . . . . . . : 192.168.10.20
   DNS Servers . . . . . . . . . . . : 192.168.10.10
```

```text
ComputerName     : outlook.office365.com
RemotePort       : 443
InterfaceAlias   : Wi-Fi
SourceAddress    : 192.168.40.55
TcpTestSucceeded : True
```

| Network Test | Result |
| :--- | :--- |
| IP address assignment | ✅ Successful |
| Default gateway connectivity | ✅ Successful |
| DNS resolution | ✅ Successful |
| HTTPS port 443 connectivity | ✅ Successful |
| Internet browsing | ✅ Working |

> 💡 **Conclusion:** Basic network connectivity to Microsoft 365 is healthy. *(Note: Successful TCP connectivity alone does not prove Outlook authentication and synchronization are working.)*

</details>

---

#### Step 3: Test Outlook on the Web (Workaround + Isolation)

Ask Priya to open [Outlook on the web (`https://outlook.office.com`)](https://outlook.office.com), sign in, send a test email to an internal colleague, and ask the colleague to reply.

> 💭 **Quick Check:** *If Priya can send and receive emails in Outlook on the web, what can you immediately rule out?*

<details>
<summary>🧪 Click to View Outlook on the Web Test Results</summary>

| Test | Result |
| :--- | :--- |
| Corporate authentication (Entra ID) | ✅ Working |
| Cloud mailbox access | ✅ Working |
| Sending emails (OWA) | ✅ Working |
| Receiving emails (OWA) | ✅ Working |
| Outlook desktop synchronization | ❌ Failed |

> 💡 **What This Proves:** Exchange Online mailbox health, licensing, and cloud mail flow are all working. The fault is isolated to the **Outlook desktop client** or its connection/authentication state.
>
> **Immediate Workaround:** Have Priya send her urgent financial report using Outlook on the web—and check that the same report is not still queued in the desktop **Outbox** to avoid sending duplicates later.

</details>

---

#### Step 4: Check the Classic Outlook Connection Status Bar

Look at the bottom status bar of Classic Outlook to identify its exact connection state:

| Status Bar Indicator | Meaning |
| :--- | :--- |
| `Connected to: Microsoft Exchange` | Outlook is connected to the mail service |
| `Working Offline` | Outlook is intentionally operating without a server connection |
| `Disconnected` | Outlook cannot establish or maintain a server connection |
| `Trying to connect...` | Outlook is attempting to establish connectivity |
| `Need Password` | Outlook requires user authentication |

> 💭 **Quick Check:** *When Classic Outlook shows `Working Offline`, can messages in the Outbox reach Exchange Online?*

<details>
<summary>🖥️ Click to Inspect Priya's Outlook Status Bar Simulation</summary>

```text
Microsoft Outlook — [Outbox - priya@vktechnologies.com]
----------------------------------------------------------------------
File | Home | [Send / Receive] | Folder | View
  --> [Work Offline] (Highlighted / Active)
----------------------------------------------------------------------
Folders:
  Inbox
  Drafts
  Sent Items
  Outbox (3)  <-- Selected:
      1. Monthly Finance Report
      2. Invoice Confirmation
      3. Team Meeting Update
  Deleted Items
----------------------------------------------------------------------
Status Bar:  Items: 3                    [ Working Offline ]
```

> 🎯 **Diagnostic Finding:** Priya's Outlook status bar displays **`Working Offline`**. When Classic Outlook is in Work Offline mode, it cannot synchronize messages with Exchange Online until offline mode is turned off.

</details>

---

#### Step 5: Disable Work Offline and Verify Sync

Navigate in Classic Outlook to:

`Send / Receive` → `Work Offline` *(click to toggle OFF)*

If synchronization does not start automatically, press `F9` or click **Send/Receive All Folders**.

<details>
<summary>⚡ Click to Simulate Disabling Work Offline & View Before/After Results</summary>

```text
Interactive Outlook Lab — VK-FIN-LT002
----------------------------------------------------------------------
Action      : Work Offline -> Disabled -> Send/Receive triggered
Outbox      : 0 pending emails
Inbox       : 129 items (4 new emails received)
Status Bar  : Connected to: Microsoft Exchange
Result      : Mailbox synchronization successful. Incident resolved.
```

| Functionality | Before | After |
| :--- | :---: | :---: |
| **Outlook connection** | ❌ Working Offline | ✅ Connected to Microsoft Exchange |
| **Outbox pending emails** | `3` | `0` |
| **Sending emails** | ❌ Failed | ✅ Working |
| **Receiving emails** | ❌ Failed | ✅ Working |
| **Mailbox synchronization** | ❌ Failed | ✅ Working |

> 🎯 **Confirmed Root Cause:** **Work Offline** mode was enabled in Classic Outlook, preventing synchronization with Exchange Online.

</details>

---

#### Step 6: Plan B — What If Outlook Still Cannot Send or Receive?

In live IT operations, you must know what to check if `Working Offline` is **not** the cause. Expand each scenario below:

<details>
<summary>📎 Scenario A: Emails Stuck in the Outbox (Oversized Attachment)</summary>

1. Open the **Outbox** folder and inspect the stuck email and attachment size.
2. Temporarily enable **Work Offline** if needed to stop repeated send loops.
3. Move the stuck message to **Drafts** when accessible.
4. Remove or reduce the attachment, or share the file via an approved **OneDrive / SharePoint** link (verifying the recipient has access permissions).
5. Disable **Work Offline** and resend the email.

- **Possible Root Cause:** Message size exceeds the organization's configured Exchange Online limit.

</details>

<details>
<summary>💾 Scenario B: Mailbox Storage Is Full (Quota Reached)</summary>

Exchange Online enforces tiered quotas that warn users, block sending, or block both sending and receiving *(illustrative 50 GB mailbox example: warning at `49 GB`, prohibit send at `49.5 GB`, prohibit send/receive at `50 GB`; actual quotas depend on licensing and configuration)*.

**Admin Console Check:**
- `Exchange Admin Center` (`https://admin.exchange.microsoft.com`) → `Recipients` → `Mailboxes` → Select user → Review usage and quotas.

**Exchange Online PowerShell Check (Read-only):**

```powershell
Connect-ExchangeOnline

# Check current mailbox size and item count
Get-EXOMailboxStatistics -Identity "priya@vktechnologies.com" |
    Select-Object DisplayName, TotalItemSize, ItemCount

# Check configured quota thresholds
Get-Mailbox -Identity "priya@vktechnologies.com" |
    Select-Object IssueWarningQuota, ProhibitSendQuota, ProhibitSendReceiveQuota
```

**Safe Resolution:** Archive older mail, enable **Online Archiving** if licensed, remove unnecessary items with user approval, or review license capacity. **Never** permanently delete business-critical mail or bypass retention policies to free space.

</details>

<details>
<summary>🔑 Scenario C: Outlook Displays "Need Password" (Auth / Token Issue)</summary>

1. Verify whether the user can sign in to **Outlook on the web**.
2. Check if the password expired or recently changed, and verify **MFA** prompts work.
3. Inspect **Microsoft Entra Admin Center** (`https://entra.microsoft.com`) → `Monitoring & health` → `Sign-in logs` for detailed failure reasons:

| Error Code | Common Meaning |
| :--- | :--- |
| `AADSTS50126` | Invalid username or password |
| `AADSTS50053` | Account lockout or blocked sign-in |
| `AADSTS50076` | MFA required |
| `AADSTS53003` | Access blocked by Conditional Access |

- **Possible Root Cause:** Cached authentication token expired or Conditional Access / MFA requires re-authentication *(covered in depth in **Case 03**)*.

</details>

<details>
<summary>🗂️ Scenario D: Corrupted Outlook Desktop Profile</summary>

If Outlook on the web works and offline/auth/quota checks pass, test a clean Outlook profile:

`Control Panel` → `Mail (Microsoft Outlook)` → `Show Profiles` → `Add`

> ⚠️ **Safety Rule:** Always verify the new profile works and preserve any local `.pst` files and unsynchronized items **before** deleting the original profile.

</details>

<details>
<summary>🪪 Scenario E: Missing Exchange Online License</summary>

Navigate to **Microsoft 365 Admin Center** (`https://admin.microsoft.com`) → `Users` → `Active users` → Select employee → `Licenses and apps`.

Verify an appropriate Microsoft 365 or Exchange Online license is assigned and the **Exchange Online** service plan checkbox is enabled; restore the approved license/plan and verify mailbox access.

</details>

<details>
<summary>🚨 Scenario F: Multiple Employees Cannot Send or Receive (Tenant / Service Outage)</summary>

Navigate to **Microsoft 365 Admin Center** → `Health` → `Service health`:

```text
Simulated Microsoft 365 Service Health Dashboard
--------------------------------------------------------
Exchange Online       : ⚠️ Service degradation
Microsoft Teams       : ✅ Healthy
SharePoint Online     : ✅ Healthy
OneDrive for Business : ✅ Healthy
Microsoft Entra ID    : ✅ Healthy
```

If a service incident is confirmed, communicate with affected users, follow the major incident process, and monitor restoration. **Avoid** resetting passwords, recreating Outlook profiles, or reinstalling Office across multiple devices.

</details>

---

#### Step 7: Deep Dive — Message Trace in Exchange Online

**Message Trace** tracks email messages processed by Exchange Online so administrators can confirm whether Exchange received, delivered, delayed, quarantined, or rejected a message.

- **Admin Path:** `Exchange Admin Center` → `Mail flow` → `Message trace` → `Start a trace`
- **Illustrative Search:** Sender `priya@vktechnologies.com` · Recipient `manager@vktechnologies.com` · Time range `Last 24 hours` · Status `All` · Direction `All`

**Simulated Message Trace Results & Status Guide:**

| Subject | Recipient | Status | Meaning & Next Action |
| :--- | :--- | :---: | :--- |
| `Monthly Finance Report` | Manager | **Delivered** | Delivered per trace; check recipient rules/folders |
| `Invoice Confirmation` | Accounts | **Delivered** | Delivered per trace |
| `Vendor Payment Details` | External vendor | **Failed** | Review error details and Non-Delivery Report (NDR) |
| `Purchase Order` | Procurement | **Pending** | Still retrying; check delays and retry status |
| *(Any filtered mail)* | *(Recipient)* | **Quarantined / Spam** | Review Defender quarantine or EOP spam policies |

**Exchange Online PowerShell Command (Read-only):**

```powershell
# Requires Exchange Online permissions and supported ExchangeOnlineManagement module
Get-MessageTraceV2 `
    -SenderAddress "priya@vktechnologies.com" `
    -StartDate (Get-Date).AddDays(-1) `
    -EndDate (Get-Date)
```

> 🎯 **Important Interview Point:** If an email is stuck in the local Outlook **Outbox** because **Work Offline** is enabled, it has **never reached Exchange Online**—so there will be **no matching Message Trace entry**!

---

#### Visual Troubleshooting Decision Tree (Case 02)

```mermaid
flowchart TD
    A["Priya reports Outlook cannot send/receive"] --> B["Step 1: Gather info & check scope"]
    B --> C{"Multiple users affected?"}
    C -- "Yes" --> D["Check M365 Service Health & shared network"]
    C -- "No" --> E["Step 2: Check IP, Ping Gateway, DNS & TCP 443"]
    E --> F{"Network & 443 OK?"}
    F -- "No" --> G["Fix Wi-Fi / LAN / DNS / Firewall"]
    F -- "Yes" --> H["Step 3: Test Outlook on the web (Workaround)"]
    H --> I{"OWA works?"}
    I -- "No" --> J["Check Mailbox Quota, M365 License, Entra Sign-in Logs, Service Health"]
    I -- "Yes" --> K["Step 4: Check Classic Outlook Status Bar"]
    K --> L{"Status bar state?"}
    L -- "Working Offline" --> M["Step 5: Disable Work Offline + F9 Sync"]
    L -- "Need Password" --> N["Check password, MFA, Conditional Access (Case 03)"]
    L -- "Connected but Outbox stuck" --> O["Check attachment size -> Drafts / OneDrive link or new profile"]
    M --> P["Verify delivery / Message Trace & Document in ServiceNow"]
    J --> P
    N --> P
    O --> P
```

---

#### Administration Tools & Commands Reference (Case 02)

<details>
<summary>🧰 Click to Expand Tools & Commands Used in Case 02</summary>

| Tool | Purpose |
| :--- | :--- |
| **Outlook Desktop** | Inspect Outbox, connection status bar, and sync |
| **Outlook on the web (OWA)** | Isolate desktop app vs. Exchange Online cloud issues |
| **Microsoft 365 Admin Center** | Check licenses and Service Health |
| **Exchange Admin Center** | Check mailbox storage quotas and Message Trace |
| **Microsoft Entra Admin Center** | Review sign-in logs and Conditional Access |
| **Microsoft Defender Portal** | Inspect email quarantine and threat policies |
| **PowerShell** | Network (`Test-NetConnection`) and Exchange Online diagnostics |
| **Windows Event Viewer** | Inspect Application and System error logs (`eventvwr.msc`) |
| **Remote Help / BeyondTrust** | Authorized remote troubleshooting |
| **ServiceNow** | Incident tracking and documentation |

| Command | Purpose |
| :--- | :--- |
| `ipconfig /all` | Check IP, gateway, and DNS configuration |
| `ping <gateway>` | Test basic network reachability |
| `nslookup outlook.office365.com` | Test DNS hostname resolution |
| `Test-NetConnection outlook.office365.com -Port 443` | Test TCP 443 HTTPS connectivity |
| `outlook.exe /safe` | Launch Classic Outlook in Safe Mode |
| `Connect-ExchangeOnline` | Connect to Exchange Online PowerShell |
| `Get-EXOMailboxStatistics` | Check mailbox usage and item count |
| `Get-Mailbox` | Review mailbox quota configuration |
| `Get-MessageTraceV2` | Investigate cloud email delivery |
| `eventvwr.msc` | Open Windows Event Viewer |

</details>

---

#### Step 8: Validate End-to-End Resolution

Confirm **all 8 verification checks** before closing `INC0001002` (`0 / 8` checked):

- [ ] Outlook status bar shows **Connected to: Microsoft Exchange**
- [ ] Pending Outbox emails have cleared and sent without duplicates
- [ ] Employee can send an internal test email
- [ ] Employee can receive an internal test email
- [ ] Authorized external email delivery works if required
- [ ] Outlook folders synchronize properly
- [ ] Outlook continues working after closing and reopening the app
- [ ] Employee confirms normal email functionality

---

#### Step 9: Document the Ticket in ServiceNow

<details>
<summary>📝 Click to View Completed ServiceNow Ticket (INC0001002 · Resolved)</summary>

| ServiceNow Field | Entry |
| :--- | :--- |
| **Ticket / Status** | `INC0001002` — 🟢 **Resolved** |
| **Caller / CI** | Priya Sharma · `VK-FIN-LT002` |
| **Assignment Group** | IT Service Desk - L1 |
| **Category / Subcategory** | Software / Microsoft Outlook · Priority `P3 - Medium` (Impact `3 - Low`, Urgency `2 - Medium`) |
| **Resolution Time** | 15 minutes *(simulated)* |
| **Short Description** | User unable to send and receive emails through Outlook desktop. |
| **Workaround** | Outlook on the web provided during troubleshooting. |
| **Work Notes** | Contacted user; verified `ipconfig /all`, gateway ping, DNS, and HTTPS port 443; confirmed send/receive worked on Outlook on the web; found `Working Offline` enabled; disabled Work Offline and validated mailbox sync and test mail delivery. |
| **Root Cause** | Outlook Work Offline mode was enabled, preventing mailbox synchronization with Exchange Online. |
| **Resolution Notes** | Disabled Work Offline mode, verified pending Outbox messages cleared, and confirmed bidirectional send/receive. |
| **Closure Code** | Solved - Configuration corrected |
| **Preventive Action** | Educated employee on checking Outlook status bar and disabling Work Offline mode. |

</details>

---

#### Interview Practice Mode (Case 02)

**Interviewer:** *"How would you troubleshoot if a user is unable to send or receive emails through Outlook?"*

<details>
<summary>🎙️ Click to Reveal Sample Interview-Ready Answer</summary>

> "First, I would gather information from the employee to understand when the issue started, whether there are any error messages, whether emails are stuck in the Outbox, and whether the problem affects one or multiple users.
>
> Next, I would verify internet connectivity, DNS resolution, and TCP port 443 connectivity to Microsoft 365 services.
>
> I would then ask the employee to sign in to Outlook on the web and test sending and receiving emails. This isolates whether the issue is inside the Outlook desktop client or Exchange Online.
>
> If Outlook on the web works, I would check the desktop client's status bar, Work Offline mode, Outbox attachments, authentication session (`Need Password`), and Outlook profile.
>
> If Outlook on the web also fails, I would check mailbox storage quotas, Exchange Online licensing, Entra ID sign-in logs, and Microsoft 365 Service Health. For specific message delivery failures, I would run a Message Trace in the Exchange Admin Center and review NDRs or Defender quarantine.
>
> Finally, I would verify bidirectional email delivery, confirm with the user, and document the root cause and resolution in ServiceNow."

</details>

<details>
<summary>💬 Expand 12 Expected Follow-Up Interview Questions</summary>

| Question | Concise Answer |
| :--- | :--- |
| What is Exchange Online? | Microsoft's cloud-based email and mailbox service. |
| Difference between Outlook and Exchange? | Outlook is the email client; Exchange provides mailbox and mail flow services. |
| What is OWA? | Outlook on the web (formerly Outlook Web App). |
| What is the Outbox? | A folder holding outgoing messages that have not yet finished sending. |
| What is Work Offline? | A Classic Outlook mode that pauses server synchronization. |
| Which port does modern Outlook use with Exchange Online? | **TCP 443** over HTTPS. |
| What is Message Trace? | An Exchange Online tool for tracking messages processed by the service. |
| What is an NDR? | A **Non-Delivery Report** explaining why email delivery failed. |
| What is an OST file? | An offline Outlook data file (`.ost`) that caches Exchange mailbox data locally. |
| What is a PST file? | A personal storage file (`.pst`) containing locally stored emails/items. |
| What happens when mailbox storage is full? | Sending—or both sending and receiving—is blocked depending on the quota hit. |
| What if multiple employees report the same issue? | Check Microsoft 365 Service Health, shared network dependencies, and major incident procedures. |

</details>

---

#### Case 02: Knowledge Check (10 Questions)

Answer each question before expanding **Check Answer**:

**1. An employee cannot send or receive emails. What should you do first?**

- [ ] A. Reinstall Outlook
- [ ] B. Gather information and identify the scope
- [ ] C. Delete the OST file

<details>
<summary>💡 Check Answer 1</summary>

- **Correct:** **B — Gather information and identify the scope**
- **Why:** Establish symptoms, whether Outbox messages are stuck, and whether multiple users are impacted before changing anything.

</details>

**2. Outlook on the web works, but Outlook desktop cannot synchronize. Where should you focus first?**

- [ ] A. Public MX records
- [ ] B. Organization-wide Exchange Online outage
- [ ] C. Outlook desktop connectivity and configuration

<details>
<summary>💡 Check Answer 2</summary>

- **Correct:** **C — Outlook desktop connectivity and configuration**
- **Why:** Working web mail proves Exchange Online, licensing, and the mailbox itself are operational.

</details>

**3. Which Outlook status indicates that offline mode is enabled?**

- [ ] A. `Working Offline`
- [ ] B. `Connected to Microsoft Exchange`
- [ ] C. `Need Password`

<details>
<summary>💡 Check Answer 3</summary>

- **Correct:** **A — `Working Offline`**

</details>

**4. Where can you disable Work Offline in Classic Outlook?**

- [ ] A. `File` → `Office Account`
- [ ] B. `Send/Receive` → `Work Offline`
- [ ] C. `View` → `Folder Pane`

<details>
<summary>💡 Check Answer 4</summary>

- **Correct:** **B — `Send/Receive` → `Work Offline`**

</details>

**5. Which command tests TCP connectivity to Exchange Online over HTTPS?**

- [ ] A. `gpupdate /force`
- [ ] B. `ipconfig /flushdns`
- [ ] C. `Test-NetConnection outlook.office365.com -Port 443`

<details>
<summary>💡 Check Answer 5</summary>

- **Correct:** **C — `Test-NetConnection outlook.office365.com -Port 443`**

</details>

**6. Which administration tool tracks whether an email has been delivered or rejected?**

- [ ] A. Message Trace
- [ ] B. Intune Autopilot
- [ ] C. Active Directory Users and Computers

<details>
<summary>💡 Check Answer 6</summary>

- **Correct:** **A — Message Trace**

</details>

**7. A message is stuck locally in the Outbox and never reaches Exchange Online. What might Message Trace show?**

- [ ] A. Always `Delivered`
- [ ] B. No matching message record
- [ ] C. Always `Quarantined`

<details>
<summary>💡 Check Answer 7</summary>

- **Correct:** **B — No matching message record**
- **Why:** Exchange Online only logs messages that actually reach the cloud service.

</details>

**8. A mailbox reaches its `ProhibitSendReceiveQuota`. What happens?**

- [ ] A. Only Teams stops working
- [ ] B. The user's password expires
- [ ] C. Sending and receiving emails are restricted

<details>
<summary>💡 Check Answer 8</summary>

- **Correct:** **C — Sending and receiving emails are restricted**

</details>

**9. Several departments suddenly cannot access email. What should you investigate?**

- [ ] A. Microsoft 365 Service Health and shared network dependencies
- [ ] B. Recreate every Outlook profile
- [ ] C. Reset all employee passwords

<details>
<summary>💡 Check Answer 9</summary>

- **Correct:** **A — Microsoft 365 Service Health and shared network dependencies**

</details>

**10. What is the final step before closing the incident?**

- [ ] A. Uninstall Outlook
- [ ] B. Validate sending, receiving, and user confirmation, then document
- [ ] C. Delete all emails from the Outbox

<details>
<summary>💡 Check Answer 10</summary>

- **Correct:** **B — Validate sending, receiving, and user confirmation, then document**

</details>

---

#### Practical Interview Challenge (Think Ahead)

> 🧠 **Scenario Prompt:**
> *"I can receive emails from everyone, but whenever I send an email to an external customer, it fails. However, I can send emails to internal employees without any problems."*

<details>
<summary>🧭 Click for Investigation Focus Areas (Self-Check)</summary>

Because Outlook desktop connectivity and internal delivery already work, focus on **external mail flow**:
1. Inspect the exact **Non-Delivery Report (NDR)** error code returned to the sender.
2. Run **Exchange Online Message Trace** for the failed external recipients.
3. Check **Exchange mail flow rules (Transport Rules)** or outbound connector restrictions.
4. Review **Microsoft Defender for Office 365 Outbound Spam / Anti-phishing policies**, **SPF/DKIM/DMARC** authentication, and whether the recipient domain or user account hit an external sending restriction.

</details>

---

### Case 03: Outlook Repeatedly Asks for a Password

`Level 1–2 · Beginner to Intermediate` | `Microsoft 365 · Outlook · Entra ID Authentication` | `Classic Outlook (Windows 11)`

> 🎯 **Learning Objective:** Identify whether repeated password prompts stem from the **user account**, **Microsoft Entra ID authentication/MFA/Conditional Access**, the **Windows device/broker (WAM & Credential Manager)**, or the **Outlook client**, before resetting anything.

#### Incident Ticket: `INC0001003`

| Ticket Detail | Value |
| :--- | :--- |
| **Status** | 🟡 Open (Remote Support) |
| **Organization** | VK Technologies |
| **Reported By** | Priya Sharma (Finance) |
| **Device / OS** | `VK-FIN-LT002` · Windows 11 Enterprise |
| **Application** | Classic Microsoft Outlook |
| **Email Account** | `priya@vktechnologies.com` |
| **Identity Provider** | Microsoft Entra ID |
| **Priority** | P3 - Medium *(illustrative)* |

> 💬 **Priya's Message:**
> *"Whenever I open Outlook, it asks me to enter my password. I enter the correct password, and Outlook works for a few minutes, but then it asks for the password again. This keeps happening throughout the day."*

---

#### How Modern Microsoft 365 Authentication Works

Outlook does not normally transmit your raw password to Exchange Online on every sync. Modern Microsoft 365 authentication uses **OAuth 2.0** access/refresh tokens, often brokered on Windows by **Web Account Manager (WAM)**.

```mermaid
flowchart LR
    OL["1. Outlook Desktop<br/>(Requests Mailbox Access)"] --> WAM["2. Windows Broker (WAM)<br/>(Work Account & Tokens)"]
    WAM --> ENT["3. Microsoft Entra ID<br/>(Identity, MFA & Conditional Access)"]
    ENT --> TOK["4. Access & Refresh Tokens<br/>(Issued per Policy)"]
    TOK --> EXO["5. Exchange Online<br/>(Mailbox Connected)"]
```

<details>
<summary>📖 Expand Key Authentication Terminology & 10 Possible Root Causes</summary>

| Term | Meaning |
| :--- | :--- |
| **Authentication** | Verifying who the user is |
| **Authorization** | Determining which resources the user can access |
| **OAuth 2.0** | Token-based authorization framework used by Microsoft 365 apps |
| **Access token** | Short-lived token used to access a resource (e.g., Exchange Online) |
| **Refresh token** | Longer-lived token used to obtain new access tokens, subject to policy |
| **WAM** | Windows Web Account Manager, brokering Windows work-account authentication |
| **MFA** | Additional verification beyond the password |
| **Conditional Access** | Policies evaluating conditions (user, device, location, risk) before granting access |
| **PRT** | Primary Refresh Token, enabling SSO on supported Microsoft Entra joined/hybrid devices |

| Possible Root Cause | What Happens |
| :--- | :--- |
| **Old cached credentials** | Outlook retries sign-in using outdated stored credentials |
| **Expired or invalid session** | Outlook requires re-authentication |
| **MFA failure** | Additional verification step is not completed |
| **Conditional Access policy** | Device or sign-in fails compliance or policy requirements |
| **Account locked or disabled** | Entra ID rejects authentication |
| **Device registration issue** | Device trust or PRT issuance fails |
| **WAM authentication issue** | Windows broker cannot supply work-account tokens properly |
| **Corrupted Outlook profile** | Outlook fails to maintain its mailbox connection |
| **Outdated Office installation** | Client bug or compatibility defect breaks modern auth |
| **Suspicious sign-in / risk policy** | Access restricted by Entra ID Protection risk controls |

</details>

---

#### Step 1: Gather Information & Check Scope

Check off the initial triage questions to establish scope before changing credentials or settings:

- [ ] Can you sign in successfully at Outlook on the web?
- [ ] Does the prompt appear only in Outlook, or in other Microsoft 365 apps (Teams, Word)?
- [ ] Did you recently change your password?
- [ ] Are you receiving MFA prompts/notifications?
- [ ] Does the issue occur on another device?
- [ ] Are other employees experiencing the same prompt?
- [ ] Were any Conditional Access or security policies recently updated?

<details>
<summary>📞 Click to Simulate Priya's Answers & Initial Assessment</summary>

| Question | Simulated Response |
| :--- | :--- |
| Can you access Outlook on the web? | Yes |
| Is your password correct? | Yes |
| Did you recently change your password? | **Yes, yesterday** |
| Does the issue happen only in Outlook? | Yes |
| Does Teams work? | Yes |
| Are you receiving MFA prompts? | No, not every time |
| Are other employees affected? | No |
| Does the prompt appear after restarting Outlook? | Yes |

> 📌 **Initial Assessment:** Isolated to **one user's Outlook desktop app**. Yesterday's password change strongly suggests **stale cached credentials** or a token mismatch.

</details>

---

#### Step 2: Test Outlook on the Web (`https://outlook.office.com`)

Ask Priya to open [Outlook on the web](https://outlook.office.com), sign in with her current password, complete MFA if prompted, and verify mail access works without repeated credential prompts.

<details>
<summary>🌐 Click to View Browser vs. Desktop Isolation Results</summary>

| Test | Result |
| :--- | :---: |
| Outlook on the web | ✅ Working |
| Microsoft Teams | ✅ Working |
| Outlook desktop | ❌ Repeated password prompts |

> 💡 **Conclusion:** Browser authentication and mailbox access are healthy, pointing directly toward a **desktop-specific authentication issue**—though we still confirm via Entra sign-in logs.

</details>

---

#### Step 3: Inspect Microsoft Entra ID Sign-In Logs

Open [Microsoft Entra admin center](https://entra.microsoft.com) → `Entra ID` → `Monitoring & health` → `Sign-in logs`.

- **Filter by:** User `priya@vktechnologies.com` · Date `Today` · Status `Failure` · Application `Microsoft Office / Exchange Online`
- **Inspect tabs:** `Basic info`, `Authentication details`, `Conditional Access`, `Device info`, `Location & IP`, and `Failure reason`

<details>
<summary>📊 Click to View Simulated Entra Sign-In Log & 7 Common AADSTS Error Codes</summary>

```text
Simulated Entra ID Sign-In Event (Illustrative)
--------------------------------------------------------
User               : priya@vktechnologies.com
Application        : Microsoft Office
Device             : VK-FIN-LT002
Location           : Hyderabad, India
Status             : Failure
Authentication     : Password authentication
Failure Reason     : Invalid stored credentials
Conditional Access : Not Applied / Not the cause
```

| Error Code | Meaning | What to Investigate |
| :--- | :--- | :--- |
| `AADSTS50126` | Invalid username or password | Current password and stale cached credentials |
| `AADSTS500121` | MFA verification not completed | MFA method and user response |
| `AADSTS50058` | Sign-in not completed | Incomplete authentication flow |
| `AADSTS70046` | Session expired or re-auth failed | Session lifetime and Conditional Access rules |
| `AADSTS53000` | Device is not compliant | Intune device compliance state |
| `AADSTS53001` | Device not domain joined as required | Device registration and join status |
| `AADSTS53003` | Access blocked by Conditional Access | Applied policy and grant requirements |

> 💡 **Key Rule:** Do not assume every password prompt means a wrong password—check the exact `AADSTS` error and failure detail first.

</details>

---

#### Step 4: Review Account, MFA & Conditional Access Policies

1. **Account & MFA:** In [Microsoft Entra admin center](https://entra.microsoft.com) → `Users` → `All users` → Select user → verify account enabled state, lockouts/risk state, and registered MFA methods.
   > 🔒 **Security Rule:** Never ask an employee to share their password, MFA code, or push approval with IT support.
2. **Conditional Access:** Navigate to `Entra ID` → `Protection` → `Conditional Access` → `Policies` (or inspect the `Conditional Access` tab inside the failed sign-in event and use the **What If** tool).

<details>
<summary>🛡️ Click to View Example Corporate Conditional Access Policy & Safety Rule</summary>

| Policy Setting | Example Configuration (VK Technologies) |
| :--- | :--- |
| **Target Users** | All employees |
| **Target Cloud App** | Exchange Online |
| **Device Requirement** | Must be **Intune compliant** |
| **Authentication** | **MFA required** |
| **Access Decision** | Grant if requirements met |

If Priya's laptop falls out of Intune compliance, Outlook can fail to obtain tokens even when her password is right. **Never disable a Conditional Access policy** just to make Outlook work—fix the failing device compliance or policy requirement through approved change control.

</details>

---

#### Step 5: Inspect & Clean Stale Windows Saved Credentials

When Entra sign-in logs confirm failed password/credential attempts and the user recently changed their password, check **Windows Credential Manager**:

Press `Win + R` and run:

```text
control /name Microsoft.CredentialManager
```

Select **Windows Credentials** and review entries tied to `Microsoft Office`, `Outlook`, `Microsoft 365`, or `priya@vktechnologies.com`.

<details>
<summary>🧹 Click for Safe Credential Cleanup Procedure & WAM Caveat</summary>

1. Close **Outlook, Teams, Word**, and all other Office apps.
2. Open **Credential Manager** → **Windows Credentials**.
3. Remove **only** the outdated stale entries associated with the affected Microsoft 365 work account (per support procedure).
4. Restart the computer if required.
5. Reopen Outlook, sign in with the current password, and complete MFA.
6. Confirm Outlook stays connected without re-prompting.

> ⚠️ **Important Caution:**
> - **Never** wipe all stored credentials on a laptop—unrelated VPN, Wi-Fi, and line-of-business credentials will break.
> - Modern M365 clients rely heavily on **WAM**; if clearing legacy Credential Manager entries doesn't stop prompts, investigate the Windows work-account/WAM state rather than manually deleting registry keys or Windows identity packages. *(See also Microsoft Q&A reference on [Office 365 credential prompts](https://learn.microsoft.com/en-us/answers/questions/5741279/my-works-office-365-credentials-are-not-connecting).)*

</details>

---

#### Step 6: Check Work Account, Safe Mode, Profile & Office Updates (Plan B)

If stale Credential Manager entries are not the culprit, escalate systematically through these checks:

<details>
<summary>🧩 Click to Expand Steps 6A–6D (dsregcmd, Safe Mode, Profile Repair, Office Updates)</summary>

**6A. Windows Work Account & Device Registration (`dsregcmd`)**
- Open `Settings` → `Accounts` → `Access work or school` and verify the corporate account is connected.
- Run read-only diagnostics:
  ```powershell
  dsregcmd /status
  ```
- Inspect `AzureAdJoined : YES`, `DomainJoined : YES` *(or `NO` for Entra-joined)*, and `AzureAdPrt : YES` (Primary Refresh Token for SSO).
- ⚠️ **Safety Rule:** Never disconnect/rejoin a corporate device as an initial troubleshooting step—escalate device identity or PRT failures to the endpoint/identity admin.

**6B. Safe Mode (`outlook.exe /safe`)**
- Press `Win + R` → `outlook.exe /safe`. If prompts stop in Safe Mode, isolate COM add-ins (`File` → `Options` → `Add-ins` → `COM Add-ins` → `Go`). *(Applies to Classic Outlook only.)*

**6C. Repair or Test Outlook Profile**
- Try `File` → `Account Settings` → `Account Settings` → `Email` → `Repair`.
- Or create a test profile (`Control Panel` → `Mail (Microsoft Outlook)` → `Show Profiles` → `Add` → `Outlook-Test`). Never delete the old profile until the new profile works and local `.pst` data is preserved. *(See Microsoft's [Outlook profile repair guide](https://support.microsoft.com/en-us/outlook/fix-your-outlook-email-connection-by-repairing-your-profile).)*

**6D. Update or Repair Microsoft 365 Apps**
- `Outlook` → `File` → `Office Account` → `Update Options` → `Update Now`, restart, and if needed run **Quick Repair** (or **Online Repair** with user approval) via `Settings` → `Apps` → `Installed apps` → `Microsoft 365` → `Modify`.

</details>

---

#### Visual Troubleshooting Decision Tree (Case 03)

```mermaid
flowchart TD
    A["Outlook repeatedly asks for password"] --> B{"Can user sign in via<br/>Outlook on the web?"}
    B -- "No" --> C["Check Entra ID:<br/>Account status · MFA · Sign-in logs<br/>Conditional Access · Risk policies"]
    B -- "Yes" --> D["Check Entra sign-in logs & Desktop:<br/>Credential Manager · WAM/Work Account<br/>dsregcmd · Add-ins · Profile · Office updates"]
    C --> E["Identify exact failure reason / AADSTS code"]
    D --> E
    E --> F["Apply smallest approved fix & verify persistent sync"]
    F --> G["Document resolution in ServiceNow"]
```

---

#### Simulated Resolution, Tools & ServiceNow (`INC0001003`)

In Priya's `VK Technologies` scenario (`INC0001003`), Entra sign-in logs showed `Invalid stored credentials` caused by an outdated saved credential after yesterday's password change. Closing all Office apps, removing only the stale M365 credential entry from Windows Credential Manager, rebooting, and completing fresh sign-in + MFA resolved the loop permanently. *(Note: Always let Entra sign-in log evidence determine the real remediation in production.)*

<details>
<summary>🧰 Expand Tools, Portals & ServiceNow Ticket (INC0001003 · Resolved)</summary>

| Tool / Portal | Purpose |
| :--- | :--- |
| [Microsoft Entra admin center](https://entra.microsoft.com) | User identity, MFA status, Sign-in logs, Conditional Access |
| [Microsoft Intune admin center](https://intune.microsoft.com) | Device compliance and enrollment state |
| [Microsoft 365 admin center](https://admin.microsoft.com) | Licensing, active users, Service Health |
| [Outlook on the web](https://outlook.office.com) | Isolate desktop client vs. cloud authentication |
| `control /name Microsoft.CredentialManager` | Inspect/remove stale saved Windows credentials |
| `dsregcmd /status` | Verify Entra join state and Primary Refresh Token (PRT) |
| `Control Panel → Mail` / `eventvwr.msc` | Profile management and Windows application/system logs |

| ServiceNow Field | Entry |
| :--- | :--- |
| **Ticket / Status** | `INC0001003` — 🟢 **Resolved** |
| **Caller / CI** | Priya Sharma · `VK-FIN-LT002` (`P3 - Medium`, `20 min simulated`) |
| **Assignment Group** | IT Service Desk - L1 (`Software / Microsoft Outlook`) |
| **Short Description** | Outlook repeatedly prompts the user to enter Microsoft 365 credentials. |
| **Work Notes** | Verified OWA and Teams worked; inspected Entra sign-in logs confirming desktop-only failure; identified stale credential after recent password change; closed Office apps, removed stale credential entry, restarted, completed fresh auth + MFA, and verified persistent sync. |
| **Root Cause** | Outdated saved credential caused repeated authentication failures in Outlook desktop. |
| **Resolution / Closure** | `Solved - Configuration corrected` · Employee confirmed prompts stopped. |

</details>

---

#### Interview Practice Mode (Case 03)

**Interviewer:** *"How would you troubleshoot if Outlook repeatedly asks a user for their password?"*

<details>
<summary>🎙️ Click to Reveal Sample Interview-Ready Answer</summary>

> "First, I would confirm whether the prompt appears only in Outlook or across other Microsoft 365 apps, ask if the user recently changed their password, and test sign-in on Outlook on the web.
>
> If Outlook on the web works, I know the account works in the cloud, so I would inspect Microsoft Entra sign-in logs to check exact `AADSTS` error codes, MFA prompts, and Conditional Access evaluation.
>
> Next, I would verify the Windows work-account connection (`dsregcmd /status` and WAM) and inspect Credential Manager for stale credentials—removing only the outdated entry tied to that account if confirmed, then signing back in with MFA.
>
> If prompts persist, I would test Safe Mode (`outlook.exe /safe`), check Office updates, or test a clean Outlook profile—and confirm persistent connection before documenting in ServiceNow."

</details>

<details>
<summary>💬 Expand 10 Expected Follow-Up Interview Questions</summary>

| Interview Question | Key Answer |
| :--- | :--- |
| Does repeated prompting always mean a wrong password? | No—it can be caused by token expiry, MFA, Conditional Access, WAM, or client issues. |
| What is WAM? | Windows Web Account Manager, brokering Windows work-account authentication. |
| What is a PRT? | Primary Refresh Token, enabling SSO on eligible Entra-joined/hybrid devices. |
| What are access and refresh tokens? | Tokens used to access resources and renew access without constant password prompts, subject to policy. |
| Where do you check authentication failures? | Microsoft Entra ID **Sign-in logs**. |
| What is Conditional Access? | Identity-based policy engine evaluating conditions (device, location, MFA, risk) before granting access. |
| What is `AADSTS53000`? | Device is not compliant. |
| What is `AADSTS53003`? | Access blocked by Conditional Access. |
| Why test Outlook on the web? | To isolate desktop client/WAM/profile issues from cloud authentication and mailbox issues. |
| What if clearing Credential Manager doesn't help? | Investigate WAM/work-account state, Entra sign-in logs, MFA, Conditional Access, and the Outlook profile. |

</details>

---

#### Case 03: Knowledge Check (10 Questions)

**1. An employee enters the correct password, but Outlook keeps prompting. Does this always mean the password is incorrect?**

- [ ] A. Yes
- [ ] B. No, it could be a token or authentication issue
- [ ] C. It always means Exchange is down

<details>
<summary>💡 Check Answer 1</summary>

- **Correct:** **B — No, it could be a token or authentication issue**

</details>

**2. Which portal contains the Microsoft Entra sign-in logs?**

- [ ] A. Microsoft Intune
- [ ] B. Exchange Admin Center
- [ ] C. Microsoft Entra admin center

<details>
<summary>💡 Check Answer 2</summary>

- **Correct:** **C — Microsoft Entra admin center**

</details>

**3. What is the main purpose of Outlook on the web in this incident?**

- [ ] A. To distinguish desktop client issues from cloud-side issues
- [ ] B. To reset Windows
- [ ] C. To install Outlook add-ins

<details>
<summary>💡 Check Answer 3</summary>

- **Correct:** **A — To distinguish desktop client issues from cloud-side issues**

</details>

**4. What does `AADSTS53000` indicate?**

- [ ] A. Invalid password
- [ ] B. Device not compliant
- [ ] C. MFA completed

<details>
<summary>💡 Check Answer 4</summary>

- **Correct:** **B — Device not compliant**

</details>

**5. What is WAM?**

- [ ] A. Windows Web Account Manager
- [ ] B. Windows Application Manager
- [ ] C. Web Access Module

<details>
<summary>💡 Check Answer 5</summary>

- **Correct:** **A — Windows Web Account Manager**

</details>

**6. What should you inspect before changing Conditional Access policies?**

- [ ] A. Only the user's desktop wallpaper
- [ ] B. The applied policy and its sign-in failure details
- [ ] C. All users' passwords

<details>
<summary>💡 Check Answer 6</summary>

- **Correct:** **B — The applied policy and its sign-in failure details**

</details>

**7. What does `dsregcmd /status` help investigate?**

- [ ] A. Mailbox size
- [ ] B. Outlook attachment limits
- [ ] C. Windows device registration and SSO state

<details>
<summary>💡 Check Answer 7</summary>

- **Correct:** **C — Windows device registration and SSO state**

</details>

**8. What should you remove from Credential Manager?**

- [ ] A. Every saved credential
- [ ] B. Only the relevant outdated credentials, following support procedure
- [ ] C. All VPN and Wi-Fi credentials

<details>
<summary>💡 Check Answer 8</summary>

- **Correct:** **B — Only the relevant outdated credentials, following support procedure**

</details>

**9. If Outlook works in Safe Mode but not normal mode, what should you investigate?**

- [ ] A. Outlook add-ins
- [ ] B. The employee's salary
- [ ] C. The DHCP lease duration

<details>
<summary>💡 Check Answer 9</summary>

- **Correct:** **A — Outlook add-ins**

</details>

**10. What should happen before closing the ServiceNow incident?**

- [ ] A. Assume it is fixed after clearing credentials
- [ ] B. Delete the user's Outlook profile
- [ ] C. Verify persistent sign-in, mailbox functionality, and user confirmation

<details>
<summary>💡 Check Answer 10</summary>

- **Correct:** **C — Verify persistent sign-in, mailbox functionality, and user confirmation**

</details>

---

#### Practical Interview Challenge (Case 03)

> 🧠 **Scenario Prompt:**
> *"I can access Outlook on the web, but Outlook desktop keeps asking for my password. I entered my password several times, but the prompt continues. My laptop is also showing as Not Compliant in Company Portal."*

<details>
<summary>🧭 Click for Investigation Approach (Self-Check)</summary>

1. Do **not** assume the password is wrong or keep resetting it.
2. Open **Microsoft Entra admin center → Sign-in logs** to find the failed desktop sign-in event (`AADSTS53000` / Conditional Access failure).
3. Review the **Conditional Access** tab to identify the policy requiring device compliance.
4. Check **Microsoft Intune admin center** to find why the laptop is marked **Not Compliant** (e.g., BitLocker, OS patch level, defender/antivirus state) and remediate the compliance issue through the approved endpoint process.
5. **Never** disable Conditional Access just to restore Outlook access.

</details>

> 📚 **Case 03 References:** [Microsoft Entra sign-in troubleshooting](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-troubleshoot-sign-in-errors) · [Conditional Access troubleshooting](https://learn.microsoft.com/en-us/entra/identity/conditional-access/troubleshoot-conditional-access) · [Outlook profile repair](https://support.microsoft.com/en-us/outlook/fix-your-outlook-email-connection-by-repairing-your-profile)

---

### Case 04: Outlook Displays Disconnected or Cannot Connect to Exchange Online

`Level 1–2 · Beginner to Intermediate` | `Microsoft 365 · Outlook · Exchange Online Connectivity` | `Classic Outlook (Windows 11)`

> 🎯 **Learning Objective:** Pinpoint where a `Disconnected` / `Trying to connect...` failure occurs along the full path—from the **endpoint**, **VLAN/gateway**, **DNS**, **firewall/proxy**, and **Autodiscover** to **Exchange Online**—without guessing or breaking security rules.

#### Incident Ticket: `INC0001004`

| Ticket Detail | Value |
| :--- | :--- |
| **Status** | 🟡 Open (Remote Support) |
| **Organization** | VK Technologies |
| **Reported By** | Rahul Mehta (Human Resources) |
| **Device / OS** | `VK-HR-LT003` · Windows 11 Enterprise |
| **Application** | Classic Microsoft Outlook |
| **Email Account** | `rahul@vktechnologies.com` |
| **Service / Priority** | Exchange Online · P2 - High *(simulated)* |

> 💬 **Rahul's Message:**
> *"Outlook was working yesterday. Today, when I open it, the status bar says Disconnected. I cannot send or receive emails. I can browse websites and Microsoft Teams is working. I restarted Outlook, but the issue remains."*

---

#### Connection Statuses & Connectivity Architecture

First distinguish the connection status in Classic Outlook:

| Status Bar State | Meaning | First Direction |
| :--- | :--- | :--- |
| `Working Offline` | User/client intentionally set offline | Check `Send/Receive → Work Offline` |
| `Disconnected` | Cannot establish/maintain server connection | Investigate full network & endpoint path |
| `Trying to connect...` | Attempting connection without completing it | Investigate DNS, TCP 443, proxy, TLS, auth |
| `Connected to Microsoft Exchange` | Connected to Exchange Online mailbox | Healthy connection |

```mermaid
flowchart LR
    L["Employee Laptop<br/>(Outlook · Windows 11)"] --> LAN["Corporate LAN / Wi-Fi<br/>(VLAN · IP · Gateway · DNS)"]
    LAN --> FW["Firewall / Proxy<br/>(Outbound Allow-List · TLS)"]
    FW --> INET["Internet<br/>(DNS + TCP 443 HTTPS)"]
    INET --> M365["Microsoft 365<br/>(Autodiscover · Entra ID · Exchange Online)"]
```

<details>
<summary>🗺️ Expand Component Roles & 11 Possible Root Causes</summary>

| Component | Responsibility |
| :--- | :--- |
| **DNS** | Resolves Microsoft 365 service names (`outlook.office365.com`, `autodiscover`) |
| **Gateway** | Routes traffic outside the local subnet/VLAN |
| **Firewall** | Permits or denies outbound network connections (notably **TCP 443**) |
| **Proxy** | Forwards, filters, or inspects HTTPS application traffic |
| **TCP 443** | HTTPS transport required for Outlook & Autodiscover |
| **Autodiscover** | Helps Outlook locate mailbox server/endpoint settings |
| **Entra ID** | Handles authentication and token issuance |
| **Exchange Online** | Provides cloud mailbox and mail flow services |

| Possible Root Cause | Impact |
| :--- | :--- |
| **Work Offline enabled** | Outlook pauses synchronization |
| **Internet connectivity failure** | Cannot reach cloud endpoints |
| **DNS resolution problem** | Cannot resolve Exchange/Autodiscover names |
| **Firewall blocking TCP 443** | HTTPS connection fails |
| **Proxy misconfiguration / HTTP 407** | Client traffic blocked or auth fails |
| **TLS inspection issue** | Secure handshake breaks |
| **Incorrect Autodiscover DNS record** | Outlook cannot locate mailbox settings |
| **VPN or routing issue** | Traffic takes wrong network path |
| **Entra authentication failure** | Sign-in/token acquisition fails |
| **Exchange Online service incident** | Multiple users/tenants affected |
| **Corrupted Outlook profile** | Client cannot establish mailbox session |

</details>

---

#### Step 1: Identify Scope & Check Work Offline + Service Health

1. **Gather Scope:** Ask when it stopped, whether LAN/Wi-Fi/VPN is used, if web browsing/Teams/OWA work, whether coworkers are affected, and if any network/firewall changes occurred recently.
2. **Verify `Work Offline`:** Ensure `Outlook → Send/Receive → Work Offline` is **not** enabled and trigger `Send/Receive All Folders`.
3. **Check M365 Service Health:** Open [Microsoft 365 Admin Center](https://admin.microsoft.com) → `Health` → `Service health`.

<details>
<summary>🔎 Click to View Simulated Scope Findings & Service Health Dashboard</summary>

| Check | Simulated Finding |
| :--- | :--- |
| Affected employees | **4 employees in HR** |
| Other departments | Working normally |
| Outlook desktop | `Disconnected` |
| General internet & Microsoft Teams | ✅ Working |
| Outlook on the web (OWA) | ✅ Working |
| VPN | Not in use |
| Recent network change | **Firewall allow-list updated yesterday** |

```text
Simulated Microsoft 365 Service Health Dashboard
--------------------------------------------------------
Exchange Online       : ✅ Healthy
Microsoft Teams       : ✅ Healthy
Microsoft Entra ID    : ✅ Healthy
SharePoint Online     : ✅ Healthy
```

> 📌 **Key Clue:** Multiple users in **one department (HR)** fail while other departments and M365 Service Health are healthy—strongly pointing to a **VLAN-specific network, proxy, or firewall rule**!

</details>

---

#### Step 2: Check Network Config, DNS & TCP 443 Connectivity

Run read-only diagnostics on the affected laptop (`VK-HR-LT003`):

```powershell
# 1. Verify IP, VLAN subnet, gateway, and DNS servers
ipconfig /all

# 2. Test local gateway reachability
ping 192.168.30.1

# 3. Verify DNS resolution for Exchange Online
nslookup outlook.office365.com

# 4. Test direct HTTPS TCP 443 connectivity to Exchange Online & Autodiscover
Test-NetConnection outlook.office365.com -Port 443
Test-NetConnection autodiscover.outlook.com -Port 443

# 5. Control check against an ordinary Microsoft site
Test-NetConnection www.microsoft.com -Port 443
```

<details>
<summary>🌐 Click to View Simulated Network & TCP 443 Test Results</summary>

```text
Windows IP Configuration (VK-HR-LT003)
   DHCP Enabled    : Yes
   IPv4 Address    : 192.168.30.55
   Subnet Mask     : 255.255.255.0
   Default Gateway : 192.168.30.1
   DHCP Server     : 192.168.10.20
   DNS Server      : 192.168.10.10
```

```text
Test-NetConnection outlook.office365.com -Port 443
  ComputerName     : outlook.office365.com
  RemotePort       : 443
  InterfaceAlias   : Ethernet
  SourceAddress    : 192.168.30.55
  TcpTestSucceeded : False   <-- FAILED!

Test-NetConnection www.microsoft.com -Port 443
  ComputerName     : www.microsoft.com
  RemotePort       : 443
  InterfaceAlias   : Ethernet
  SourceAddress    : 192.168.30.55
  TcpTestSucceeded : True    <-- SUCCEEDED!
```

> 💡 **Interpretation:** General HTTPS browsing works, but `TCP 443` to `outlook.office365.com` fails from `192.168.30.55`. *(Caveat: `Test-NetConnection` tests direct TCP; if an explicit corporate proxy is required, also inspect Windows proxy and WinHTTP proxy settings + firewall/proxy logs.)*

</details>

---

#### Step 3: Check Proxy, Autodiscover DNS & Approved Network Comparison

1. **Proxy Settings:** Inspect `Settings → Network & Internet → Proxy` and run `netsh winhttp show proxy` (check firewall/proxy logs for blocked endpoints, HTTP `407`, TLS inspection drops, or IP pinning).
2. **Autodiscover DNS:** Verify `nslookup autodiscover.vktechnologies.com` (standard Exchange Online CNAME `autodiscover` → `autodiscover.outlook.com`; note hybrid Exchange may differ—never alter public DNS before confirming architecture).
3. **Network Comparison Test:** With authorization, test the same laptop on an approved alternative network (e.g., corporate test network or mobile hotspot).
4. **Dedicated Microsoft Connectivity Tools:**
   - [Microsoft 365 network connectivity test](https://connectivity.m365.cloud.microsoft) (run from office location)
   - [Microsoft Remote Connectivity Analyzer](https://testconnectivity.microsoft.com) (Exchange Online / Outlook connectivity & Autodiscover tests)

<details>
<summary>📡 Click to View Approved Hotspot Comparison & Autodiscover DNS Example</summary>

| Test | Office Network (`VLAN 30`) | Approved Hotspot |
| :--- | :---: | :---: |
| Internet browsing | ✅ Working | ✅ Working |
| DNS resolution | ✅ Working | ✅ Working |
| Exchange `TCP 443` | ❌ Failed | ✅ Working |
| Outlook desktop | ❌ Disconnected | ✅ Connected |

| DNS Record Field | Standard Exchange Online Value |
| :--- | :--- |
| **Type** | `CNAME` |
| **Host** | `autodiscover` |
| **Target** | `autodiscover.outlook.com` |
| **Purpose** | Outlook Autodiscover service discovery |

> 🎯 **Conclusion:** Because Outlook works immediately on the approved hotspot, the laptop and Outlook profile are healthy—the fault is inside the **office network path (firewall/proxy/VLAN)**!

</details>

---

#### Step 4: Inspect Firewall Logs, Remediate Safely & Verify

Check the corporate firewall logs with the network team, update the **approved outbound allow-list** using the maintained [Microsoft 365 IP address and URL web service](https://learn.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-ip-web-service) (never hardcode a single static IP or disable the firewall!), and verify end-to-end restoration.

<details>
<summary>🧱 Click to View Simulated Firewall Log Evidence & Post-Fix Verification</summary>

```text
Simulated Corporate Firewall Log
--------------------------------------------------------
Source VLAN      : VLAN 30 - HR
Source IP        : 192.168.30.55
Destination      : Exchange Online endpoint
Destination Port : TCP 443
Action           : Deny
Policy           : HR-Internet-Allow
Reason           : Destination not included in allow-list
```

**Post-Fix Verification Commands & Checks:**

```powershell
# Confirm Exchange Online TCP 443 now succeeds
Test-NetConnection outlook.office365.com -Port 443

# Flush local DNS cache if DNS records were also updated
ipconfig /flushdns
```

1. Close and reopen Classic Outlook; verify status bar reads **`Connected to: Microsoft Exchange`**.
2. Click **Send/Receive All Folders**.
3. Send an internal test email and an approved external test email, and confirm inbound sync works.
4. Confirm all 4 affected HR employees reconnect cleanly.

</details>

---

#### Step 5: Plan B — What If Network Tests Pass, Yet Outlook Remains Disconnected?

<details>
<summary>🧰 Expand Client & Auth Checklist + Diagnostic Commands</summary>

| Area | Action |
| :--- | :--- |
| **Authentication** | Inspect Entra sign-in logs (`Case 03`) |
| **Work Offline** | Verify disabled under `Send/Receive` |
| **Add-ins** | Test Safe Mode (`outlook.exe /safe`) |
| **Outlook Profile** | Create a test profile (`Control Panel → Mail`) |
| **Office Updates** | Install approved Microsoft 365 updates |
| **Device State** | Run `dsregcmd /status` |
| **Autodiscover / Path** | Run Remote Connectivity Analyzer & M365 Connectivity Test |

```powershell
nslookup autodiscover.vktechnologies.com
tracert outlook.office365.com
netsh winhttp show proxy
dsregcmd /status
outlook.exe /safe
```

> ⚠️ **Safety Rule:** Do not reset the Outlook profile or disconnect the Windows work account before confirming the network path and authentication state.

</details>

---

#### Visual Troubleshooting Decision Tree (Case 04)

```mermaid
flowchart TD
    A["Outlook displays Disconnected / Cannot connect"] --> B["Step 1: Check Scope, Work Offline & M365 Service Health"]
    B --> C{"Service Health incident?"}
    C -- "Yes" --> D["Follow major incident comms & monitor restoration"]
    C -- "No" --> E["Step 2: Check ipconfig, Ping Gateway, DNS & TCP 443"]
    E --> F{"TCP 443 to Exchange<br/>Online succeeds?"}
    F -- "No" --> G["Check Proxy, Autodiscover, Hotspot Comparison & Firewall Allow-List"]
    G --> H["Update approved M365 endpoint allow-list (never disable firewall)"]
    F -- "Yes" --> I["Check Entra Sign-In Logs, dsregcmd, Safe Mode & Profile"]
    H --> J["Retest TCP 443, Sync Outlook & Verify All Affected Users"]
    I --> J
    J --> K["Document Resolution in ServiceNow"]
```

---

#### Administration Tools, Links & ServiceNow (`INC0001004`)

<details>
<summary>🧰 Expand Tools, Microsoft Diagnostics & ServiceNow Ticket (INC0001004 · Resolved)</summary>

| Tool / Portal | Purpose |
| :--- | :--- |
| [Microsoft 365 Admin Center](https://admin.microsoft.com) | Check Exchange Online Service Health |
| [Microsoft Entra Admin Center](https://entra.microsoft.com) | Inspect authentication and sign-in events |
| [Microsoft 365 Connectivity Test](https://connectivity.m365.cloud.microsoft) | Test office network path, proxy, latency, and endpoints |
| [Remote Connectivity Analyzer](https://testconnectivity.microsoft.com) | Run Exchange Online & Autodiscover diagnostics |
| [Microsoft 365 IP/URL Web Service](https://learn.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-ip-web-service) | Authoritative Microsoft 365 endpoint allow-list reference |
| PowerShell / Command Prompt | `Test-NetConnection`, `ipconfig`, `nslookup`, `netsh winhttp`, `tracert` |
| Firewall Management Console | Inspect denied outbound connections and update allow-lists |

| ServiceNow Field | Entry |
| :--- | :--- |
| **Ticket / Status** | `INC0001004` — 🟢 **Resolved** |
| **Caller / Affected** | Rahul Mehta (`VK-HR-LT003`) · 4 HR employees |
| **Assignment Group** | IT Service Desk / Network Team (`P2 - High`, `45 min simulated`) |
| **Short Description** | Multiple HR users unable to connect to Exchange Online through Outlook desktop. |
| **Root Cause** | Outbound firewall policy (`HR-Internet-Allow`) blocked the required Exchange Online HTTPS (`TCP 443`) endpoint for `VLAN 30 - HR`. |
| **Resolution Notes** | Corrected firewall allow-list via approved change control using Microsoft 365 endpoint guidance; verified `TcpTestSucceeded : True` and mailbox reconnection across all 4 HR users. |
| **Closure Code** | Solved - Network configuration corrected |

</details>

---

#### Interview Practice Mode (Case 04)

**Interviewer:** *"How would you troubleshoot if Outlook displays Disconnected or Cannot connect to Exchange Online?"*

<details>
<summary>🎙️ Click to Reveal Sample Interview-Ready Answer</summary>

> "First, I would identify the scope—whether it affects one user, one VLAN/department, or the whole company—and verify `Work Offline` is disabled and Microsoft 365 Service Health is healthy.
>
> Next, I would test Outlook on the web to separate client/network-path issues from mailbox availability.
>
> Then I would inspect `ipconfig /all`, gateway reachability, DNS resolution (including Autodiscover), and `Test-NetConnection outlook.office365.com -Port 443` along with proxy settings (`netsh winhttp show proxy`). If TCP 443 fails on the office network while succeeding on an approved hotspot, I would inspect firewall/proxy logs with the network team and update the approved M365 endpoint allow-list—never disabling the firewall.
>
> If network tests pass, I would investigate Entra sign-in logs, `dsregcmd /status`, Safe Mode, and the Outlook profile, then validate send/receive and document in ServiceNow."

</details>

<details>
<summary>💬 Expand 10 Expected Follow-Up Interview Questions</summary>

| Question | Key Answer |
| :--- | :--- |
| Which port is critical for Exchange Online connectivity? | **TCP 443** (HTTPS). |
| What is Autodiscover? | Service helping Outlook automatically locate mailbox configuration. |
| What is DNS's role here? | Resolves Microsoft service names into IP addresses. |
| What does `Test-NetConnection` verify? | TCP connectivity to a target hostname and port (plus DNS/route diagnostics). |
| Why can Teams work while Outlook is disconnected? | Different Microsoft 365 service endpoints and firewall/proxy rules may allow Teams while blocking Exchange endpoints. |
| Why test Outlook on the web? | Separates Outlook desktop/network-path issues from cloud mailbox availability. |
| What if multiple users in one VLAN fail? | Check shared VLAN routing, DNS, proxy, and firewall policies. |
| What is a firewall allow-list? | Explicit rule permitting approved destination endpoints/ports. |
| Why never disable the firewall to test/fix? | Creates broad security exposure instead of permitting only the required Microsoft 365 endpoints. |
| What does Remote Connectivity Analyzer do? | Runs external Exchange Online connectivity and Autodiscover diagnostics. |

</details>

---

#### Case 04: Knowledge Check (10 Questions)

**1. Outlook displays `Disconnected`. What should you check first?**

- [ ] A. Delete the Outlook profile
- [ ] B. Check status and verify `Work Offline` is disabled
- [ ] C. Reinstall Windows

<details>
<summary>💡 Check Answer 1</summary>

- **Correct:** **B — Check status and verify `Work Offline` is disabled**

</details>

**2. Which port is essential for Outlook's HTTPS connectivity to Exchange Online?**

- [ ] A. TCP 21
- [ ] B. TCP 25 only
- [ ] C. TCP 443

<details>
<summary>💡 Check Answer 2</summary>

- **Correct:** **C — TCP 443**

</details>

**3. Which command checks TCP connectivity to a destination port?**

- [ ] A. `Test-NetConnection`
- [ ] B. `gpupdate /force`
- [ ] C. `whoami`

<details>
<summary>💡 Check Answer 3</summary>

- **Correct:** **A — `Test-NetConnection`**

</details>

**4. DNS resolution succeeds, but TCP 443 fails. What should you investigate?**

- [ ] A. Monitor brightness
- [ ] B. Firewall, proxy, and routing
- [ ] C. Keyboard drivers

<details>
<summary>💡 Check Answer 4</summary>

- **Correct:** **B — Firewall, proxy, and routing**

</details>

**5. Four users in the same VLAN have Outlook connectivity issues. What is the most likely investigation area?**

- [ ] A. Each user's Outlook signature
- [ ] B. Shared network infrastructure and VLAN policies
- [ ] C. Each user's mailbox storage only

<details>
<summary>💡 Check Answer 5</summary>

- **Correct:** **B — Shared network infrastructure and VLAN policies**

</details>

**6. What is the purpose of Exchange Autodiscover?**

- [ ] A. Install Windows updates
- [ ] B. Create a DHCP lease
- [ ] C. Help Outlook locate mailbox configuration

<details>
<summary>💡 Check Answer 6</summary>

- **Correct:** **C — Help Outlook locate mailbox configuration**

</details>

**7. Which record is commonly used for Exchange Online Autodiscover with a standard custom domain?**

- [ ] A. `CNAME` `autodiscover` pointing to `autodiscover.outlook.com`
- [ ] B. `MX` pointing to the user's laptop
- [ ] C. A random `A` record

<details>
<summary>💡 Check Answer 7</summary>

- **Correct:** **A — `CNAME` `autodiscover` pointing to `autodiscover.outlook.com`**

</details>

**8. What should you do if Outlook connects on an approved hotspot but not the office network?**

- [ ] A. Immediately rebuild the laptop
- [ ] B. Investigate the office network path, firewall, proxy, and DNS
- [ ] C. Delete the employee's mailbox

<details>
<summary>💡 Check Answer 8</summary>

- **Correct:** **B — Investigate the office network path, firewall, proxy, and DNS**

</details>

**9. Which tool can run Exchange Online connectivity and Autodiscover diagnostics?**

- [ ] A. Microsoft Remote Connectivity Analyzer
- [ ] B. Disk Cleanup
- [ ] C. Task Manager only

<details>
<summary>💡 Check Answer 9</summary>

- **Correct:** **A — Microsoft Remote Connectivity Analyzer**

</details>

**10. What is the correct way to fix a blocked Exchange Online endpoint?**

- [ ] A. Disable the firewall completely
- [ ] B. Allow all internet traffic
- [ ] C. Update the approved endpoint allow-list and validate connectivity

<details>
<summary>💡 Check Answer 10</summary>

- **Correct:** **C — Update the approved endpoint allow-list and validate connectivity**

</details>

---

#### Practical Interview Challenge (Case 04)

> 🧠 **Scenario Prompt:**
> *"Outlook is disconnected for 20 employees. Teams is working, internet browsing is working, and Outlook on the web is also working. All affected employees belong to the same department and use the same VLAN. How would you troubleshoot?"*

<details>
<summary>🧭 Click for Investigation Focus Areas (Self-Check)</summary>

1. Confirm scope and impact (`20 employees`, single department/VLAN).
2. Check **Microsoft 365 Service Health** early.
3. Verify VLAN IP, default gateway, and DNS resolution (`ipconfig /all`, `nslookup`).
4. Test **TCP 443** connectivity (`Test-NetConnection outlook.office365.com -Port 443`) and inspect proxy settings (`netsh winhttp show proxy`).
5. Review firewall and proxy logs for blocked Exchange Online endpoints and apply an **approved endpoint allow-list change** (never reinstall Office or reset passwords across 20 users).
6. Validate Outlook reconnection across affected users and document in ServiceNow.

</details>

> 📚 **Case 04 References:** [Outlook cannot connect to Exchange Online](https://learn.microsoft.com/en-us/troubleshoot/exchange/administration/cannot-connect-to-exchange-online-or-create-new-profiles) · [Microsoft 365 network connectivity test](https://learn.microsoft.com/en-us/microsoft-365/networking/office-365-network-mac-perf-onboarding-tool) · [Remote Connectivity Analyzer](https://learn.microsoft.com/en-us/connectivity-analyzer/exchange-remote-connectivity-analyzer-tool)

---

#### Training Progress & Up Next

| Item | Status |
| :--- | :--- |
| **Module** | Module 1 · Microsoft 365 Administration |
| **Progress** | Cases 1–4 of 34 documented |
| **Up Next** | **Case 05: Outlook profile corruption, OST synchronization & Autodiscover** — Profile recreation, OST rebuild safety, and Exchange connectivity recovery |

> 📌 **Training Note:** All incident details, diagnostic outputs, firewall logs, and ServiceNow tickets above are simulated training examples for **VK Technologies**. Cases 01–04 assume **Classic Outlook connected to Exchange Online**. Key takeaway: never guess—isolate client vs. identity vs. network path systematically using OWA, Entra sign-in logs, DNS, and `TCP 443` diagnostics.
