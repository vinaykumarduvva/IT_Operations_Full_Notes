# Master Curriculum Roadmap — IT Operations, Cloud, SRE, DevOps & M365

<div align="center">

[🏠 Repository Home](./README.md) · [🧭 Symptom Index](./Troubleshooting_Index.md) · [🛠️ Troubleshooting Labs](./09_IT_Troubleshooting/README.md) · [📜 Documentation Standard](./Troubleshooting_Standards.md)

</div>

> **"A journey of a thousand miles begins with a single step. This is your end-to-end map from bare-metal computing to enterprise cloud operations."**

---

## Chapter 1: How to Navigate This Roadmap

This curriculum is structured into **9 progressive phases** designed to take you from foundational computing concepts to production infrastructure engineering, Microsoft 365 administration, PowerShell automation, DevSecOps version control, and real-world incident response.

> [!IMPORTANT]
> **Incident Response Rule:** Whenever something breaks during labs or production work, begin with **[Troubleshooting Foundations](./01_Fundamentals/5.%20Troubleshooting_Foundations.md)** and the **[Symptom Index](./Troubleshooting_Index.md)**. Every scenario follows the **[Troubleshooting Documentation Standard](./Troubleshooting_Standards.md)**.

---

## Chapter 2: End-to-End Dependency Map

```mermaid
flowchart TD
    P1["Phase 01: Core Fundamentals<br/>Hardware · OS · Internet · Comms · Safe Triage"] --> P2["Phase 02: Operating Systems Deep Dive<br/>Windows · Linux · UNIX · macOS · RTOS · Resilience"]
    P1 --> P3["Phase 03: Networking<br/>Basics -> Intermediate -> Advanced -> CLI -> Triage"]
    P2 --> P6["Phase 06: Microsoft 365<br/>Entra ID · Exchange · Intune · Defender · Purview"]
    P3 --> P4["Phase 04: Cloud Infrastructure<br/>IaaS/PaaS/SaaS · AWS · Azure · GCP"]
    P4 --> P5["Phase 05: SRE & DevOps<br/>SLOs · Golden Signals · CI/CD · IaC"]
    P6 --> P7["Phase 07: PowerShell Automation<br/>Pipeline -> Bulk M365 -> Graph Batch & Watchdogs"]
    P5 --> P8["Phase 08: Version Control<br/>Git Basics -> Collaboration -> DevSecOps CI/CD"]
    P7 --> P8
    P2 --> P9["Phase 09: IT Troubleshooting Labs<br/>Interactive Training Labs & 30 Incident Playbooks"]
    P3 --> P9
    P6 --> P9
```

---

## Chapter 3: Phase-by-Phase Curriculum & Progress Tracker

<details open>
<summary>✅ <strong>Phase 01: Core Engineering Fundamentals</strong> (5 Modules + Hub)</summary>

| Status | Module | Description | Link |
| :---: | :--- | :--- | :--- |
| ✅ | **Hub** | Phase 1 overview, learning flow & mastery checklist | [01_Fundamentals/README.md](./01_Fundamentals/README.md) |
| ✅ | **Module 1.1** | **Computer Fundamentals:** IPO cycle, CPU/ALU/CU, Von Neumann architecture, RAM & binary | [1. Computer_Fundamentals.md](./01_Fundamentals/1.%20Computer_Fundamentals.md) |
| ✅ | **Module 1.2** | **Operating Systems Theory:** Kernels, process scheduling, virtual memory, paging & file systems | [2. Operating_Systems.md](./01_Fundamentals/2.%20Operating_Systems.md) |
| ✅ | **Module 1.3** | **Internet & Its Components:** Network of networks, Internet vs. WWW, ISPs, DNS & routing fabric | [3. Internet_and_Components.md](./01_Fundamentals/3.%20Internet_and_Components.md) |
| ✅ | **Module 1.4** | **Computer Communications:** Data transmission elements, media, modulation, switching & protocols | [4. Computer_Communications.md](./01_Fundamentals/4.%20Computer_Communications.md) |
| ✅ | **Module 1.5** | **Troubleshooting Foundations:** Safe 5-minute intake, data protection & escalation rules | [5. Troubleshooting_Foundations.md](./01_Fundamentals/5.%20Troubleshooting_Foundations.md) |

