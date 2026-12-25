# Phase 1: Core Engineering Fundamentals

> 🏠 [Repository Home](../README.md) · 🗺️ [Master Roadmap](../Master_Roadmap.md) · 🧭 [Troubleshooting Index](../Troubleshooting_Index.md)

> **"Every cloud architect, network engineer, and SRE relies on four foundational pillars: how hardware executes code, how operating systems manage resources, how the Internet connects networks, and how computers exchange data safely."**

---

## Learning Flow

```mermaid
flowchart LR
    A["1. Computer Fundamentals"] --> B["2. Operating Systems"]
    B --> C["3. Internet and Components"]
    C --> D["4. Computer Communications"]
    D --> E["5. Troubleshooting Foundations"]
    E --> F["Phase 2: Operating Systems"]
    E --> G["Phase 3: Networking"]
```

---

## Module Directory

| # | Module | Focus Areas | File |
| :---: | :--- | :--- | :--- |
| **1.1** | **Computer Fundamentals** | IPO cycle, CPU/ALU/CU, Von Neumann architecture, RAM/ROM/cache, binary, logic gates | [1. Computer_Fundamentals.md](./1.%20Computer_Fundamentals.md) |
| **1.2** | **Operating Systems** | Kernel vs. user space, CPU scheduling, virtual memory, paging/TLB, file systems | [2. Operating_Systems.md](./2.%20Operating_Systems.md) |
| **1.3** | **Internet & Its Components** | Network of networks, Internet vs. WWW, ISPs, submarine cables, BGP, DNS & routing fabric | [3. Internet_and_Components.md](./3.%20Internet_and_Components.md) |
| **1.4** | **Computer Communications** | Transmission media, simplex/half/full duplex, modulation, switching, protocols & framing | [4. Computer_Communications.md](./4.%20Computer_Communications.md) |
| **1.5** | **Troubleshooting Foundations** | Safe intake, 5-minute triage, least-disruptive fixes, and escalation checklist | [5. Troubleshooting_Foundations.md](./5.%20Troubleshooting_Foundations.md) |

---

## Interactive Readiness Checklist

<details>
<summary>📋 Expand Phase 1 Mastery Checklist (Click to track your progress)</summary>

- [ ] Explain the **Input → Process → Output → Storage** lifecycle and CPU fetch-decode-execute cycle.
- [ ] Differentiate **monolithic, microkernel, and hybrid** OS architectures plus process vs. thread scheduling.
- [ ] Distinguish **the Internet** (physical network infrastructure) from **the World Wide Web** (HTTP/HTML service).
- [ ] Trace the five elements of data communication (Sender, Message, Medium, Protocol, Receiver).
- [ ] Complete a safe, read-only-first **5-minute troubleshooting intake** before changing system state.

</details>

---

## Next Steps

- Deep dive into platform internals with **[Phase 2: Operating Systems](../02_Operating_Systems/README.md)**
- Advance into packet transport and subnetting with **[Phase 3: Networking](../03_Networking/README.md)**
