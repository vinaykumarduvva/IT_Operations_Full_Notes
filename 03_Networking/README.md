# Phase 3: Networking — Protocols, Architecture, CLI & Diagnostics

> 🏠 [Repository Home](../README.md) · 🗺️ [Master Roadmap](../Master_Roadmap.md) · 🧭 [Troubleshooting Index](../Troubleshooting_Index.md)

> **"A senior network engineer does not guess; they isolate layer by layer. Mastering networking turns mysterious connection drops into deterministic packet-level diagnosis."**

---

## Curriculum Progression

```mermaid
flowchart LR
    B["1. Networking Basics"] --> I["2. Networking Intermediate"]
    I --> A["3. Networking Advanced"]
    A --> C["4. Commands Reference (40+ Tools)"]
    C --> T["5. Enterprise Troubleshooting"]
    T --> P["Incident Playbooks (11 Cases)"]
```

---

## Module Directory

| Tier | Module | Key Coverage | File |
| :---: | :--- | :--- | :--- |
| **3.1** | **Networking Basics** | LAN/WAN/MAN, topologies, switches/routers/firewalls, IPv4, OSI overview | [1. Networking_Basics.md](./1.%20Networking_Basics.md) |
| **3.2** | **Networking Intermediate** | 7-layer OSI deep dive, encapsulation, TCP vs. UDP, CIDR/VLSM subnetting, IPv6, DNS, DHCP | [2. Networking_Intermediate.md](./2.%20Networking_Intermediate.md) |
| **3.3** | **Networking Advanced** | SDN, network automation, load balancing, CDNs, Zero Trust, cloud networking & BGP | [3. Networking_Advanced.md](./3.%20Networking_Advanced.md) |
| **3.4** | **Commands Reference** | 40+ diagnostics (`ping`, `mtr`, `ss`, `ip`, `tcpdump`, `curl`, `dig`, `netsh`, kernel tuning) | [4. Networking_Commands_Reference.md](./4.%20Networking_Commands_Reference.md) |
| **3.5** | **Networking Troubleshooting** | Enterprise DNS chains, rogue DHCP, VLAN/trunk errors, routing loops, VPN flaps, MTU issues | [5. Networking_Troubleshooting.md](./5.%20Networking_Troubleshooting.md) |

---

## Interactive Practice & Next Steps

<details>
<summary>🔎 Quick Layer-by-Layer Triage Reference (Click to expand)</summary>

| Layer | Symptom | First Command / Check |
| :--- | :--- | :--- |
| **L1 Physical** | Link down, CRC errors, flap | Cable/SFP check, `ethtool eth0`, `Get-NetAdapter` |
| **L2 Data Link** | Duplicate IP, missing VLAN tag | `arp -a`, `ip neigh`, MAC table, `802.1Q` trunk check |
| **L3 Network** | Host unreachable, routing loop | `ping`, `tracert`/`mtr`, `ip route` / `route print` |
| **L4 Transport** | Port refused or timeout | `Test-NetConnection -Port`, `ss -tulpn`, `nc -zv` |
| **L7 Application** | TLS failure, HTTP 502/504, NXDOMAIN | `nslookup`/`dig`, `curl -iv`, `openssl s_client` |

</details>

- Practice 11 real-world helpdesk & enterprise networking tickets in **[Incident Playbooks: Networking](../09_IT_Troubleshooting/Incident_Playbooks/Networking_Troubleshooting.md)**
- Scale networking into virtual private clouds in **[Phase 4: Cloud & IT Infrastructure](../04_Cloud_Infrastructure/README.md)**