</details>

<details open>
<summary>✅ <strong>Phase 02: Operating Systems — Architecture, Internals & Diagnostics</strong> (11 Guides + Hub)</summary>

| Status | Platform | Study Notes | Troubleshooting Guide |
| :---: | :--- | :--- | :--- |
| ✅ | **Phase Hub** | [02_Operating_Systems/README.md](./02_Operating_Systems/README.md) | [Operations_Resilience_Troubleshooting.md](./02_Operating_Systems/Operations_Resilience_Troubleshooting.md) |
| ✅ | **Windows** | [Windows_Operating_System.md](./02_Operating_Systems/Windows/Windows_Operating_System.md) · [Server vs Desktop](./02_Operating_Systems/Windows/Windows_Server_vs_Desktop.md) | [Windows_Troubleshooting.md](./02_Operating_Systems/Windows/Windows_Troubleshooting.md) |
| ✅ | **Linux** | [Linux_Operating_System.md](./02_Operating_Systems/Linux/Linux_Operating_System.md) | [Linux_Troubleshooting.md](./02_Operating_Systems/Linux/Linux_Troubleshooting.md) |
| ✅ | **UNIX** | [UNIX_Operating_System.md](./02_Operating_Systems/UNIX/UNIX_Operating_System.md) | [UNIX_Troubleshooting.md](./02_Operating_Systems/UNIX/UNIX_Troubleshooting.md) |
| ✅ | **macOS** | [macOS_Operating_System.md](./02_Operating_Systems/macOS/macOS_Operating_System.md) | [macOS_Troubleshooting.md](./02_Operating_Systems/macOS/macOS_Troubleshooting.md) |
| ✅ | **Other OS / RTOS** | [Other_Operating_Systems.md](./02_Operating_Systems/Other_Operating_Systems/Other_Operating_Systems.md) | [Other_OS_Troubleshooting.md](./02_Operating_Systems/Other_Operating_Systems/Other_OS_Troubleshooting.md) |

</details>

<details open>
<summary>✅ <strong>Phase 03: Networking — Theory, Commands & Enterprise Diagnostics</strong> (5 Modules + Hub)</summary>

| Status | Module | Description | Link |
| :---: | :--- | :--- | :--- |
| ✅ | **Hub** | Phase 3 hub & OSI layer triage quick-reference | [03_Networking/README.md](./03_Networking/README.md) |
| ✅ | **Module 3.1** | **Networking Basics:** Network types, topologies, devices, IPv4 addressing & OSI overview | [1. Networking_Basics.md](./03_Networking/1.%20Networking_Basics.md) |
| ✅ | **Module 3.2** | **Networking Intermediate:** OSI deep dive, encapsulation, TCP/IP, subnetting (CIDR/VLSM), IPv6, DNS & DHCP | [2. Networking_Intermediate.md](./03_Networking/2.%20Networking_Intermediate.md) |
| ✅ | **Module 3.3** | **Networking Advanced:** SDN, automation, load balancing, CDNs, Zero Trust & cloud networking | [3. Networking_Advanced.md](./03_Networking/3.%20Networking_Advanced.md) |
| ✅ | **Module 3.4** | **Commands Reference:** 40+ commands (`ping`, `mtr`, `ss`, `tcpdump`, `curl`, `dig`, tuning) | [4. Networking_Commands_Reference.md](./03_Networking/4.%20Networking_Commands_Reference.md) |
| ✅ | **Module 3.5** | **Enterprise Troubleshooting:** DNS chains, rogue DHCP, VLAN/trunk errors, routing loops, VPN & MTU | [5. Networking_Troubleshooting.md](./03_Networking/5.%20Networking_Troubleshooting.md) |

</details>

<details open>
<summary>✅ <strong>Phase 04: Cloud & IT Infrastructure</strong> (2 Guides + Hub)</summary>

