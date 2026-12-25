# IT Operations, Cloud, SRE, DevOps & Microsoft 365 — Mastery Handbook

<div align="center">

**An end-to-end, textbook-grade IT engineering knowledge base, interactive troubleshooting trainer, and production operations handbook.**

[![Curriculum](https://img.shields.io/badge/Curriculum-9%20Phases-2563EB?style=for-the-badge)](./Master_Roadmap.md)
[![Docs](https://img.shields.io/badge/Knowledge%20Base-56%20Markdown%20Docs-059669?style=for-the-badge)](#interactive-repository-explorer)
[![Playbooks](https://img.shields.io/badge/Troubleshooting-31%2B%20Real%20Cases-D97706?style=for-the-badge)](./09_IT_Troubleshooting/README.md)
[![Validation](https://img.shields.io/badge/Docs%20CI-Automated%20Check-7C3AED?style=for-the-badge)](./.github/workflows/documentation.yml)

[🗺️ Master Roadmap](./Master_Roadmap.md) · [📂 Directory Explorer](#interactive-repository-explorer) · [🎯 Learning Tracks](#choose-your-learning-track) · [🧭 Symptom Index](./Troubleshooting_Index.md) · [🛠️ Troubleshooting Labs](./09_IT_Troubleshooting/README.md)

</div>

---

> [!TIP]
> **New here?** Start with the **[Master Roadmap](./Master_Roadmap.md)** for the full learning path, or jump straight into **[Troubleshooting Foundations](./01_Fundamentals/5.%20Troubleshooting_Foundations.md)** and the **[Symptom Index](./Troubleshooting_Index.md)** when solving a live incident.

---

## Architecture & Curriculum Map

```mermaid
flowchart LR
    P1["01. Fundamentals<br/>Hardware · OS · Internet · Comms"] --> P2["02. Operating Systems<br/>Windows · Linux · UNIX · macOS · RTOS"]
    P2 --> P3["03. Networking<br/>OSI · TCP/IP · CLI · Diagnostics"]
    P3 --> P4["04. Cloud Infrastructure<br/>IaaS/PaaS/SaaS · AWS · Azure · GCP"]
    P4 --> P5["05. SRE & DevOps<br/>SLOs · CI/CD · IaC · Rollbacks"]
    P2 --> P6["06. Microsoft 365<br/>Entra ID · Exchange · Intune · Purview"]
    P6 --> P7["07. PowerShell Automation<br/>Pipelines · Graph API · Watchdogs"]
    P5 --> P8["08. Version Control<br/>Git · PR Flows · DevSecOps"]
    P7 --> P8
    P3 --> P9["09. IT Troubleshooting Labs<br/>Interactive Training · 30 Playbooks"]
    P6 --> P9
    P2 --> P9
```

---

## Choose Your Learning Track

Expand the track that matches your current goal and check off modules as you progress:

<details open>
<summary>🎧 Track A: IT Support / Helpdesk & Junior Systems Administrator (L1 → L2)</summary>

- [ ] **Step 1:** [Computer Fundamentals](./01_Fundamentals/1.%20Computer_Fundamentals.md) & [Troubleshooting Foundations](./01_Fundamentals/5.%20Troubleshooting_Foundations.md)
- [ ] **Step 2:** [Windows OS](./02_Operating_Systems/Windows/Windows_Operating_System.md) · [Server vs Desktop](./02_Operating_Systems/Windows/Windows_Server_vs_Desktop.md) · [Windows Troubleshooting](./02_Operating_Systems/Windows/Windows_Troubleshooting.md)
- [ ] **Step 3:** [Networking Basics](./03_Networking/1.%20Networking_Basics.md) & [Networking Commands Reference](./03_Networking/4.%20Networking_Commands_Reference.md)
- [ ] **Step 4:** [M365 Basics](./06_Microsoft_365/1.%20M365_Basics.md) & [M365 Intermediate](./06_Microsoft_365/2.%20M365_Intermediate.md)
- [ ] **Step 5:** Practice live tickets in **[Interactive M365 Training](./09_IT_Troubleshooting/Interactive_Training/M365_Troubleshooting.md)** and **[30 Incident Playbooks](./09_IT_Troubleshooting/Incident_Playbooks/README.md)**

</details>

<details>
<summary>🔐 Track B: Microsoft 365 & Enterprise Automation Engineer</summary>

- [ ] **Step 1:** [M365 Basics](./06_Microsoft_365/1.%20M365_Basics.md) → [M365 Intermediate](./06_Microsoft_365/2.%20M365_Intermediate.md) → [M365 Advanced](./06_Microsoft_365/3.%20M365_Advanced.md)
- [ ] **Step 2:** [Enterprise M365 Troubleshooting](./06_Microsoft_365/4.%20M365_Troubleshooting.md) & [M365 Incident Playbooks](./09_IT_Troubleshooting/Incident_Playbooks/M365_Troubleshooting.md)
- [ ] **Step 3:** [PowerShell Beginner](./07_PowerShell_Automation/1.%20PowerShell_Beginner.md) → [Intermediate](./07_PowerShell_Automation/2.%20PowerShell_Intermediate.md) → [Advanced (Graph API & Runspaces)](./07_PowerShell_Automation/3.%20PowerShell_Advanced.md)
- [ ] **Step 4:** [PowerShell Operations Troubleshooting](./07_PowerShell_Automation/4.%20PowerShell_Troubleshooting.md)

</details>

<details>
<summary>🌐 Track C: Network & Systems Infrastructure Engineer</summary>

- [ ] **Step 1:** [Internet & Its Components](./01_Fundamentals/3.%20Internet_and_Components.md) & [Computer Communications](./01_Fundamentals/4.%20Computer_Communications.md)
- [ ] **Step 2:** [Networking Basics](./03_Networking/1.%20Networking_Basics.md) → [Intermediate](./03_Networking/2.%20Networking_Intermediate.md) → [Advanced](./03_Networking/3.%20Networking_Advanced.md)
- [ ] **Step 3:** [Networking Commands Reference](./03_Networking/4.%20Networking_Commands_Reference.md) & [Enterprise Networking Troubleshooting](./03_Networking/5.%20Networking_Troubleshooting.md)
- [ ] **Step 4:** [Linux OS](./02_Operating_Systems/Linux/Linux_Operating_System.md) · [UNIX OS](./02_Operating_Systems/UNIX/UNIX_Operating_System.md) · [Operations Resilience](./02_Operating_Systems/Operations_Resilience_Troubleshooting.md)

</details>

<details>
<summary>☁️ Track D: Cloud, SRE & DevOps Engineer</summary>

- [ ] **Step 1:** [Cloud Computing Fundamentals](./04_Cloud_Infrastructure/1.%20Cloud_Computing_Fundamentals.md) & [AWS / Azure / GCP Translation Guide](./04_Cloud_Infrastructure/2.%20Cloud_Platforms_AWS_GCP_Azure.md)
- [ ] **Step 2:** [Site Reliability Engineering (SRE)](./05_SRE_and_DevOps/1.%20Site_Reliability_Engineering.md) & [DevOps Methodologies](./05_SRE_and_DevOps/2.%20DevOps_Methodologies.md)
- [ ] **Step 3:** [Version Control Basics](./08_Version_Control/1.%20Version_Control_Basics.md) → [Intermediate](./08_Version_Control/2.%20Version_Control_Intermediate.md) → [Advanced CI/CD & DevSecOps](./08_Version_Control/3.%20Version_Control_Advanced.md)
- [ ] **Step 4:** [Cloud & Delivery Scenarios in Symptom Index](./Troubleshooting_Index.md#5-automation-cloud-reliability-and-delivery)

</details>

---

## 9-Phase Curriculum Overview

| Phase | Directory | Scope & Highlights | Hub |
| :---: | :--- | :--- | :--- |
| **01** | `01_Fundamentals/` | Computer architecture, OS theory, Internet fabric, data communications & safe troubleshooting intake | [Open Phase 01](./01_Fundamentals/README.md) |
| **02** | `02_Operating_Systems/` | Deep dives & crash/boot diagnostics for **Windows, Linux, UNIX, macOS, RTOS/Mobile** + resilience | [Open Phase 02](./02_Operating_Systems/README.md) |
| **03** | `03_Networking/` | OSI/TCP-IP internals, subnetting, SDN, Zero Trust, **40+ CLI tools** & enterprise triage | [Open Phase 03](./03_Networking/README.md) |
| **04** | `04_Cloud_Infrastructure/` | IaaS/PaaS/SaaS, RPO/RTO restore testing & **AWS ↔ Azure ↔ GCP** service translation | [Open Phase 04](./04_Cloud_Infrastructure/README.md) |
| **05** | `05_SRE_and_DevOps/` | SLIs/SLOs, error budgets, Four Golden Signals, CI/CD, IaC & safe rollback playbooks | [Open Phase 05](./05_SRE_and_DevOps/README.md) |
| **06** | `06_Microsoft_365/` | Licensing, Entra ID, Exchange, Teams, Intune, Defender, Purview, Graph API & enterprise triage | [Open Phase 06](./06_Microsoft_365/README.md) |
| **07** | `07_PowerShell_Automation/` | Object pipeline, error handling, bulk M365 provisioning, runspaces, Graph `$batch` & `pktmon` | [Open Phase 07](./07_PowerShell_Automation/README.md) |
| **08** | `08_Version_Control/` | Git fundamentals, DAG branching, conflict resolution, `rebase -i`, `reflog` & DevSecOps CI/CD | [Open Phase 08](./08_Version_Control/README.md) |
| **09** | `09_IT_Troubleshooting/` | **Interactive M365 Training Lab** (Case 01/34 + `.docx`) & **30 Real-World Incident Playbooks** | [Open Phase 09](./09_IT_Troubleshooting/README.md) |

---

## Interactive Repository Explorer

Click any folder below to expand and jump straight to any file in the repository:

<details>
<summary>📁 <strong>01_Fundamentals/</strong> — Core Computing, Internet & Foundations (6 files)</summary>

- [README.md](./01_Fundamentals/README.md) — Phase 1 Hub & Readiness Checklist
- [1. Computer_Fundamentals.md](./01_Fundamentals/1.%20Computer_Fundamentals.md) — Hardware, IPO Cycle, Von Neumann, CPU, RAM & Binary
- [2. Operating_Systems.md](./01_Fundamentals/2.%20Operating_Systems.md) — Kernel Theory, Scheduling, Virtual Memory & File Systems
- [3. Internet_and_Components.md](./01_Fundamentals/3.%20Internet_and_Components.md) — Global Internet Infrastructure, ISPs, DNS, BGP & WWW
- [4. Computer_Communications.md](./01_Fundamentals/4.%20Computer_Communications.md) — Signals, Media, Modulation, Switching & Protocols
- [5. Troubleshooting_Foundations.md](./01_Fundamentals/5.%20Troubleshooting_Foundations.md) — Safe Intake, Scope Isolation & Escalation Checklist

</details>

<details>
<summary>📁 <strong>02_Operating_Systems/</strong> — Windows, Linux, UNIX, macOS, RTOS & Resilience (12 files)</summary>

- [README.md](./02_Operating_Systems/README.md) — Phase 2 Hub & Platform Matrix
- [Operations_Resilience_Troubleshooting.md](./02_Operating_Systems/Operations_Resilience_Troubleshooting.md) — Backups, Ransomware Safety, VMs, Certs & NTP
- **Windows:** [Windows_Operating_System.md](./02_Operating_Systems/Windows/Windows_Operating_System.md) · [Windows_Server_vs_Desktop.md](./02_Operating_Systems/Windows/Windows_Server_vs_Desktop.md) · [Windows_Troubleshooting.md](./02_Operating_Systems/Windows/Windows_Troubleshooting.md)
- **Linux:** [Linux_Operating_System.md](./02_Operating_Systems/Linux/Linux_Operating_System.md) · [Linux_Troubleshooting.md](./02_Operating_Systems/Linux/Linux_Troubleshooting.md)
- **UNIX:** [UNIX_Operating_System.md](./02_Operating_Systems/UNIX/UNIX_Operating_System.md) · [UNIX_Troubleshooting.md](./02_Operating_Systems/UNIX/UNIX_Troubleshooting.md)
- **macOS:** [macOS_Operating_System.md](./02_Operating_Systems/macOS/macOS_Operating_System.md) · [macOS_Troubleshooting.md](./02_Operating_Systems/macOS/macOS_Troubleshooting.md)
- **Other OS / RTOS:** [Other_Operating_Systems.md](./02_Operating_Systems/Other_Operating_Systems/Other_Operating_Systems.md) · [Other_OS_Troubleshooting.md](./02_Operating_Systems/Other_Operating_Systems/Other_OS_Troubleshooting.md)

</details>

<details>
<summary>📁 <strong>03_Networking/</strong> — Protocols, Commands & Diagnostics (6 files)</summary>

- [README.md](./03_Networking/README.md) — Phase 3 Hub & Layer Triage Reference
- [1. Networking_Basics.md](./03_Networking/1.%20Networking_Basics.md) — Network Types, Topologies, Devices & IPv4 Basics
- [2. Networking_Intermediate.md](./03_Networking/2.%20Networking_Intermediate.md) — OSI Deep Dive, TCP/IP, Encapsulation, CIDR/VLSM, IPv6, DNS & DHCP
- [3. Networking_Advanced.md](./03_Networking/3.%20Networking_Advanced.md) — SDN, Automation, Load Balancing, CDNs, Zero Trust & Cloud Networking
- [4. Networking_Commands_Reference.md](./03_Networking/4.%20Networking_Commands_Reference.md) — 40+ Diagnostic Commands with Real-World Scenarios
- [5. Networking_Troubleshooting.md](./03_Networking/5.%20Networking_Troubleshooting.md) — Enterprise DNS, DHCP, VLAN, Routing, VPN & MTU Scenarios

</details>

<details>
<summary>📁 <strong>04_Cloud_Infrastructure/</strong> — Cloud Architecture & Multi-Cloud Translation (3 files)</summary>

- [README.md](./04_Cloud_Infrastructure/README.md) — Phase 4 Hub & Multi-Cloud Quick Reference
- [1. Cloud_Computing_Fundamentals.md](./04_Cloud_Infrastructure/1.%20Cloud_Computing_Fundamentals.md) — Service Models, Shared Responsibility, RPO/RTO & Scenarios
- [2. Cloud_Platforms_AWS_GCP_Azure.md](./04_Cloud_Infrastructure/2.%20Cloud_Platforms_AWS_GCP_Azure.md) — AWS ↔ Azure ↔ GCP Translation & Network/BGP Triage

</details>

<details>
<summary>📁 <strong>05_SRE_and_DevOps/</strong> — Reliability, CI/CD & IaC Safety (3 files)</summary>

- [README.md](./05_SRE_and_DevOps/README.md) — Phase 5 Hub & Delivery Loop
- [1. Site_Reliability_Engineering.md](./05_SRE_and_DevOps/1.%20Site_Reliability_Engineering.md) — SLIs/SLOs, Error Budgets, Golden Signals & Incident Response
- [2. DevOps_Methodologies.md](./05_SRE_and_DevOps/2.%20DevOps_Methodologies.md) — CI/CD, IaC, Deployment Strategies & Backward-Compatible Rollbacks

</details>

<details>
<summary>📁 <strong>06_Microsoft_365/</strong> — Enterprise Cloud Administration & Security (5 files)</summary>

- [README.md](./06_Microsoft_365/README.md) — Phase 6 Hub
- [1. M365_Basics.md](./06_Microsoft_365/1.%20M365_Basics.md) — Ecosystem, SaaS, Licensing, Teams, SharePoint & Admin Centers
- [2. M365_Intermediate.md](./06_Microsoft_365/2.%20M365_Intermediate.md) — Entra ID, Sync, Conditional Access, Exchange, Intune & PowerShell
- [3. M365_Advanced.md](./06_Microsoft_365/3.%20M365_Advanced.md) — Zero Trust, Defender, PIM, Purview, Graph API, Hybrid & DR
- [4. M365_Troubleshooting.md](./06_Microsoft_365/4.%20M365_Troubleshooting.md) — Mail Flow, Sync Collisions, Teams Jitter & SharePoint/OneDrive

</details>

<details>
<summary>📁 <strong>07_PowerShell_Automation/</strong> — Scripting, Graph API & Self-Healing (5 files)</summary>

- [README.md](./07_PowerShell_Automation/README.md) — Phase 7 Hub
- [1. PowerShell_Beginner.md](./07_PowerShell_Automation/1.%20PowerShell_Beginner.md) — Object Pipeline, Diagnostics & M365 License Auditing
- [2. PowerShell_Intermediate.md](./07_PowerShell_Automation/2.%20PowerShell_Intermediate.md) — Error Handling, Logging, Port Scanning & CSV Bulk Provisioning
- [3. PowerShell_Advanced.md](./07_PowerShell_Automation/3.%20PowerShell_Advanced.md) — Multi-Threaded Runspaces, Graph `$batch`, `pktmon` & Watchdogs
- [4. PowerShell_Troubleshooting.md](./07_PowerShell_Automation/4.%20PowerShell_Troubleshooting.md) — Execution Policy, Remoting, Secrets & Idempotent Automation

</details>

<details>
<summary>📁 <strong>08_Version_Control/</strong> — Git, Collaboration & DevSecOps (4 files)</summary>

- [README.md](./08_Version_Control/README.md) — Phase 8 Hub
- [1. Version_Control_Basics.md](./08_Version_Control/1.%20Version_Control_Basics.md) — VCS Models, Git vs Hosts, SSH/PAT & Core Lifecycle
- [2. Version_Control_Intermediate.md](./08_Version_Control/2.%20Version_Control_Intermediate.md) — Branching, Merging, Conflicts, Rollbacks & Team Workflows
- [3. Version_Control_Advanced.md](./08_Version_Control/3.%20Version_Control_Advanced.md) — Internals, Rebase, Reflog, CI/CD, OIDC, `CODEOWNERS` & Governance

</details>

<details open>
<summary>📁 <strong>09_IT_Troubleshooting/</strong> — Interactive Labs & 30 Incident Playbooks (7 files)</summary>

- [README.md](./09_IT_Troubleshooting/README.md) — Unified Troubleshooting Hub
- **Interactive Training Labs:**
  - [Interactive_Training/README.md](./09_IT_Troubleshooting/Interactive_Training/README.md) — 12-Module Simulator Hub
  - [Interactive_Training/M365_Troubleshooting.md](./09_IT_Troubleshooting/Interactive_Training/M365_Troubleshooting.md) — Case 01 / 34 Live Simulation (`INC0001001`, Quiz & Interview Mode)
  - [Interactive_Training/1. M365_Troubleshooting.docx](./09_IT_Troubleshooting/Interactive_Training/1.%20M365_Troubleshooting.docx) — Word Companion Document
- **Real-World Incident Playbooks (30 Cases):**
  - [Incident_Playbooks/README.md](./09_IT_Troubleshooting/Incident_Playbooks/README.md) — Expandable 30-Case Directory
  - [Incident_Playbooks/M365_Troubleshooting.md](./09_IT_Troubleshooting/Incident_Playbooks/M365_Troubleshooting.md) — 9 M365 Support Cases
  - [Incident_Playbooks/Networking_Troubleshooting.md](./09_IT_Troubleshooting/Incident_Playbooks/Networking_Troubleshooting.md) — 11 Networking Support Cases
  - [Incident_Playbooks/Windows_Troubleshooting.md](./09_IT_Troubleshooting/Incident_Playbooks/Windows_Troubleshooting.md) — 10 Windows Support Cases

</details>

---

## Troubleshooting & Operations Command Center

| When You Need To... | Open This Document |
| :--- | :--- |
| **Start a safe triage** when you don't know the failing layer yet | [Troubleshooting Foundations](./01_Fundamentals/5.%20Troubleshooting_Foundations.md) |
| **Route from a symptom** (DNS, MFA, BSOD, 502, slow disk) to the right playbook | [Troubleshooting Index](./Troubleshooting_Index.md) |
| **Practice live support tickets** with interactive toggles, quizzes & interview prompts | [Interactive M365 Training Lab](./09_IT_Troubleshooting/Interactive_Training/M365_Troubleshooting.md) |
| **Solve common L1/L2 tickets** using 30 documented corporate case studies | [Incident Playbooks Catalog](./09_IT_Troubleshooting/Incident_Playbooks/README.md) |
| **Author or review scenarios** using safety labels & verification contracts | [Troubleshooting Documentation Standard](./Troubleshooting_Standards.md) |

---

## Quality Assurance & Repository Standards

Every push and pull request automatically runs [documentation.yml](./.github/workflows/documentation.yml) via PowerShell ([Test-Documentation.ps1](./scripts/Test-Documentation.ps1)) to validate:

- Every Markdown file has exactly one top-level `#` heading and zero unclosed code fences.
- Every relative local link resolves to an existing file or folder.
- Every `## Scenario` troubleshooting guide conforms to the [Troubleshooting Documentation Standard](./Troubleshooting_Standards.md).
