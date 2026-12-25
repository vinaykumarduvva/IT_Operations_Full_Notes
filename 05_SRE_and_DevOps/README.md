# Phase 5: Site Reliability Engineering (SRE) & DevOps

> 🏠 [Repository Home](../README.md) · 🗺️ [Master Roadmap](../Master_Roadmap.md) · 🧭 [Troubleshooting Index](../Troubleshooting_Index.md)

> **"The goal of SRE and DevOps is not to eliminate failure—it is to make reliability measurable, automate repetitive toil, and make every deployment observable and safely reversible."**

---

## Continuous Delivery & Reliability Loop

```mermaid
flowchart LR
    P["Plan & Code"] --> B["CI Build & Test"]
    B --> D["CD / Progressive Rollout"]
    D --> O["Observe (SLI / Golden Signals)"]
    O --> I["Incident Response & Rollback"]
    I --> R["Blameless Review & Automation"]
    R --> P
```

---

## Module Directory

| # | Guide | Focus Areas | File |
| :---: | :--- | :--- | :--- |
| **5.1** | **Site Reliability Engineering (SRE)** | SLIs, SLOs, SLAs, error budgets, toil reduction, Four Golden Signals, actionable alerting, incident lifecycle, blameless postmortems | [1. Site_Reliability_Engineering.md](./1.%20Site_Reliability_Engineering.md) |
| **5.2** | **DevOps Methodologies** | CI/CD evidence, IaC plan-before-apply & drift detection, Rolling/Blue-Green/Canary/Feature Flags, pipeline failure triage, backward-compatible rollbacks | [2. DevOps_Methodologies.md](./2.%20DevOps_Methodologies.md) |

---

## Related Engineering Modules

- **Version Control & CI/CD Governance:** [Phase 8: Version Control](../08_Version_Control/README.md)
- **Automation & Self-Healing Watchdogs:** [Phase 7: PowerShell Automation](../07_PowerShell_Automation/README.md)
- **Cloud Architecture & Platform Operations:** [Phase 4: Cloud & IT Infrastructure](../04_Cloud_Infrastructure/README.md)
