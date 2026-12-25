# Phase 9: IT Troubleshooting & Incident Labs

> 🏠 [Repository Home](../README.md) · 🗺️ [Master Roadmap](../Master_Roadmap.md) · 🧭 [Symptom Index](../Troubleshooting_Index.md) · 📜 [Documentation Standard](../Troubleshooting_Standards.md)

> **"Real troubleshooting is a structured investigation: define scope, run read-only diagnostics first, isolate the failing layer, validate end-to-end recovery, and document root cause."**

---

## How the Troubleshooting Ecosystem Fits Together

```mermaid
flowchart TD
    S["Reported Symptom or Ticket"] --> F["Step 1: Troubleshooting Foundations"]
    F --> I["Step 2: Symptom Index"]
    I --> T["Interactive Training Labs (Guided L1->L2)"]
    I --> P["Incident Playbooks (30 Real-World Cases)"]
    I --> D["Domain Deep-Dive Guides"]
```

---

## 1. Hands-On Training & Playbooks

| Resource | Purpose | Scope | Link |
| :--- | :--- | :--- | :--- |
| **Interactive Training Labs** | Guided simulated tickets with quick checks, collapsible answers, ServiceNow templates, interview drills & quizzes | M365 Case 01/34 live + 12-module training syllabus + `.docx` companion | [Interactive_Training/README.md](./Interactive_Training/README.md) |
| **Incident Playbooks** | 30 step-by-step corporate incident resolution cases across M365, Networking, and Windows | 9 M365 + 11 Networking + 10 Windows cases | [Incident_Playbooks/README.md](./Incident_Playbooks/README.md) |

---

## 2. Core Standards & Domain Guides

<details open>
<summary>🧭 Expand All Core Standards & Specialist Domain Guides</summary>

| Category | Guide | Link |
| :--- | :--- | :--- |
| **Foundation** | Safe 5-minute intake, data protection & escalation | [01_Fundamentals/5. Troubleshooting_Foundations.md](../01_Fundamentals/5.%20Troubleshooting_Foundations.md) |
| **Routing** | Symptom-to-guide lookup matrix | [Troubleshooting_Index.md](../Troubleshooting_Index.md) |
| **Contract** | Safety labels, scenario contract & review checklist | [Troubleshooting_Standards.md](../Troubleshooting_Standards.md) |
| **Networking** | Enterprise DNS, DHCP, VLAN, routing, VPN & MTU diagnostics | [03_Networking/5. Networking_Troubleshooting.md](../03_Networking/5.%20Networking_Troubleshooting.md) |
| **Microsoft 365** | Exchange mail flow, Entra Connect, Teams jitter, SharePoint & OneDrive | [06_Microsoft_365/4. M365_Troubleshooting.md](../06_Microsoft_365/4.%20M365_Troubleshooting.md) |
| **Windows** | BSOD dumps, AD trust, Windows Update, boot & service issues | [02_Operating_Systems/Windows/Windows_Troubleshooting.md](../02_Operating_Systems/Windows/Windows_Troubleshooting.md) |
| **Linux** | Kernel panics, `systemd`, OOM killer, storage & permissions | [02_Operating_Systems/Linux/Linux_Troubleshooting.md](../02_Operating_Systems/Linux/Linux_Troubleshooting.md) |
| **macOS / UNIX / RTOS** | XNU panics, ZFS/DTrace, RTOS priority inversion & embedded faults | [02_Operating_Systems/README.md](../02_Operating_Systems/README.md) |
| **Resilience** | Ransomware-safe handling, restore testing, certs & NTP | [02_Operating_Systems/Operations_Resilience_Troubleshooting.md](../02_Operating_Systems/Operations_Resilience_Troubleshooting.md) |
| **PowerShell** | Execution policy, remoting, scheduled tasks & safe bulk runs | [07_PowerShell_Automation/4. PowerShell_Troubleshooting.md](../07_PowerShell_Automation/4.%20PowerShell_Troubleshooting.md) |

</details>