| Status | Module | Description | Link |
| :---: | :--- | :--- | :--- |
| ✅ | **Hub** | Phase 4 hub & AWS/Azure/GCP quick mapping | [04_Cloud_Infrastructure/README.md](./04_Cloud_Infrastructure/README.md) |
| ✅ | **Module 4.1** | **Cloud Computing Fundamentals:** IaaS/PaaS/SaaS/Serverless, shared responsibility, RPO/RTO & restore tests | [1. Cloud_Computing_Fundamentals.md](./04_Cloud_Infrastructure/1.%20Cloud_Computing_Fundamentals.md) |
| ✅ | **Module 4.2** | **Cloud Platforms (AWS, Azure, GCP):** Cross-cloud translation, security/route conflicts, 502/503/504 & hybrid BGP | [2. Cloud_Platforms_AWS_GCP_Azure.md](./04_Cloud_Infrastructure/2.%20Cloud_Platforms_AWS_GCP_Azure.md) |

</details>

<details open>
<summary>✅ <strong>Phase 05: Site Reliability Engineering (SRE) & DevOps</strong> (2 Guides + Hub)</summary>

| Status | Module | Description | Link |
| :---: | :--- | :--- | :--- |
| ✅ | **Hub** | Phase 5 hub & continuous reliability loop | [05_SRE_and_DevOps/README.md](./05_SRE_and_DevOps/README.md) |
| ✅ | **Module 5.1** | **Site Reliability Engineering:** SLIs/SLOs/SLAs, error budgets, toil, Golden Signals & postmortems | [1. Site_Reliability_Engineering.md](./05_SRE_and_DevOps/1.%20Site_Reliability_Engineering.md) |
| ✅ | **Module 5.2** | **DevOps Methodologies:** CI/CD evidence, IaC drift safety, Canary/Blue-Green & safe rollbacks | [2. DevOps_Methodologies.md](./05_SRE_and_DevOps/2.%20DevOps_Methodologies.md) |

</details>

<details open>
<summary>✅ <strong>Phase 06: Microsoft 365 — Administration, Security & Diagnostics</strong> (4 Modules + Hub)</summary>

| Status | Module | Description | Link |
| :---: | :--- | :--- | :--- |
| ✅ | **Hub** | Phase 6 hub & M365 diagnostic triangle | [06_Microsoft_365/README.md](./06_Microsoft_365/README.md) |
| ✅ | **Module 6.1** | **M365 Basics:** SaaS, licensing tiers, productivity apps, Teams/SharePoint & user admin | [1. M365_Basics.md](./06_Microsoft_365/1.%20M365_Basics.md) |
| ✅ | **Module 6.2** | **M365 Intermediate:** Entra ID, Entra Connect, Conditional Access, Exchange, Intune & PowerShell | [2. M365_Intermediate.md](./06_Microsoft_365/2.%20M365_Intermediate.md) |
| ✅ | **Module 6.3** | **M365 Advanced:** Zero Trust, Defender suite, PIM, Purview, Graph API, hybrid & DR | [3. M365_Advanced.md](./06_Microsoft_365/3.%20M365_Advanced.md) |
| ✅ | **Module 6.4** | **M365 Troubleshooting:** Mail-flow throttling, sync collisions, Teams jitter & SharePoint/OneDrive | [4. M365_Troubleshooting.md](./06_Microsoft_365/4.%20M365_Troubleshooting.md) |

</details>

<details open>
<summary>✅ <strong>Phase 07: PowerShell Automation & Scripting</strong> (4 Modules + Hub)</summary>

