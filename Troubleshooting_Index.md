# Troubleshooting Index — Start with the Symptom

Use this index when you know **what is wrong** but not which technology owns the problem. Begin with [Troubleshooting Foundations](./1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) for safe intake and evidence collection, then select the most specific guide below.

> **Safety:** A symptom can have more than one cause. Start with the linked guide’s read-only checks and do not apply a change from a later step until the earlier tests support it.

---

## 1. Urgent: Stop, Protect, and Escalate

| Symptom | First action | Next guide |
|---|---|---|
| Suspected malware, phishing, data exposure, or lost device | Disconnect safely if instructed by security; preserve evidence; report immediately | [Foundations: escalation](./1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) |
| Clicking disk, SMART/storage errors, corruption, or recovery prompt | Stop writes; check backup/recovery status | [Operating-system guides](./4.%20Operating%20Systems/README.md) |
| Many users cannot work or a production service is unavailable | Define scope, check service health and change records | [SRE incident response](./7.%20Site_Reliability_Engineering.md) |
| Device heat, smoke, liquid damage, or swollen battery | Power down safely and request hardware service | [Foundations: power/display](./1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) |

---

## 2. Device, Operating System, and Application

| Symptom | Start here | Specialist guide |
|---|---|---|
| Device will not turn on or display is blank | [Foundations: power/display](./1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) | [Windows](./4.%20Operating%20Systems/Windows/Windows_Troubleshooting.md), [macOS](./4.%20Operating%20Systems/macOS/macOS_Troubleshooting.md) |
| Computer is slow, freezes, or runs out of disk space | [Foundations: performance](./1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) | [Windows](./4.%20Operating%20Systems/Windows/Windows_Troubleshooting.md), [Linux](./4.%20Operating%20Systems/Linux/Linux_Troubleshooting.md) |
| Windows profile is temporary, blank, or cannot sign in | [Windows profile scenario](./4.%20Operating%20Systems/Windows/Windows_Troubleshooting.md) | [Foundations: account access](./1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) |
| Linux stops in emergency mode or before login | [Linux boot recovery](./4.%20Operating%20Systems/Linux/Linux_Troubleshooting.md) | [Operations resilience](./4.%20Operating%20Systems/Operations_Resilience_Troubleshooting.md) |
| Mac stops at startup, FileVault, or login | [macOS startup and sign-in](./4.%20Operating%20Systems/macOS/macOS_Troubleshooting.md) | [macOS advanced guide](./4.%20Operating%20Systems/macOS/macOS_Troubleshooting.md) |
| Application crashes, opens no files, or is incompatible | [Foundations: app/file](./1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) | [Windows app troubleshooting](./4.%20Operating%20Systems/Windows/Windows_Troubleshooting.md) |
| Background service will not start | [Windows service troubleshooting](./4.%20Operating%20Systems/Windows/Windows_Troubleshooting.md) | [Linux service troubleshooting](./4.%20Operating%20Systems/Linux/Linux_Troubleshooting.md) |
| VM, container, backup, certificate, or time issue | [Operations resilience](./4.%20Operating%20Systems/Operations_Resilience_Troubleshooting.md) | [Cloud fundamentals](./5.%20Cloud_Computing_Fundamentals.md) |

---

## 3. Network and Internet Access

| Symptom | Start here | Continue with |
|---|---|---|
| One device cannot connect | [One-device Layer 1–3 triage](./2.%20Networking/5.%20Networking_Troubleshooting.md) | [Foundations: network](./1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) |
| Valid network but websites do not resolve | [Networking DNS scenario](./2.%20Networking/5.%20Networking_Troubleshooting.md) | [Networking commands reference](./2.%20Networking/4.%20Networking_Commands_Reference.md) |
| Wi-Fi drops or cannot authenticate | [Networking Wi-Fi scenario](./2.%20Networking/5.%20Networking_Troubleshooting.md) | [Networking intermediate](./2.%20Networking/2.%20Networking_Intermediate.md) |
| VPN, firewall, TLS/certificate, or NAT problem | [Networking troubleshooting](./2.%20Networking/5.%20Networking_Troubleshooting.md) | [Cloud platforms](./6.%20Cloud_Platforms_AWS_GCP_Azure.md) |
| IPv6, BGP, load balancer, cloud route, or reverse proxy issue | [Networking advanced scenarios](./2.%20Networking/5.%20Networking_Troubleshooting.md) | [Cloud platforms](./6.%20Cloud_Platforms_AWS_GCP_Azure.md) |

---

## 4. Identity and Microsoft 365

| Symptom | Start here | Continue with |
|---|---|---|
| Cannot sign in, reset password, or complete MFA | [M365 sign-in scenario](./3.%20Microsoft%20365/4.%20M365_Troubleshooting.md) | [Foundations: account access](./1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) |
| Email is delayed, missing, rejected, or quarantined | [M365 mail-flow scenarios](./3.%20Microsoft%20365/4.%20M365_Troubleshooting.md) | [M365 intermediate](./3.%20Microsoft%20365/2.%20M365_Intermediate.md) |
| Cannot access a shared mailbox, Team, SharePoint site, or OneDrive file | [M365 resource access](./3.%20Microsoft%20365/4.%20M365_Troubleshooting.md) | [M365 advanced](./3.%20Microsoft%20365/3.%20M365_Advanced.md) |
| Guest access, retention/eDiscovery, or hybrid migration problem | [M365 advanced scenarios](./3.%20Microsoft%20365/4.%20M365_Troubleshooting.md) | [M365 advanced](./3.%20Microsoft%20365/3.%20M365_Advanced.md) |

---

## 5. Automation, Cloud, Reliability, and Delivery

| Symptom | Start here |
|---|---|
| PowerShell module, execution policy, remoting, scheduled task, secret, or retry problem | [PowerShell Troubleshooting](./5.%20PowerShell_Automation/4.%20PowerShell_Troubleshooting.md) |
| Cloud workload cannot reach an endpoint, is unhealthy, or cannot restore data | [Cloud Computing Fundamentals](./5.%20Cloud_Computing_Fundamentals.md) |
| AWS/Azure/GCP network, identity, load-balancer, or logging difference | [Cloud Platforms translation guide](./6.%20Cloud_Platforms_AWS_GCP_Azure.md) |
| Alert, SLO, incident, or capacity question | [Site Reliability Engineering](./7.%20Site_Reliability_Engineering.md) |
| Build, deployment, rollback, infrastructure-as-code, or release safety question | [DevOps Methodologies](./8.%20DevOps_Methodologies.md) |

---

## 6. Contributing a New Scenario

Use the [Troubleshooting Documentation Standard](./Troubleshooting_Standards.md). Add a symptom to this index, link the relevant guide from the module README, label the safety impact of all state-changing actions, and run the documentation validation script before submitting the change.
