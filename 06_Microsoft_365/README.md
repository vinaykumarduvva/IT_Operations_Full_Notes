# Phase 6: Microsoft 365 — Administration, Security & Troubleshooting

> 🏠 [Repository Home](../README.md) · 🗺️ [Master Roadmap](../Master_Roadmap.md) · 🧭 [Troubleshooting Index](../Troubleshooting_Index.md)

> **"In a cloud-first enterprise, Microsoft 365 sits at the intersection of identity, mail flow, endpoint compliance, and real-time collaboration."**

---

## Learning & Diagnostic Architecture

```mermaid
flowchart LR
    B["1. M365 Basics"] --> I["2. M365 Intermediate"]
    I --> A["3. M365 Advanced"]
    A --> T["4. Enterprise Troubleshooting"]
    T --> Lab["Interactive M365 Training Lab"]
    T --> PB["M365 Incident Playbooks (9 Cases)"]
```

---

## Module Directory

| Tier | Guide | Key Coverage | File |
| :---: | :--- | :--- | :--- |
| **6.1** | **M365 Basics** | SaaS model, licensing tiers, productivity apps, Teams/SharePoint fundamentals, user & admin center basics | [1. M365_Basics.md](./1.%20M365_Basics.md) |
| **6.2** | **M365 Intermediate** | Microsoft Entra ID, Entra Connect sync, Conditional Access, Exchange Online, SharePoint/OneDrive, Teams policies, Intune, PowerShell | [2. M365_Intermediate.md](./2.%20M365_Intermediate.md) |
| **6.3** | **M365 Advanced** | Zero Trust, Microsoft Defender suite, PIM, Microsoft Purview (DLP, Retention, eDiscovery), Graph API, hybrid Exchange, migrations, DR | [3. M365_Advanced.md](./3.%20M365_Advanced.md) |
| **6.4** | **M365 Troubleshooting** | Enterprise mail-flow bottlenecks, Entra Connect sync collisions, Teams call jitter, SharePoint permission sprawl, OneDrive sync locks | [4. M365_Troubleshooting.md](./4.%20M365_Troubleshooting.md) |

---

## Hands-On M365 Troubleshooting Labs

- **Interactive Training Course (Cases 01–04 / 34):** [Interactive M365 Troubleshooting Lab](../09_IT_Troubleshooting/Interactive_Training/M365_Troubleshooting.md)
- **9 Real-World Support Incidents:** [M365 Incident Playbooks](../09_IT_Troubleshooting/Incident_Playbooks/M365_Troubleshooting.md)
- **M365 Graph & Bulk Automation:** [Phase 7: PowerShell Automation](../07_PowerShell_Automation/README.md)