| Status | Module | Description | Link |
| :---: | :--- | :--- | :--- |
| ✅ | **Hub** | Phase 7 hub & capability matrix | [07_PowerShell_Automation/README.md](./07_PowerShell_Automation/README.md) |
| ✅ | **Tier 1** | **PowerShell Beginner:** Object pipeline, `Get-Member`, `Test-NetConnection` & M365 audits | [1. PowerShell_Beginner.md](./07_PowerShell_Automation/1.%20PowerShell_Beginner.md) |
| ✅ | **Tier 2** | **PowerShell Intermediate:** Error handling, `Write-Log`, socket scans & CSV bulk provisioning | [2. PowerShell_Intermediate.md](./07_PowerShell_Automation/2.%20PowerShell_Intermediate.md) |
| ✅ | **Tier 3** | **PowerShell Advanced:** Multi-threaded runspaces, Graph `$batch`, `pktmon` & watchdogs | [3. PowerShell_Advanced.md](./07_PowerShell_Automation/3.%20PowerShell_Advanced.md) |
| ✅ | **Playbook** | **PowerShell Troubleshooting:** Execution policy, remoting, secrets & idempotent automation | [4. PowerShell_Troubleshooting.md](./07_PowerShell_Automation/4.%20PowerShell_Troubleshooting.md) |

</details>

<details open>
<summary>✅ <strong>Phase 08: Version Control — Git, Collaboration & DevSecOps</strong> (3 Modules + Hub)</summary>

| Status | Module | Description | Link |
| :---: | :--- | :--- | :--- |
| ✅ | **Hub** | Phase 8 hub & related engineering links | [08_Version_Control/README.md](./08_Version_Control/README.md) |
| ✅ | **Tier 1** | **Version Control Basics:** VCS architectures, Git vs hosts, SSH/PAT & core CLI workflow | [1. Version_Control_Basics.md](./08_Version_Control/1.%20Version_Control_Basics.md) |
| ✅ | **Tier 2** | **Version Control Intermediate:** Branch pointers, merges, conflict markers, undo matrix & PR models | [2. Version_Control_Intermediate.md](./08_Version_Control/2.%20Version_Control_Intermediate.md) |
| ✅ | **Tier 3** | **Version Control Advanced:** Git objects, `rebase -i`, `reflog`, CI/CD, OIDC & `CODEOWNERS` | [3. Version_Control_Advanced.md](./08_Version_Control/3.%20Version_Control_Advanced.md) |

</details>

<details open>
<summary>🚧 <strong>Phase 09: IT Troubleshooting Labs & Incident Playbooks</strong> (31+ Real-World Cases)</summary>

| Status | Track | Description | Link |
| :---: | :--- | :--- | :--- |
| ✅ | **Unified Hub** | Central directory for training labs, playbooks, index & standards | [09_IT_Troubleshooting/README.md](./09_IT_Troubleshooting/README.md) |
| 🚧 | **Interactive Training** | 12-module IT Admin Training Simulator (`1 / 34` M365 cases live + `.docx` companion) | [Interactive_Training/README.md](./09_IT_Troubleshooting/Interactive_Training/README.md) |
| ✅ | **M365 Playbooks** | 9 corporate Microsoft 365 incident resolution playbooks | [Incident_Playbooks/M365_Troubleshooting.md](./09_IT_Troubleshooting/Incident_Playbooks/M365_Troubleshooting.md) |
| ✅ | **Network Playbooks** | 11 corporate networking incident resolution playbooks | [Incident_Playbooks/Networking_Troubleshooting.md](./09_IT_Troubleshooting/Incident_Playbooks/Networking_Troubleshooting.md) |
| ✅ | **Windows Playbooks** | 10 corporate Windows endpoint & AD incident resolution playbooks | [Incident_Playbooks/Windows_Troubleshooting.md](./09_IT_Troubleshooting/Incident_Playbooks/Windows_Troubleshooting.md) |

</details>

---

## Chapter 4: Study Execution Checklist

- [ ] Complete **Phases 01–03** to establish rock-solid hardware, OS, and networking instincts.
- [ ] Complete **Phases 04–05** to bridge on-premises infrastructure into multi-cloud, SRE, and DevOps practices.
- [ ] Complete **Phases 06–08** to automate Microsoft 365 and enterprise operations under strict Git governance.
- [ ] Drill real-world tickets in **Phase 09** ([Interactive Training](./09_IT_Troubleshooting/Interactive_Training/M365_Troubleshooting.md) and [Incident Playbooks](./09_IT_Troubleshooting/Incident_Playbooks/README.md)).
