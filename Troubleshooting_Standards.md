# Troubleshooting Documentation Standard

This standard applies to every troubleshooting scenario in this repository. It keeps beginner guidance safe and makes advanced procedures predictable, reviewable, and easy to hand off.

---

## 1. Scenario Contract

Every new or revised scenario must include these elements, in this order:

| Element | What it answers |
|---|---|
| **Title** | What observable problem does this scenario solve? |
| **Level** | Is it Foundational, Intermediate, or Advanced? |
| **Impact and scope** | Is one user, device, service, site, or the whole tenant affected? |
| **The problem** | What the reader sees, including useful error text or symptoms. |
| **Explanation** | A plain-language description of the system component or dependency that may be failing. |
| **Safe first checks** | Read-only, reversible steps that narrow the problem. |
| **Diagnosis** | Ordered tests; each one says what its result means. |
| **Remediation** | The smallest approved change that addresses the confirmed cause. |
| **Verification** | The exact test that proves the problem is resolved. |
| **Escalation and evidence** | When to stop and what evidence to pass to the next team. |

Use the existing headings **The Problem**, **Understanding the Cause (Beginner-Friendly)**, and **Step-by-Step Diagnostic Procedure** where they already fit the document. The content beneath them must still meet this contract.

### Level definitions

| Level | Intended reader | Typical actions |
|---|---|---|
| **Foundational** | End user or new support technician | Observe, restart an app, check cable/signal, compare a working device, collect evidence. |
| **Intermediate** | Administrator with service access | Read logs, inspect configuration, validate dependencies, perform an approved reversible change. |
| **Advanced** | Specialist or change-authorized engineer | Analyze traces, change routing/identity/security policy, recover storage, or tune production capacity. |

---

## 2. Safety Labels

Put one of these labels directly above any command or action that changes state:

| Label | Meaning |
|---|---|
| **Read-only** | Inspects configuration, status, logs, or metrics. It should not change the system. |
| **Reversible change** | Alters state but can normally be undone, such as restarting a service or clearing a user cache. State the rollback. |
| **Approval required** | Can affect other users, security, access, routing, policy, or a production service. State who must approve it. |
| **Data-risk action** | Can remove data, invalidate recovery options, overwrite files, or make forensic analysis harder. Require a backup/recovery check and an explicit stop condition. |

### Examples

```text
> **Read-only:** This command lists active firewall rules.

> **Reversible change:** This restarts the service and interrupts current requests. Record the prior state; restart only in an approved window.

> **Data-risk action:** Do not run this filesystem repair on a mounted volume. Confirm the device, backup status, and recovery plan first.
```

Never include a real password, private key, API token, recovery key, personal document, or customer data in examples, screenshots, or tickets.

---

## 3. Evidence and Handoff

Every scenario should tell the reader to capture only the evidence needed to continue:

```text
Impact and scope:
Start time and time zone:
Exact error and correlation/request ID:
Affected user, device, service, or resource:
First failed test and last successful test:
Recent change:
Read-only evidence collected:
Change attempted and verification result:
```

Redact identifiers when they are not necessary to diagnose the issue. Escalate immediately for data exposure, malware, a failed backup/restore, a production outage, hardware safety risk, or possible data loss.

---

## 4. Reusable Scenario Template

```markdown
## Scenario: [Observable symptom]

> **Level:** Foundational | Intermediate | Advanced
> **Scope:** [one user/device | multiple users | service | tenant-wide]
> **Safety:** [read-only first; approval/change requirements]

### The Problem

### Understanding the Cause (Beginner-Friendly)

### Step-by-Step Diagnostic Procedure

#### Step 1: Safe first check

> **Read-only:** Explain what this test does.

#### Step 2: Interpret the result

#### Step 3: Remediate the confirmed cause

> **Approval required:** State impact, rollback, and owner.

#### Step 4: Verify and document

### Escalate When
```

---

## 5. Writing and Command Rules

1. Start with symptoms, not product jargon.
2. Explain an acronym before using it repeatedly.
3. State the supported operating system, service, or platform where a command is platform-specific.
4. Mark commands that might be unavailable on newer systems as **legacy** and provide a current alternative where possible.
5. Do not use a success message as proof of a fix. Include a functional verification, such as opening the intended file, completing an authenticated request, or verifying an expected monitoring signal.
6. Prefer least-privilege, group-based, and reversible changes. Do not weaken MFA, TLS validation, endpoint protection, or firewall policy merely to make a test pass.
7. Use a sample name such as `user@contoso.com`, never a real identity.

---

## 6. Review Checklist

Before merging a documentation change, confirm:

- [ ] The title describes a user-visible symptom.
- [ ] The level, scope, and safety conditions are clear.
- [ ] The first actions are read-only or easily reversible.
- [ ] State-changing commands are labeled and have a rollback or stop condition.
- [ ] Examples contain no secrets or sensitive data.
- [ ] A verification step proves the expected outcome.
- [ ] An escalation path states what evidence to include.
- [ ] Relative links and Markdown fences pass the repository documentation check.

See the [Troubleshooting Index](./Troubleshooting_Index.md) to locate the relevant guide from a symptom, and begin unfamiliar incidents with the [Troubleshooting Foundations field guide](./1.%20Fundamentals/5.%20Troubleshooting_Foundations.md).
