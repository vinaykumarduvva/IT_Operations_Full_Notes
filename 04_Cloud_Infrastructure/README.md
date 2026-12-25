# Phase 4: Cloud & IT Infrastructure

> 🏠 [Repository Home](../README.md) · 🗺️ [Master Roadmap](../Master_Roadmap.md) · 🧭 [Troubleshooting Index](../Troubleshooting_Index.md)

> **"Cloud computing does not remove operational responsibility—it shifts which layers the provider manages and which remain yours across identity, networking, resilience, and recovery."**

---

## Traffic & Troubleshooting Flow

```mermaid
flowchart LR
    U["Client"] --> D["DNS & CDN / WAF"]
    D --> L["Load Balancer"]
    L --> N["VPC / VNet Route & Firewall"]
    N --> C["Compute (VM / Container / Function)"]
    C --> S["Managed DB / Storage / Keys"]
```

---

## Module Directory

| # | Guide | Focus Areas | File |
| :---: | :--- | :--- | :--- |
| **4.1** | **Cloud Computing Fundamentals** | IaaS/PaaS/SaaS/Serverless, shared responsibility, VMs vs. containers, RPO/RTO, unreachable-workload & backup-restore scenarios | [1. Cloud_Computing_Fundamentals.md](./1.%20Cloud_Computing_Fundamentals.md) |
| **4.2** | **Cloud Platforms (AWS, Azure, GCP)** | Cross-cloud service translation table, 5-tuple security/route conflicts, HTTP `502`/`503`/`504`, hybrid BGP routing, targeted packet evidence | [2. Cloud_Platforms_AWS_GCP_Azure.md](./2.%20Cloud_Platforms_AWS_GCP_Azure.md) |

---

## Quick Multi-Cloud Mapping

<details>
<summary>☁️ Expand AWS ↔ Azure ↔ Google Cloud Quick Reference</summary>

| Capability | AWS | Azure | Google Cloud |
| :--- | :--- | :--- | :--- |
| **Virtual Machine** | EC2 | Azure VMs | Compute Engine |
| **Containers** | ECS / EKS | Container Apps / AKS | Cloud Run / GKE |
| **Virtual Network** | VPC | VNet | VPC Network |
| **Firewall Policy** | Security Group / NACL | NSG / Azure Firewall | VPC Firewall / Hierarchical Policy |
| **Identity & Audit** | IAM / CloudTrail | Entra ID / Activity Log | Cloud IAM / Cloud Audit Logs |
| **Observability** | CloudWatch | Azure Monitor / Log Analytics | Cloud Monitoring / Logging |

</details>

---

## Next Steps

- Learn reliability engineering, SLOs, CI/CD, and IaC safety in **[Phase 5: SRE & DevOps](../05_SRE_and_DevOps/README.md)**
