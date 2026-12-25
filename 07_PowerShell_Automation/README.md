# Phase 7: PowerShell Automation & Scripting

> 🏠 [Repository Home](../README.md) · 🗺️ [Master Roadmap](../Master_Roadmap.md) · 🧭 [Troubleshooting Index](../Troubleshooting_Index.md)

> **"Mastering PowerShell transforms an IT engineer from someone who performs repetitive manual configuration into a systems architect who builds resilient, automated enterprise infrastructure."**

---

## Overview & Progression

This phase provides hands-on documentation structured progressively across three tiers plus a production operations playbook—from core object-oriented pipeline mechanics to high-speed multi-threaded runspaces, direct Microsoft Graph API batching, and autonomous self-healing watchdogs.

```mermaid
flowchart LR
    T1["Tier 1: Beginner Foundations"] --> T2["Tier 2: Intermediate Automation"]
    T2 --> T3["Tier 3: Advanced Systems"]
    T3 --> T4["Operations Playbook"]
```

---

## Document Index

| Guide | Level | File | Core Topics |
| :--- | :--- | :--- | :--- |
| **Tier 1** | Beginner | [1. PowerShell_Beginner.md](./1.%20PowerShell_Beginner.md) | Object pipeline, `Get-Member`, `Test-NetConnection`, IP dumps, Graph & Exchange sessions, M365 license auditing |
| **Tier 2** | Intermediate | [2. PowerShell_Intermediate.md](./2.%20PowerShell_Intermediate.md) | Terminating error handling, `Write-Log`, raw socket port scanning, daily network health script, M365 CSV provisioning, Exchange audit |
| **Tier 3** | Advanced | [3. PowerShell_Advanced.md](./3.%20PowerShell_Advanced.md) | Multi-threaded runspaces, direct REST Graph API `$batch` with HTTP `429` backoff, Event ID `4625` hunting, `pktmon` capture, Teams webhooks |
| **Operations Playbook** | Foundational–Advanced | [4. PowerShell_Troubleshooting.md](./4.%20PowerShell_Troubleshooting.md) | Execution policy & module failures, remoting, scheduled tasks, secrets hygiene, retries, idempotency, safe bulk automation |

---

## Capabilities & Interactive Checklist

<details>
<summary>⚡ Expand Key Capabilities Mastered in Phase 7</summary>

- [ ] **Networking:** Multi-threaded subnet sweeps, custom TCP port probing, `pktmon` packet capture automation, and latency checks.
- [ ] **Microsoft 365:** Bulk user provisioning, license SKU management, mailbox delegation auditing, and Graph API batch queries.
- [ ] **Reliability & Security:** Terminating error trapping, security event log hunting, idempotent scripts, and least-privilege secret handling.

</details>

---

## Next Steps

- Store, version, test, and govern your scripts with **[Phase 8: Version Control](../08_Version_Control/README.md)**
