# Interactive IT Administrator Troubleshooting Training

> 🏠 [Repository Home](../../README.md) · 🛠️ [Phase 9 Hub](../README.md) · 🗺️ [Master Roadmap](../../Master_Roadmap.md)

> **"Don't just read straight through—treat each case like a live support call. Form a hypothesis at every Quick Check, expand the toggles step by step, practice the interview prompt, and verify with the quiz."**

---

## Training Files

| Resource | Format | Description | Link |
| :--- | :--- | :--- | :--- |
| **M365 Troubleshooting Lab** | Interactive Markdown | Case-driven L1 → L2 training simulation with collapsible toggles, Mermaid decision trees, ServiceNow tickets, interview mode & quizzes (Cases 01–04 live) | [M365_Troubleshooting.md](./M365_Troubleshooting.md) |

---

## 12-Module Training Curriculum Status

```mermaid
flowchart LR
    M1["01. Microsoft 365 (Active)"] --> M2["02. Entra ID"]
    M2 --> M3["03. Intune & Autopilot"]
    M3 --> M4["04. Defender & Patching"]
    M4 --> M5["05. Networking & Firewalls"]
    M5 --> M6["06. Windows Server, AD & Endpoints"]
    M6 --> M7["07. Cloud, Linux/macOS & Enterprise Ops"]
```

<details open>
<summary>📋 Module Progress & Case Syllabus</summary>

- **01 · Microsoft 365 Administration** (`4 / 34` cases documented — [Open Lab](./M365_Troubleshooting.md))
  - [x] **Case 01:** Outlook Desktop Application Is Not Opening (`INC0001001` — Classic Outlook, Safe Mode & COM Add-in isolation)
  - [x] **Case 02:** Outlook Is Unable to Send or Receive Emails (`INC0001002` — Network/OWA isolation, Work Offline, Quotas & Message Trace)
  - [x] **Case 03:** Outlook Repeatedly Asks for a Password (`INC0001003` — Entra Sign-In Logs, `AADSTS` Codes, WAM & Credential Manager)
  - [x] **Case 04:** Outlook Displays Disconnected or Cannot Connect (`INC0001004` — VLAN/Proxy/Firewall `TCP 443`, Autodiscover & Connectivity Test)
  - [ ] **Cases 05–12:** Level 1 Beginner (Profile/OST corruption, Mailbox quota, Reset, Activation, Teams, OneDrive, SharePoint, Licensing)
  - [ ] **Cases 13–24:** Level 2 Intermediate (Profiles, OST sync, Shared mailboxes, Permissions, Distribution lists, Message Trace, Quarantine, External sharing)
  - [ ] **Cases 25–34:** Level 3 Advanced (Mail flow rules, SPF/DKIM/DMARC, NDRs, Connectors, Retention/eDiscovery, Dynamic groups, Hybrid, Outages)
- **02–12 · Upcoming Modules:** Entra ID · Intune & Autopilot · Defender & Patching · Networking · Firewalls & VPN · Windows Server & AD · Windows Endpoints · Virtualization · Cloud Infrastructure · Linux & macOS · Enterprise IT Operations

</details>

---

## Complementary Playbooks

Need immediate reference cases for **Networking**, **Windows**, or **additional M365 scenarios** right now? Open the **[Incident Playbooks Directory](../Incident_Playbooks/README.md)** (30 completed scenarios).
