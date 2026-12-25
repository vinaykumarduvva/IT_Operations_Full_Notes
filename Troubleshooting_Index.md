# Troubleshooting Index — Start with the Symptom

<div align="center">

[🏠 Repository Home](./README.md) · [🗺️ Master Roadmap](./Master_Roadmap.md) · [🛠️ Troubleshooting Labs](./09_IT_Troubleshooting/README.md) · [📜 Standard](./Troubleshooting_Standards.md)

</div>

Use this index when you know **what is wrong** but not which technology owns the problem. Begin with [Troubleshooting Foundations](./01_Fundamentals/5.%20Troubleshooting_Foundations.md) for safe intake and evidence collection, then select the most specific guide or incident playbook below.

```mermaid
flowchart LR
    A["Symptom Reported"] --> B["1. Troubleshooting Foundations<br/>(Intake & Safety First)"]
    B --> C{"Choose Path"}
    C --> D["Domain Deep-Dive Guides<br/>(OS · Network · M365 · Cloud)"]
    C --> E["Incident Playbooks<br/>(30 Real-World Cases)"]
    C --> F["Interactive Training Labs<br/>(Guided Triage & Quizzes)"]
    D --> G["Verify & Document"]
    E --> G
    F --> G
```

> [!CAUTION]
> **Safety:** A single symptom can have more than one root cause. Always run the linked guide's read-only checks first, and never apply state-changing remediation until earlier evidence supports it.

---

## 1. Urgent: Stop, Protect, and Escalate

| Symptom | First action | Next guide |
|---|---|---|
| Suspected malware, phishing, data exposure, or lost device | Disconnect safely if instructed by security; preserve evidence; report immediately | [Foundations: escalation](./01_Fundamentals/5.%20Troubleshooting_Foundations.md) |
| Clicking disk, SMART/storage errors, corruption, or recovery prompt | Stop writes; check backup/recovery status | [Operating-system guides](./02_Operating_Systems/README.md) |
| Many users cannot work or a production service is unavailable | Define scope, check service health and change records | [SRE incident response](./05_SRE_and_DevOps/1.%20Site_Reliability_Engineering.md) |
| Device heat, smoke, liquid damage, or swollen battery | Power down safely and request hardware service | [Foundations: power/display](./01_Fundamentals/5.%20Troubleshooting_Foundations.md) |

---

## 2. Device, Operating System, and Application

| Symptom | Start here | Specialist guide / Playbook |
|---|---|---|
| Device will not turn on or display is blank | [Foundations: power/display](./01_Fundamentals/5.%20Troubleshooting_Foundations.md) | [Windows](./02_Operating_Systems/Windows/Windows_Troubleshooting.md) · [macOS](./02_Operating_Systems/macOS/macOS_Troubleshooting.md) · [Windows Case 1](./09_IT_Troubleshooting/Incident_Playbooks/Windows_Troubleshooting.md) |
| Computer is slow, freezes, or runs out of disk space | [Foundations: performance](./01_Fundamentals/5.%20Troubleshooting_Foundations.md) | [Windows](./02_Operating_Systems/Windows/Windows_Troubleshooting.md) · [Linux](./02_Operating_Systems/Linux/Linux_Troubleshooting.md) · [wsappx / Explorer Cases](./09_IT_Troubleshooting/Incident_Playbooks/Windows_Troubleshooting.md) |
| Windows BSOD, profile failure, AD trust, or Update error | [Windows scenario](./02_Operating_Systems/Windows/Windows_Troubleshooting.md) | [Windows 10-Case Playbook](./09_IT_Troubleshooting/Incident_Playbooks/Windows_Troubleshooting.md) · [Foundations](./01_Fundamentals/5.%20Troubleshooting_Foundations.md) |
| Linux stops in emergency mode or before login | [Linux boot recovery](./02_Operating_Systems/Linux/Linux_Troubleshooting.md) | [Operations resilience](./02_Operating_Systems/Operations_Resilience_Troubleshooting.md) |
| Mac stops at startup, FileVault, or login | [macOS startup and sign-in](./02_Operating_Systems/macOS/macOS_Troubleshooting.md) | [macOS advanced guide](./02_Operating_Systems/macOS/macOS_Troubleshooting.md) |
| Application crashes, opens no files, or is incompatible | [Foundations: app/file](./01_Fundamentals/5.%20Troubleshooting_Foundations.md) | [Windows app troubleshooting](./02_Operating_Systems/Windows/Windows_Troubleshooting.md) · [Interactive Outlook Case 01](./09_IT_Troubleshooting/Interactive_Training/M365_Troubleshooting.md) |
| Background service will not start | [Windows service troubleshooting](./02_Operating_Systems/Windows/Windows_Troubleshooting.md) | [Linux service troubleshooting](./02_Operating_Systems/Linux/Linux_Troubleshooting.md) |
| VM, container, backup, certificate, or time issue | [Operations resilience](./02_Operating_Systems/Operations_Resilience_Troubleshooting.md) | [Cloud fundamentals](./04_Cloud_Infrastructure/1.%20Cloud_Computing_Fundamentals.md) |

---

## 3. Network and Internet Access

