# Real-Time IT Administrator Troubleshooting Training

> 📌 **Training Overview**
> - **Target Role:** Prudent Technologies — IT Administrator (**L1 Fundamentals → Advanced L2 Troubleshooting**)
> - **Simulated Company:** VK Technologies
> - **How to Use This Guide:** Don't just read straight through—treat each case like a live support call. Read the ticket, make your own guess at each **Quick Check**, and click the expandable toggles (`▶`) to test your reasoning step by step.
> - **Curriculum Order:** Complete the **Microsoft 365 ecosystem** (M365, Entra ID, Intune, Defender) first, then move on to **Networking** and infrastructure modules.

**Quick Jump:** [Roadmap](#complete-troubleshooting-roadmap) · [M365 Syllabus (0/34)](#module-1-microsoft-365-troubleshooting) · [7-Step Method](#standard-troubleshooting-methodology) · [Start Case 01](#case-01-outlook-desktop-application-is-not-opening)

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
- [ ] Case 02: Outlook not sending or receiving emails
- [ ] Case 03: Outlook repeatedly asking for a password
- [ ] Case 04: Outlook working offline
- [ ] Case 05: Mailbox storage full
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

#### Training Progress & Up Next

| Item | Status |
| :--- | :--- |
| **Module** | Module 1 · Microsoft 365 Administration |
| **Progress** | Case 1 of 34 documented |
| **Up Next** | **Case 02: Outlook is unable to send or receive emails** — Exchange Online, connectivity, mailbox health, mail delivery, and basic diagnostics |

> 📌 **Training Note:** All incident details, diagnostic outputs, and ServiceNow tickets are simulated corporate scenarios for **VK Technologies**. Case 01 covers **Classic Outlook on Windows 11** (New Outlook uses different troubleshooting steps). Difficulty will gradually increase as we move through Microsoft 365.
