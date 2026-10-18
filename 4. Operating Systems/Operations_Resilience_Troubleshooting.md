# Cross-Platform Operations Resilience — Backup, Security, Virtualization & Time

This guide covers incidents that cross operating-system boundaries. It complements the Windows, Linux, macOS, UNIX, and embedded troubleshooting guides; it does not replace platform-specific recovery instructions.

> **Safety:** These scenarios can involve production data, security evidence, or broad service impact. Start with read-only checks and use the [Troubleshooting Documentation Standard](../Troubleshooting_Standards.md) before making a change.

---

## Scenario 1: Backup Succeeds but Restore Capability Is Unknown

> **Level:** Advanced
> **Scope:** Data set, host, VM, or business service
> **Safety:** Approval required. Restore only into an isolated target; never test by overwriting production.

### The Problem

Backup jobs report success, but the team has no recent evidence that a file, VM, database, or full service can be restored within its business recovery target.

### Understanding the Cause (Beginner-Friendly)

A backup is a copy. Recovery requires more: the copy must be complete, available, decryptable, compatible with the target system, and usable by the application. The only reliable proof is a controlled restore test.

### Step-by-Step Diagnostic Procedure

1. Identify the service owner, important data, RPO, RTO, retention requirement, backup location, and required encryption/recovery keys.
2. Confirm the latest successful backup is recent enough for the RPO and that its job logs show no warnings or excluded data.
3. Restore a representative point-in-time copy to an isolated host, VM, database, or storage location.
4. Validate contents and application behavior: permissions, data samples, schema, application start, and a representative user action.
5. Measure restore duration, record deviations from the RTO, protect the test data, and clean up the isolated target under the data-retention policy.

### Escalate When

No valid restore point exists, the backup cannot be decrypted, required recovery credentials are unavailable, or a test would touch production data.

---

## Scenario 2: Suspected Ransomware or Security Compromise

> **Level:** Advanced
> **Scope:** One endpoint, server, account, or multiple systems
> **Safety:** Incident response required. Preserve evidence; do not clean, reimage, or reboot unless the security process directs it.

### The Problem

Files are renamed or encrypted, unusual extensions or ransom notes appear, security tools alert on malicious activity, privileged logins look unfamiliar, or many files change rapidly.

### Safe first actions

1. Follow the organization’s incident-response process immediately; record detection time, user/device, alert, and scope.
2. Isolate an affected endpoint from the network only if the response procedure permits it and doing so will not create a safety risk. Preserve power and volatile evidence when instructed.
3. Do not delete suspicious files, disable endpoint protection, reset logs, or use a “cleanup” tool before evidence collection.
4. Identify the last known-good backup and ensure it is protected from the suspected compromised identity.
5. Scope using security telemetry: file activity, endpoint alerts, identities, network connections, and access logs.

### Recovery principles

Recover only after the incident team has contained the cause and validated a clean restore source. Use newly verified credentials, apply the remediation plan, test restored data in isolation where possible, and monitor closely after return to service.

---

## Scenario 3: VM or Container Is Running but the Application Is Unavailable

> **Level:** Intermediate
> **Scope:** One workload, node, or application replica
> **Safety:** Read-only first. Avoid editing a live container or VM outside the declared image/configuration process.

### The Problem

The virtualization or container platform reports that a workload is running, but the application fails health checks, restarts, is slow, cannot reach a dependency, or serves no traffic.

### Understanding the Cause (Beginner-Friendly)

“Running” says that a process or VM exists. It does not confirm that the application is listening, has enough resources, passed readiness checks, can resolve dependencies, or received the right configuration and identity.

### Step-by-Step Diagnostic Procedure

1. Record workload version/image, node/host, restart count, start time, resource limits, readiness/liveness health, and recent deployment/configuration changes.
2. Read platform events and application logs before restarting. Distinguish crash, out-of-memory termination, health-check failure, scheduling failure, and dependency timeout.
3. Check CPU, memory, disk, file descriptors, connection pools, and queue depth against limits and normal baseline.
4. Validate the expected listener/health endpoint from the intended network path; then check DNS, network policy, service discovery, certificate, and dependent service health.
5. Roll back through the approved deployment mechanism if the confirmed failure starts with a release. Do not patch a running image and call that a permanent fix.

### Verification

Verify the workload stays ready through a sustained observation window, receives traffic, completes the critical user action, and no longer produces the original error/restart reason.

---

## Scenario 4: Certificate or Time Error Breaks Sign-In, TLS, or Scheduled Work

> **Level:** Intermediate
> **Scope:** One host, app, identity flow, or service
> **Safety:** Read-only first. Certificate replacement and time-source changes require the service owner’s approval.

### The Problem

Users see a certificate warning, TLS handshake failure, token-validation error, “not yet valid/expired” message, or a scheduled task suddenly fails after a clock change.

### Step-by-Step Diagnostic Procedure

1. Record the exact host name, URL/service, error, client/server time, time zone, and certificate subject/issuer/validity interval.
2. Confirm the client is using the correct hostname. A certificate for `server.example.net` does not validate a request to `10.0.0.5` or `app.example.net` unless it contains that name.
3. Check the full certificate chain, expiration, renewal automation, key-access permissions, and any reverse-proxy/load-balancer termination point.
4. Check time synchronization on both sides. Large drift can make valid tokens/certificates appear invalid and can break scheduled jobs.
5. Renew/replace certificates and correct time sources through the approved process; avoid bypassing TLS verification or setting a clock manually as a permanent fix.

### Verification

Retest with the intended hostname and validate the complete user/service flow. Confirm monitoring now records a valid chain, expected expiration date, and synchronized time.

---

## Cross-Platform Resilience Checklist

- [ ] Critical systems have assigned owners, RPO/RTO, retained backups, and tested restores.
- [ ] Security incidents preserve evidence and follow a defined escalation process.
- [ ] VM/container health includes app readiness, dependency availability, and user-facing verification.
- [ ] Certificate expiry and time drift have monitored alerts with an approved renewal/runbook path.
- [ ] Every recovery or security action is documented in the incident timeline.
