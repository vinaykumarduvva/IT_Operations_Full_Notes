# Module: Version Control — Git, Collaboration & Enterprise DevSecOps

> **"Without version control, software engineering is just guessing with extra copies. With Git and modern governance, every line of code has a history, an owner, a test suite, and a safe path back."**

---

## Overview & Progression

This module provides exhaustive, textbook-style study notes across three progressive tiers — starting from **absolute zero** (what a terminal is, why version control exists, and your very first Git commit) through **intermediate team collaboration** (branching internals, merge conflict resolution, safe rollbacks, Pull/Merge Requests) and **advanced enterprise operations** (Git object internals, interactive rebase, `reflog` disaster recovery, GitLab CI/CD & Bitbucket Pipelines, DevSecOps scanning, `CODEOWNERS`, signed commits, and compliance governance).

```text
┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                 VERSION CONTROL CURRICULUM                                        │
├───────────────────────────────────┬───────────────────────────────────┬───────────────────────────┤
│ Tier 1: Basics (Zero to Hero)     │ Tier 2: Intermediate              │ Tier 3: Advanced          │
├───────────────────────────────────┼───────────────────────────────────┼───────────────────────────┤
│ • VCS Architectures (Local/CVCS/  │ • Commit DAG, HEAD & Detached HEAD│ • Git Object Internals    │
│   DVCS) & Snapshots vs. Deltas    │ • Fast-Forward, 3-Way & Squash    │   (Blob/Tree/Commit/Tag)  │
│ • Git vs. GitHub/GitLab/Bitbucket │   Merges + git pull modes         │ • Interactive Rebase (-i) │
│ • HTTPS (PAT) vs. SSH Keys        │ • Conflict Markers (zdiff3),      │ • Stash, Reset & Reflog   │
│ • Terminal Bootcamp (pwd, ls, cd) │   Binary & Delete Conflicts       │ • Cherry-Pick, Bisect,    │
│ • git init, .git/, git clone      │ • Deep git log (-S) & Tags        │   Worktrees, Clean & LFS  │
│ • Core Lifecycle: status, diff,   │ • Rollbacks: restore, --amend,    │ • Hooks, GitLab CI/CD,    │
│   .gitignore, add, commit, push,  │   reset vs. git revert            │   Bitbucket & GH Actions  │
│   fetch, pull & Vim rescue        │ • PRs/MRs, Fork/Upstream & Models │ • Secret Scrubbing, OIDC, │
│                                   │   (GitHub Flow, GitFlow, TBD)     │   CODEOWNERS & Governance │
└───────────────────────────────────┴───────────────────────────────────┴───────────────────────────┘
```

---

## Document Index

| Guide | Level | File | Core Topics |
|---|---|---|---|
| **Tier 1** | Absolute Beginner → Basics | [1. Version_Control_Basics.md](./1.%20Version_Control_Basics.md) | Why VCS exists, Local vs. Centralized vs. Distributed VCS, snapshots vs. deltas, Git vs. GitHub/GitLab/Bitbucket/Azure Repos, HTTPS PATs & SSH keys, CLI terminal bootcamp, Git install & config (`autocrlf`, scopes), `git init` (`.git/` layout), `git clone`, `.gitignore`, full working lifecycle (`status`, `diff`, `add`, `commit`, `mv`/`rm`, `push`, `fetch`, `pull`), and beginner troubleshooting (including exiting Vim). |
| **Tier 2** | Intermediate | [2. Version_Control_Intermediate.md](./2.%20Version_Control_Intermediate.md) | Branch pointers, `HEAD` & Detached `HEAD`, `switch`/`branch`/`checkout`, Fast-Forward vs. 3-Way vs. Squash merges, `git pull` modes, resolving text/binary/modify-delete conflicts, `git log` pickaxe search, `git blame`, Semantic Versioning tags, undo decision matrix (`restore`, `--amend`, `reset`, `revert`), upstream fork sync, PR/MR reviews, and branching models (GitHub Flow, GitFlow, GitLab Flow, Trunk-Based Development). |
| **Tier 3** | Advanced | [3. Version_Control_Advanced.md](./3.%20Version_Control_Advanced.md) | Git internals (`blob`, `tree`, `commit`, `tag`, `git cat-file`, `git gc`), rebasing & `git rebase -i` (`autosquash`, `--onto`, `--force-with-lease`), `git stash`, `git reset` (`--soft`/`--mixed`/`--hard`), `git reflog` & `git fsck` recovery, `git cherry-pick`, `git clean`, `git bisect`, `git worktree`, Git LFS, client/server hooks, GitLab CI/CD, Bitbucket Pipelines, GitHub Actions, OIDC, SAST/SCA/Secret Push Protection, `git filter-repo`, branch rulesets, `CODEOWNERS`, GPG/SSH commit signing, audit trails, and AI-assisted remediation governance. |

---

## Related Curriculum Modules

- **[DevOps Methodologies](../8.%20DevOps_Methodologies.md):** Continuous Integration/Delivery, Infrastructure as Code, and release safety strategies.
- **[Site Reliability Engineering (SRE)](../7.%20Site_Reliability_Engineering.md):** Incident management, change velocity, and rollback discipline.
- **[PowerShell Automation & Scripting](../5.%20PowerShell_Automation/README.md):** Scripting and automation patterns stored and deployed via version-controlled repositories.
