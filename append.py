import os

content = """
---

## 21. **Inter-Process Communication (IPC)**

### Precise Topic Nomenclature
**IPC**: Inter-Process Communication.
- **Pipes / Sockets**: Methods of passing data.
- **Shared Memory**: Multiple processes accessing the same RAM block.

### Formal Definition
**Inter-Process Communication (IPC)** refers to the mechanisms an operating system provides to allow processes to manage shared data and coordinate their activities. Since processes are isolated for stability, IPC is required for them to exchange information.

### Functional Utilities
- **Data Transfer:** Moving data from one process (e.g., a web server) to another (e.g., a database).
- **Synchronization:** Coordinating actions so processes do not interfere with each other.

### Specific Use Cases
- **Microservices on a Single Host:** Different services communicating locally via Unix Domain Sockets for high performance.

### Practical Examples
- When you use the pipe operator | in a Linux terminal (e.g., ls | grep "file"), you are using IPC to send the output of ls directly into the input of grep.

### Critical Analysis
**Merits:** Enables complex software to be broken down into smaller, collaborating processes rather than one massive monolith.
**Limitations:** Introduces overhead and complexity; passing messages is slower than a single process reading its own memory.

---

## 22. **Concurrency & Synchronization**

### Precise Topic Nomenclature
**Concurrency**: Multithreading, Parallelism.
- **Mutex**: Mutual Exclusion Object.
- **Semaphore**: Signaling mechanism.

### Formal Definition
**Concurrency** is the execution of multiple instruction sequences at the same time. **Synchronization** is the use of locks (like Mutexes) to ensure that when multiple threads access shared resources, they do not corrupt the data by modifying it simultaneously (a race condition).

### Functional Utilities
- **Data Integrity:** Prevents race conditions and data corruption.
- **Deadlock Prevention:** Ensures systems don't freeze because two processes are waiting on each other indefinitely.

### Specific Use Cases
- **Database Transactions:** Ensuring that if two people try to withdraw the last  from a bank account at the exact same millisecond, only one succeeds.

### Practical Examples
- A **Mutex** acting like the key to a single bathroom: only the person with the key can enter, and others must wait until they are done and return the key.

### Critical Analysis
**Merits:** Absolutely essential for taking advantage of multi-core processors.
**Limitations:** Highly complex to program correctly; bugs (like deadlocks or race conditions) are notoriously difficult to reproduce and fix.

---

## 23. **Virtualization (Hypervisors)**

### Precise Topic Nomenclature
**Virtualization**: Hardware Virtualization.
- **Hypervisor (VMM)**: Virtual Machine Monitor.
- **Type 1**: Bare-metal (e.g., ESXi, Proxmox).
- **Type 2**: Hosted (e.g., VirtualBox, VMware Workstation).

### Formal Definition
**Virtualization** is the creation of a virtual version of something, such as an operating system, a server, or network resources. A **Hypervisor** is the software that creates and runs these Virtual Machines (VMs) by dividing the host hardware's resources.

### Functional Utilities
- **Resource Pooling:** Splitting a massive physical server into dozens of smaller virtual servers.
- **Isolation:** Keeping VMs completely unaware of and separated from each other for security and stability.

### Specific Use Cases
- **Cloud Computing:** AWS EC2 and Google Cloud Compute Engine are entirely based on hypervisors dividing massive data center hardware into rentable VMs.

### Practical Examples
- Running a full instance of Windows 11 inside a window on your macOS laptop using Parallels.

### Critical Analysis
**Merits:** Maximizes hardware utilization (saving money and power) and allows for instant provisioning of servers.
**Limitations:** Introduces a layer of performance overhead compared to running directly on "bare metal."

---

## 24. **Containerization Primitives**

### Precise Topic Nomenclature
**Containerization**: OS-Level Virtualization.
- **Namespaces**: Provide isolation (what a process can see).
- **cgroups**: Control Groups (what a process can use).

### Formal Definition
**Containerization** is a lightweight alternative to full machine virtualization. Instead of virtualizing the hardware, it virtualizes the operating system. It relies heavily on Linux kernel features like **Namespaces** (for isolating processes, networks, and mounts) and **cgroups** (for limiting CPU and RAM usage).

### Functional Utilities
- **Application Isolation:** Packaging an app and all its dependencies into a single, isolated unit.
- **Resource Limiting:** Ensuring one container cannot consume 100% of the server's RAM and crash other containers.

### Specific Use Cases
- **DevOps & Microservices:** Docker and Kubernetes use these primitives to deploy millions of scalable, lightweight containers across the cloud.

### Practical Examples
- Running a Python 2.7 app and a Python 3.9 app on the same server simultaneously without their dependencies conflicting, because they are in separate containers.

### Critical Analysis
**Merits:** Starts in milliseconds (unlike VMs which take minutes to boot); extremely lightweight.
**Limitations:** Weaker isolation than VMs (a kernel panic in one container crashes the whole host since they share the same OS kernel).

---

## 25. **Daemons / Background Services**

### Precise Topic Nomenclature
**Daemon**: Background Process, Service.
- **systemd**: The standard Linux service manager.

### Formal Definition
A **Daemon** is a computer program that runs as a background process, rather than being under the direct control of an interactive user. They are usually instantiated at system startup.

### Functional Utilities
- **Continuous Operation:** Running server software, listening for network requests, or managing hardware silently.
- **Task Scheduling:** Executing periodic tasks (like cron jobs).

### Specific Use Cases
- **Web Servers & Databases:** The 
ginx or mysqld processes running continuously on a Linux server without anyone being logged in.

### Practical Examples
- The Print Spooler service in Windows that sits in the background waiting to send documents to your printer.

### Critical Analysis
**Merits:** Allows servers to operate autonomously without human interaction.
**Limitations:** Misconfigured daemons can silently consume CPU or memory (memory leaks) in the background without the user noticing.

---

## 26. **File Permissions & Access Control (ACLs)**

### Precise Topic Nomenclature
**File Permissions**: Access Rights, Chmod/Chown.
- **ACL**: Access Control List.

### Formal Definition
**File Permissions** are the rules set by the operating system that dictate which users or groups can read, write, or execute a specific file or directory. **Access Control Lists (ACLs)** provide a more granular way to assign these permissions beyond the traditional User/Group/Others model.

### Functional Utilities
- **Security:** Preventing unauthorized users from modifying system files or viewing private data.
- **Execution Control:** Preventing random text files from being run as executable programs.

### Specific Use Cases
- **Multi-Tenant Servers:** Ensuring User A cannot read User B's files on a shared Linux development server.

### Practical Examples
- Running the command chmod 700 secret.txt to ensure only the owner can read, write, or execute the file, blocking everyone else.

### Critical Analysis
**Merits:** Fundamental to the security model of modern, multi-user operating systems.
**Limitations:** Overly restrictive permissions can break applications, while overly loose permissions (like chmod 777) create massive security vulnerabilities.
"""

with open("2. Operating_Systems.md", "a", encoding="utf-8") as f:
    f.write(content)

print("Appended topics to file.")
