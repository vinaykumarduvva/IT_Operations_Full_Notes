# Module: Version Control — Git, Collaboration & Enterprise DevSecOps

> **"Without version control, software engineering is just guessing with extra copies. With Git and modern governance, every line of code has a history, an owner, a test suite, and a safe path back."**

---

## Overview & Progression

This module provides structured, textbook-style study notes across three progressive tiers — taking you from basic terminal navigation and local Git commits to collaborative branching workflows, history manipulation, CI/CD pipeline automation, and enterprise DevSecOps governance.

```text
┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                 VERSION CONTROL CURRICULUM                                        │
├───────────────────────────────────┬───────────────────────────────────┬───────────────────────────┤
│ Tier 1: Basics                    │ Tier 2: Intermediate              │ Tier 3: Advanced          │
├───────────────────────────────────┼───────────────────────────────────┼───────────────────────────┤
│ • Local, Centralized & Distributed│ • Branching & Fast-Forward vs.    │ • Interactive Rebase      │
│   VCS Principles (Git, SVN, Hg)   │   3-Way Merges                    │ • Stashing & git clean    │
│ • Git vs. GitHub/GitLab/Bitbucket │ • Merge Conflict Resolution       │ • git reset & git reflog  │
│ • CLI Navigation (cd, pwd, ls)    │ • git log, --amend & Rollbacks  │ • Selective Cherry-Pick   │
│ • git init, git clone & Config    │ • git restore vs. git revert      │ • GitLab CI & Bitbucket   │
│ • Working Tree, Staging, Commit,  │ • Pull/Merge Requests & Upstream  │   Pipelines (DevSecOps)   │
│   diff, push & pull               │ • GitHub Flow, GitFlow & TBD      │ • CODEOWNERS & Governance │
└───────────────────────────────────┴───────────────────────────────────┴───────────────────────────┘
```

---

## Document Index

| Guide | Level | File | Core Topics |
|---|---|---|---|
| **Tier 1** | Basics | [1. Version_Control_Basics.md](./1.%20Version_Control_Basics.md) | VCS architectures (local, centralized, distributed), Git vs. remote platforms, terminal navigation, setup/configuration, `.gitignore`, and core `status`/`add`/`commit`/`diff`/`push`/`pull` lifecycle. |
| **Tier 2** | Intermediate | [2. Version_Control_Intermediate.md](./2.%20Version_Control_Intermediate.md) | Branch pointers, fast-forward vs. 3-way merges, resolving merge conflicts, inspecting history with `git log`, `git commit --amend`, safe rollbacks (`git restore`, `git revert`), PR/MR peer reviews, upstream tracking, and branching strategies. |
| **Tier 3** | Advanced | [3. Version_Control_Advanced.md](./3.%20Version_Control_Advanced.md) | Interactive rebasing (`git rebase -i`), stashing, tree resets (`--soft`/`--mixed`/`--hard`), `git reflog` recovery, cherry-picking, `git clean`, DevSecOps CI/CD pipelines (GitLab CI/CD, Bitbucket Pipelines, GitHub Actions), branch protection, `CODEOWNERS`, signed commits, audit logs, and AI-assisted security remediation. |

---

## Related Curriculum Modules

- **[DevOps Methodologies](../8.%20DevOps_Methodologies.md):** Continuous Integration/Delivery, Infrastructure as Code, and release safety strategies.
- **[Site Reliability Engineering (SRE)](../7.%20Site_Reliability_Engineering.md):** Incident management, change velocity, and rollback discipline.
- **[PowerShell Automation & Scripting](../5.%20PowerShell_Automation/README.md):** Scripting and automation patterns stored and deployed via version-controlled repositories.
