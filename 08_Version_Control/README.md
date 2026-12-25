# Phase 8: Version Control — Git, Collaboration & Enterprise DevSecOps

> 🏠 [Repository Home](../README.md) · 🗺️ [Master Roadmap](../Master_Roadmap.md) · 🧭 [Troubleshooting Index](../Troubleshooting_Index.md)

> **"Without version control, software engineering is just guessing with extra copies. With Git and modern governance, every line of code has a history, an owner, a test suite, and a safe path back."**

---

## Overview & Progression

```mermaid
flowchart LR
    B["Tier 1: Git Basics"] --> I["Tier 2: Team Collaboration"]
    I --> A["Tier 3: Internals & DevSecOps"]
    A --> D["Phase 5: SRE & DevOps"]
```

---

## Document Index

| Guide | Level | File | Core Topics |
| :--- | :--- | :--- | :--- |
| **Tier 1** | Absolute Beginner → Basics | [1. Version_Control_Basics.md](./1.%20Version_Control_Basics.md) | VCS architectures, snapshots vs. deltas, Git vs. GitHub/GitLab/Bitbucket, HTTPS PATs & SSH keys, CLI bootcamp, `init`/`clone`/`status`/`diff`/`add`/`commit`/`push`/`pull` |
| **Tier 2** | Intermediate | [2. Version_Control_Intermediate.md](./2.%20Version_Control_Intermediate.md) | Branch pointers, `HEAD` & detached `HEAD`, FF vs. 3-way vs. squash merges, conflict resolution (`zdiff3`), `git log -S`, tags, `restore`/`--amend`/`reset`/`revert`, PRs, GitHub Flow/GitFlow/TBD |
| **Tier 3** | Advanced | [3. Version_Control_Advanced.md](./3.%20Version_Control_Advanced.md) | Git objects (`blob`/`tree`/`commit`/`tag`), `rebase -i`, `stash`, `reflog`, `cherry-pick`, `bisect`, `worktree`, LFS, hooks, GitHub Actions/GitLab CI/Bitbucket Pipelines, OIDC, SAST/SCA, `CODEOWNERS`, signed commits |

---

## Related Modules

- **[DevOps Methodologies](../05_SRE_and_DevOps/2.%20DevOps_Methodologies.md)** — CI/CD pipelines, Infrastructure as Code, and release safety strategies
- **[Site Reliability Engineering (SRE)](../05_SRE_and_DevOps/1.%20Site_Reliability_Engineering.md)** — Incident management, change velocity, and rollback discipline
- **[PowerShell Automation & Scripting](../07_PowerShell_Automation/README.md)** — Automation scripts managed through version control
- **[CI Documentation Validation Workflow](../.github/workflows/documentation.yml)** — Live GitHub Actions validation running [Test-Documentation.ps1](../scripts/Test-Documentation.ps1)