| Symptom | Start here | Continue with |
|---|---|---|
| One device cannot connect | [One-device Layer 1–3 triage](./03_Networking/5.%20Networking_Troubleshooting.md) | [Foundations: network](./01_Fundamentals/5.%20Troubleshooting_Foundations.md) · [Networking Playbook](./09_IT_Troubleshooting/Incident_Playbooks/Networking_Troubleshooting.md) |
| Valid network but websites do not resolve | [Networking DNS scenario](./03_Networking/5.%20Networking_Troubleshooting.md) | [Networking commands reference](./03_Networking/4.%20Networking_Commands_Reference.md) |
| Wi-Fi drops, IP conflict, or cannot authenticate | [Networking Wi-Fi scenario](./03_Networking/5.%20Networking_Troubleshooting.md) | [Networking intermediate](./03_Networking/2.%20Networking_Intermediate.md) · [Networking Playbook](./09_IT_Troubleshooting/Incident_Playbooks/Networking_Troubleshooting.md) |
| VPN drops, firewall, TLS/certificate, or NAT problem | [Networking troubleshooting](./03_Networking/5.%20Networking_Troubleshooting.md) | [Cloud platforms](./04_Cloud_Infrastructure/2.%20Cloud_Platforms_AWS_GCP_Azure.md) · [VPN Cases](./09_IT_Troubleshooting/Incident_Playbooks/Networking_Troubleshooting.md) |
| IPv6, BGP, load balancer, cloud route, or reverse proxy issue | [Networking advanced scenarios](./03_Networking/5.%20Networking_Troubleshooting.md) | [Cloud platforms](./04_Cloud_Infrastructure/2.%20Cloud_Platforms_AWS_GCP_Azure.md) |

---

## 4. Identity and Microsoft 365

| Symptom | Start here | Continue with |
|---|---|---|
| Cannot sign in, password prompt loop, or MFA notifications missing | [M365 sign-in scenario](./06_Microsoft_365/4.%20M365_Troubleshooting.md) | [Foundations](./01_Fundamentals/5.%20Troubleshooting_Foundations.md) · [M365 Playbook Cases 1, 2, 6](./09_IT_Troubleshooting/Incident_Playbooks/M365_Troubleshooting.md) |
| Outlook won't open, emails stuck in Outbox, or mail delayed | [Interactive Outlook Lab (Case 01)](./09_IT_Troubleshooting/Interactive_Training/M365_Troubleshooting.md) | [M365 mail-flow scenarios](./06_Microsoft_365/4.%20M365_Troubleshooting.md) · [M365 intermediate](./06_Microsoft_365/2.%20M365_Intermediate.md) |
| Cannot access shared mailbox, Teams video/meeting, SharePoint, or OneDrive | [M365 resource access](./06_Microsoft_365/4.%20M365_Troubleshooting.md) | [M365 Playbook Cases 2–5, 8–9](./09_IT_Troubleshooting/Incident_Playbooks/M365_Troubleshooting.md) · [M365 advanced](./06_Microsoft_365/3.%20M365_Advanced.md) |
| Guest access, retention/eDiscovery, or hybrid migration problem | [M365 advanced scenarios](./06_Microsoft_365/4.%20M365_Troubleshooting.md) | [M365 advanced](./06_Microsoft_365/3.%20M365_Advanced.md) |

---

## 5. Automation, Cloud, Reliability, and Delivery

| Symptom | Start here |
|---|---|
| PowerShell module, execution policy, remoting, scheduled task, secret, or retry problem | [PowerShell Troubleshooting](./07_PowerShell_Automation/4.%20PowerShell_Troubleshooting.md) |
| Cloud workload cannot reach an endpoint, is unhealthy, or cannot restore data | [Cloud Computing Fundamentals](./04_Cloud_Infrastructure/1.%20Cloud_Computing_Fundamentals.md) |
| AWS/Azure/GCP network, identity, load-balancer, or logging difference | [Cloud Platforms translation guide](./04_Cloud_Infrastructure/2.%20Cloud_Platforms_AWS_GCP_Azure.md) |
| Alert, SLO, incident, or capacity question | [Site Reliability Engineering](./05_SRE_and_DevOps/1.%20Site_Reliability_Engineering.md) |
| Build, deployment, rollback, infrastructure-as-code, or release safety question | [DevOps Methodologies](./05_SRE_and_DevOps/2.%20DevOps_Methodologies.md) |

---

## 6. Hands-On Labs & Incident Playbooks

<details open>
<summary>🛠️ Expand Interactive Training & 30 Incident Playbooks</summary>

- **Interactive Simulator:** [09_IT_Troubleshooting/Interactive_Training/M365_Troubleshooting.md](./09_IT_Troubleshooting/Interactive_Training/M365_Troubleshooting.md) *(Case 01 of 34 live + [Word Companion](./09_IT_Troubleshooting/Interactive_Training/1.%20M365_Troubleshooting.docx))*
- **Incident Playbooks Directory:** [09_IT_Troubleshooting/Incident_Playbooks/README.md](./09_IT_Troubleshooting/Incident_Playbooks/README.md)
  - [Microsoft 365 Incident Playbook (9 Cases)](./09_IT_Troubleshooting/Incident_Playbooks/M365_Troubleshooting.md)
  - [Networking Incident Playbook (11 Cases)](./09_IT_Troubleshooting/Incident_Playbooks/Networking_Troubleshooting.md)
  - [Windows Incident Playbook (10 Cases)](./09_IT_Troubleshooting/Incident_Playbooks/Windows_Troubleshooting.md)

</details>

---

## 7. Contributing a New Scenario

Use the [Troubleshooting Documentation Standard](./Troubleshooting_Standards.md). Add a symptom to this index, link the relevant guide from the Phase `README.md`, label the safety impact of all state-changing actions, and run [Test-Documentation.ps1](./scripts/Test-Documentation.ps1) before submitting the change.
