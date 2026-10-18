# Other Operating Systems Troubleshooting — Real-World Scenarios & Diagnostic Procedures

> **"In embedded and real-time systems, software failures don't just produce error dialogs — they burn silicon, miss physical deadlines, drain batteries, or trigger hardware watchdog reboots. Troubleshooting requires diagnosing software, kernel data structures, and physical electrical signals simultaneously."**

**New to troubleshooting?** Begin with the shared [Troubleshooting Foundations field guide](../../1.%20Fundamentals/5.%20Troubleshooting_Foundations.md) for safe first checks, data-protection warnings, and an escalation checklist.

**Scenario convention:** Follow the [Troubleshooting Documentation Standard](../../Troubleshooting_Standards.md) for levels, safety labels, verification, and escalation evidence.

---

## Scenario 1: Priority Inversion & Deadlock in a Real-Time OS (RTOS)

### The Problem
In an industrial robotic controller or avionics subsystem running FreeRTOS, Zephyr, or QNX, a high-priority, time-critical task (e.g., motor trajectory control or sensor telemetry) intermittently misses its execution deadline or completely stops executing. Meanwhile, low-priority logging and telemetry tasks appear to function intermittently. The system eventually triggers a safety fault and halts.

### Understanding the Cause
This is the classic **Priority Inversion Problem** (the exact bug that afflicted the Mars Pathfinder in 1997):
1. A **Low-Priority Task ($T_L$)** acquires a shared resource lock (Mutex $M$, such as a shared I2C bus or memory buffer).
2. A **High-Priority Task ($T_H$)** wakes up on a timer tick, preempts $T_L$, and attempts to acquire Mutex $M$. Since $M$ is held by $T_L$, $T_H$ blocks and enters the `Blocked` state.
3. A **Medium-Priority Task ($T_M$)** (such as a background network heartbeat) wakes up. Because $T_M$ has a higher priority than $T_L$, and because $T_M$ does not need Mutex $M$, the scheduler runs $T_M$.
4. **The Failure:** $T_L$ is starved of CPU time by $T_M$. Because $T_L$ cannot run, it can never release Mutex $M$. Consequently, $T_H$ remains blocked indefinitely behind $T_M$—a lower-priority task indirectly starves a higher-priority task.

```text
Priority
   ▲
High │   [Task H Requests Mutex M] ──────────────────────────▶ BLOCKED indefinitely!
     │                                                         ▲
Med  │                   [Task M Preempts Task L] ─────────────┼── (Starves Task H!)
     │                                                         │
Low  │   [Task L Holds Mutex M] ── (Preempted by Task M) ──────┘
     └────────────────────────────────────────────────────────────────▶ Time
```

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Trace Task States & Execution Timeline
Real-time tracing tools record every context switch and semaphore transaction at microsecond resolution:
- **Segger SystemView / Percepio Tracealyzer:** Connect a J-Link debugger to the target board and stream kernel event buffers via SEGGER Real-Time Transfer (RTT).
- **Inspect the Timeline:**
  - Locate the point where $T_H$ transitions into `eBlocked`.
  - Check the owner of the mutex $T_H$ is waiting on.
  - Observe if intermediate tasks ($T_M$) are executing while $T_L$ remains in the `Ready` list unable to reach the CPU.

#### Step 2: Inspect Mutex Type in Source Code
Check how the synchronization primitive was created:
```c
// INCORRECT: Using a Binary Semaphore for mutual exclusion in FreeRTOS
SemaphoreHandle_t xSem = xSemaphoreCreateBinary();
// Binary semaphores DO NOT implement priority inheritance!
```
In FreeRTOS, binary semaphores (`xSemaphoreCreateBinary()`) have no concept of task ownership. The kernel cannot know which task is holding the lock, so it **cannot** elevate that task's priority!

#### Step 3: Verify and Apply the Fix

##### Fix 1: Switch to Mutexes with Priority Inheritance Protocol (PIP)
Always use true Mutexes (`xSemaphoreCreateMutex()`) rather than binary semaphores for resource protection:
```c
// CORRECT: Mutex with built-in Priority Inheritance
SemaphoreHandle_t xMutex = xSemaphoreCreateMutex();

// Ensure priority inheritance is enabled in FreeRTOSConfig.h:
#define configUSE_MUTEXES 1
```

##### Fix 2: In POSIX / QNX Environments
Explicitly configure the mutex attribute for priority inheritance:
```c
pthread_mutexattr_t attr;
pthread_mutexattr_init(&attr);
pthread_mutexattr_setprotocol(&attr, PTHREAD_PRIO_INHERIT);
pthread_mutex_init(&my_mutex, &attr);
```

##### Fix 3: Lock-Free / Queue Architecture (Best Practice)
Eliminate shared mutexes entirely. Designate a single "Gatekeeper Task" that exclusively owns the shared hardware peripheral (e.g., I2C bus). All other tasks send request packets to the gatekeeper via a thread-safe message queue (`xQueueSend()`).

---

## Scenario 2: ARM Cortex-M Hard Fault & Kernel Panic

### The Problem
An embedded microcontroller running an RTOS crashes abruptly. The CPU ceases executing application code and traps permanently inside the default infinite loop exception handler:
```c
void HardFault_Handler(void) {
    while (1) { } // Execution trapped here forever!
}
```

### Understanding the Cause
On ARM Cortex-M processors (M0+, M3, M4, M7, M33), a **Hard Fault** occurs when an unrecoverable exception takes place. Common causes:
1. **Precise Bus Fault:** Dereferencing a NULL or invalid pointer (e.g., reading address `0x00000000` or writing to unmapped memory `0xCCCCCCCC`).
2. **Unaligned Memory Access:** Attempting to read a 32-bit word from an unaligned address when the alignment check bit (`CCR.UNALIGN_TRP`) is set.
3. **Usage Fault / Invalid State:** Executing undefined instructions or attempting an illegal state transition (e.g., executing code in ARM mode instead of Thumb-2 mode).
4. **Stack Overflow:** The active task stack grows beyond its allocated memory boundary and overwrites adjacent memory or hits unmapped space.

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Extract the Hardware Stack Frame
When a Cortex-M CPU enters an exception handler, hardware automatically pushes 8 core registers onto the active stack (either the **Main Stack Pointer [MSP]** or **Process Stack Pointer [PSP]**):

```text
Stack Top (Lowest Address)
  ┌───────────────────────────────────┐
  │ R0                                │
  │ R1                                │
  │ R2                                │
  │ R3                                │
  │ R12                               │
  │ LR (Link Register - Return Addr)  │
  │ PC (Program Counter - FAULT LOC!) │ ◀── Exact instruction that caused crash!
  │ xPSR (Program Status Register)    │
  └───────────────────────────────────┘
```

#### Step 2: Implement a Diagnostic HardFault Handler
Replace the empty `while(1)` handler with assembly to extract the stack pointer:
```c
void HardFault_Handler(void) {
    __asm volatile (
        " tst lr, #4            \n" // Check bit 2 of EXC_RETURN to find active stack
        " ite eq                \n"
        " mrseq r0, msp         \n" // If 0, MSP was used
        " mrsne r0, psp         \n" // If 1, PSP was used
        " ldr r1, [r0, #24]     \n" // Extract stacked PC (R0 + 24 bytes)
        " b prvGetRegistersFromStack \n"
    );
}

void prvGetRegistersFromStack(uint32_t *pulFaultStackAddress) {
    volatile uint32_t r0  = pulFaultStackAddress[0];
    volatile uint32_t r1  = pulFaultStackAddress[1];
    volatile uint32_t r2  = pulFaultStackAddress[2];
    volatile uint32_t r3  = pulFaultStackAddress[3];
    volatile uint32_t r12 = pulFaultStackAddress[4];
    volatile uint32_t lr  = pulFaultStackAddress[5];
    volatile uint32_t pc  = pulFaultStackAddress[6]; // Faulting Instruction
    volatile uint32_t psr = pulFaultStackAddress[7];

    // Read ARM Cortex-M Configurable Fault Status Registers
    volatile uint32_t cfsr = (*((volatile uint32_t *)(0xE000ED28)));
    volatile uint32_t hfsr = (*((volatile uint32_t *)(0xE000ED2C)));
    volatile uint32_t mmar = (*((volatile uint32_t *)(0xE000ED34))); // MemManage Fault Address
    volatile uint32_t bfar = (*((volatile uint32_t *)(0xE000ED38))); // Bus Fault Address

    // Breakpoint here for debugger inspection
    __asm volatile ("bkpt #0");
}
```

#### Step 3: Analyze Fault Registers
Connect your debugger (GDB / OpenOCD / Ozone) and read the registers:
1. **Inspect `CFSR` (Configurable Fault Status Register):**
   - If bit 17 (`INVSTATE`) is 1: Tried to execute an invalid instruction or invalid Thumb-bit.
   - If bit 1 (`IACCVIOL`) is 1: Instruction fetch from an unexecutable region.
   - If bit 9 (`PRECISERR`) is 1: Precise data bus error; inspect `BFAR` to see the exact invalid memory address that code attempted to access.
2. **Find the Faulting Source Code Line:**
   Use `addr2line` or GDB with the extracted `pc` value:
   ```bash
   arm-none-eabi-addr2line -e build/firmware.elf 0x080034a2
   # Output:
   # /workspace/src/sensors.c:142
   ```
   Line 142 is the exact line of C code that dereferenced the bad pointer!

---

## Scenario 3: Stack Overflow & Memory Corruption in RTOS

### The Problem
An embedded device behaves erratically: task variables change unexpectedly, string buffers are overwritten with garbage characters, or the RTOS scheduler crashes after several hours of operation. The failure is non-deterministic and difficult to reproduce.

### Understanding the Cause
In microcontrollers lacking a Memory Management Unit (MMU), all tasks execute in a shared physical address space. Each RTOS task is allocated a small, fixed-size stack in RAM (e.g., 512 bytes or 2 KB).
If a task declares large local arrays (`uint8_t buffer[1024];`) or engages in deep function nesting/recursion, its stack grows downward and **silently overwrites adjacent memory blocks** (such as other tasks' TCBs, variables, or heaps).

```text
Memory Layout
┌─────────────────────────────────┐
│ Task A TCB & Memory Space       │
├─────────────────────────────────┤ ◀── Task A Stack Limit (Boundary)
│      ▼ Stack Overflows!         │
├─────────────────────────────────┤
│ Task B Variables (CORRUPTED!)   │ ◀── Task A writes directly into Task B memory!
└─────────────────────────────────┘
```

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Enable FreeRTOS Built-in Stack Checking
In `FreeRTOSConfig.h`, enable stack monitoring:
```c
// Method 2: Checks if the last 16 bytes of the stack have been modified
#define configCHECK_FOR_STACK_OVERFLOW 2
```
Implement the hook callback function:
```c
void vApplicationStackOverflowHook(TaskHandle_t xTask, char *pcTaskName) {
    // Disable interrupts to freeze state
    __disable_irq();

    // Print offending task name over debug UART
    printf("FATAL: Stack overflow detected in task: %s\r\n", pcTaskName);

    // Trap in infinite loop or trigger controlled reboot
    while (1);
}
```

#### Step 2: Measure Stack High-Water Mark Dynamically
Monitor remaining stack space per task during normal execution:
```c
UBaseType_t uxHighWaterMark;

void Task_SensorProcessing(void *pvParameters) {
    while (1) {
        ProcessSensorData();

        // Returns minimum number of unallocated words remaining on the stack
        uxHighWaterMark = uxTaskGetStackHighWaterMark(NULL);
        if (uxHighWaterMark < 32) { // Less than 128 bytes of safety headroom
            printf("WARNING: Task SensorProcessing near stack limit! Headroom: %lu words\r\n",
                   (unsigned long)uxHighWaterMark);
        }

        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

#### Step 3: Enable Hardware Memory Protection Unit (MPU)
If your MCU contains an ARM MPU (e.g., Cortex-M4/M7):
- Enable **FreeRTOS-MPU** or **Zephyr User Mode (`CONFIG_USERSPACE=y`)**.
- The RTOS automatically reprograms the MPU on every context switch, placing an unmapped "Guard Region" at the bottom of the active task's stack.
- The instant the stack pointer touches the guard page, hardware triggers a **MemManage Fault** immediately, stopping execution before data corruption can spread.

---

## Scenario 4: Real-Time Deadline Misses, Jitter & Interrupt Starvation

### The Problem
An industrial motor controller loses step synchronization, an audio player emits intermittent popping/crackling noises, or an automotive CAN controller drops incoming packets under heavy network traffic.

### Understanding the Cause
1. **Prolonged Interrupt Service Routines (ISRs):** An ISR is performing long computations, serial printing, or blocking delays instead of delegating work.
2. **Excessive Critical Sections:** Application code frequently calls `taskENTER_CRITICAL()`, which disables hardware interrupts, causing pending hardware events to experience severe **jitter**.
3. **Improper Interrupt Priority Grouping:** A low-priority interrupt is configured with higher hardware priority than the real-time control loop.

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Measure ISR Execution Duration with a Logic Analyzer
Instrument the code with a spare GPIO pin:
```c
void CAN_RX_IRQHandler(void) {
    // Pull debug test pin HIGH on entry
    GPIO_PIN_SET(DEBUG_PIN_PORT, DEBUG_PIN_MASK);

    // ISR Logic
    CAN_Process_Packet();

    // Pull debug test pin LOW on exit
    GPIO_PIN_CLEAR(DEBUG_PIN_PORT, DEBUG_PIN_MASK);
}
```
Connect an oscilloscope or USB logic analyzer to the test pin:
- If the pulse duration exceeds 10–20 microseconds, the ISR is taking too long!
- **Rule of Thumb:** An ISR should execute in under 5 microseconds.

#### Step 2: Identify Blocking Calls Inside ISRs
Inspect the ISR code for anti-patterns:
- Calling `printf()` or logging over slow UART (115200 baud = ~86 µs per character!).
- Calling blocking RTOS API functions (`xQueueSend()` without `FromISR`).
- Polling hardware flags in loops (`while(!SPI_Ready);`).

#### Step 3: Implement the Deferred Interrupt Handling Pattern
Offload work from the ISR to a dedicated high-priority RTOS task using a queue or direct-to-task notification:

```c
// Step 1: Lightweight ISR (Executes in < 2 microseconds)
void CAN_RX_IRQHandler(void) {
    BaseType_t xHigherPriorityTaskWoken = pdFALSE;

    // Read hardware packet quickly into a ring buffer
    rx_packet_t pkt;
    CAN_Hardware_Read(&pkt);

    // Send packet to worker task queue
    xQueueSendFromISR(xCANQueue, &pkt, &xHigherPriorityTaskWoken);

    // Yield immediately if worker task has higher priority
    portYIELD_FROM_ISR(xHigherPriorityTaskWoken);
}

// Step 2: Dedicated Worker Task Handles Heavy Computation
void Task_CAN_Worker(void *pvParameters) {
    rx_packet_t pkt;
    while (1) {
        // Blocks efficiently with ZERO CPU usage until packet arrives
        if (xQueueReceive(xCANQueue, &pkt, portMAX_DELAY) == pdTRUE) {
            Parse_Complex_Telemetry(&pkt);
            Compute_PID_Coefficients(&pkt);
        }
    }
}
```

---

## Scenario 5: Flash File System Corruption & Silicon Wear-Out

### The Problem
An IoT edge device reboots after a sudden power loss. Upon restart, the file system mounts with an error (`LFS_ERR_CORRUPT`), calibration parameters are lost, or write operations consistently fail with I/O errors.

### Understanding the Cause
1. **Unsafe Power Cuts:** Power was lost while the microcontroller was midway through a multi-millisecond Flash Sector Erase operation.
2. **Brownout Glitching:** As DC supply voltage decayed from 3.3V to 0V, the CPU entered an erratic indeterminate state, executing random instructions that issued spurious write commands to the SPI flash.
3. **Flash Wear-Out:** The application wrote log data to the exact same flash block millions of times, exceeding the physical endurance limit (10,000–100,000 erase cycles) of the silicon.

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Inspect Hardware Brownout Reset (BOR) Configuration
Verify that the microcontroller's hardware Brownout Reset detector is activated in option bytes:
```bash
# Example for STM32 using STM32CubeProgrammer CLI:
STM32_Programmer_CLI -c port=SWD -ob displ
# Check BOR level:
# If BOR is OFF (Level 0), the CPU runs down to 1.6V, corrupting flash writes!
```
Configure BOR to Level 3 (typically ~2.8V):
```bash
STM32_Programmer_CLI -c port=SWD -ob BOR_LEV=3
```
This guarantees the hardware supervisor instantly forces the CPU into reset the moment voltage drops below 2.8V, preventing spurious flash writes.

#### Step 2: Migrate to a Power-Safe File System (LittleFS)
Legacy file systems like FATFS or simple SPIFFS are vulnerable to power cuts during metadata updates. **LittleFS** is engineered specifically for microcontrollers with power-loss resilience and built-in dynamic wear-leveling:

```c
#include "lfs.h"

// LittleFS configuration with wear-leveling lookahead buffer
const struct lfs_config cfg = {
    .read  = spi_flash_read,
    .prog  = spi_flash_prog,
    .erase = spi_flash_erase,
    .sync  = spi_flash_sync,

    .read_size = 16,
    .prog_size = 16,
    .block_size = 4096,     // 4 KB Flash Erase Sector
    .block_count = 512,     // 2 MB Total Storage
    .block_cycles = 500,    // Wear-leveling cycle limit before moving metadata
    .cache_size = 64,
    .lookahead_size = 64,
};

// Mount with automatic recovery
int err = lfs_mount(&lfs, &cfg);
if (err) {
    // If mounting fails due to corrupted partition, reformat safely
    lfs_format(&lfs, &cfg);
    lfs_mount(&lfs, &cfg);
}
```

---

## Scenario 6: Hardware Peripheral Bus Hangs (I2C Bus Lockup / SDA Stuck Low)

### The Problem
During system initialization or after a warm reset, the microcontroller hangs permanently while trying to communicate with an I2C sensor or EEPROM. Hardware status flags indicate the bus is constantly `BUSY`, and all subsequent read/write transactions time out.

### Understanding the Cause
The **I2C SDA Stuck Low Bug** is one of the most common hardware traps in embedded engineering:
1. The MCU was reading a byte from an I2C slave device.
2. The slave device acknowledged a bit by pulling the data line (**SDA**) to logic LOW.
3. At that exact microsecond, the MCU was reset (e.g., watchdog reset, debugger reset, or brief brownout).
4. After rebooting, the MCU I2C peripheral initializes as a master. But the slave device was never reset! The slave is still waiting for clock pulses, **holding the SDA line permanently LOW**.
5. Because SDA is held LOW, the MCU's hardware I2C controller detects a collision / busy condition and refuses to generate a START condition.

```text
SCL  ───┐   ┌───┐   ┌───┐   ┌───┐   ┌───┐
        └───┘   └───┘   └───┘   └───┘   └──────── (MCU Resets here!)
                                                    
SDA  ─────────────────────────────────────────── (Slave holds SDA LOW forever!)
```

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Probe the Bus with a Multimeter or Oscilloscope
Measure the voltage on the SDA and SCL pins:
- Normal Idle State: Both SDA and SCL should be pulled up to `3.3V` by resistors.
- Lockup State: SCL is `3.3V`, but SDA is stuck at `0.0V` (LOW).

#### Step 2: Implement the Software Bus Recovery Routine (9-Clock Cycle Recovery)
Before initializing the hardware I2C peripheral, configure the SCL and SDA pins as general-purpose GPIOs and clock out the stuck slave:

```c
void I2C_Bus_Unlock(void) {
    // 1. Configure SCL and SDA pins as GPIO Open-Drain Output
    GPIO_Init_Pin(SCL_PORT, SCL_PIN, GPIO_MODE_OUTPUT_OD);
    GPIO_Init_Pin(SDA_PORT, SDA_PIN, GPIO_MODE_INPUT);

    // 2. Check if SDA is held low by an un-reset slave
    if (GPIO_Read(SDA_PORT, SDA_PIN) == 0) {
        printf("I2C Bus locked! Generating recovery clocks...\r\n");

        // 3. Pulse SCL 9 times to flush the slave shift register
        for (int i = 0; i < 9; i++) {
            GPIO_Write(SCL_PORT, SCL_PIN, 0);
            delay_us(5);
            GPIO_Write(SCL_PORT, SCL_PIN, 1);
            delay_us(5);

            // If slave released SDA, we can stop early
            if (GPIO_Read(SDA_PORT, SDA_PIN) == 1) {
                break;
            }
        }

        // 4. Generate a clean STOP condition: SCL high while SDA transitions low-to-high
        GPIO_Init_Pin(SDA_PORT, SDA_PIN, GPIO_MODE_OUTPUT_OD);
        GPIO_Write(SDA_PORT, SDA_PIN, 0);
        delay_us(5);
        GPIO_Write(SCL_PORT, SCL_PIN, 1);
        delay_us(5);
        GPIO_Write(SDA_PORT, SDA_PIN, 1);
        delay_us(5);
    }

    // 5. Now safely hand over pins to the hardware I2C peripheral
    I2C_Hardware_Peripheral_Init();
}
```

---

## Scenario 7: Watchdog Timer (WDT) Resets & Task Starvation

### The Problem
An embedded device deployed in the field reboots unexpectedly every few minutes or hours. The reboot occurs under specific environmental or operational conditions (e.g., during high network traffic or when an external sensor is unplugged).

---

### Step-by-Step Diagnostic Procedure

#### Step 1: Read the Hardware Reset Reason Register
Upon every reboot, the CPU's power control subsystem records the trigger reason in a dedicated hardware register. Read this before clearing it:

```c
void Check_Reset_Cause(void) {
    uint32_t reset_flags = RCC->CSR; // STM32 Control/Status Register

    if (reset_flags & RCC_CSR_IWDGRSTF) {
        printf("REBOOT REASON: Independent Watchdog (IWDG) timeout!\r\n");
    } else if (reset_flags & RCC_CSR_WWDGRSTF) {
        printf("REBOOT REASON: Window Watchdog (WWDG) timeout!\r\n");
    } else if (reset_flags & RCC_CSR_PORRSTF) {
        printf("REBOOT REASON: Power-On Reset (Cold Boot)\r\n");
    } else if (reset_flags & RCC_CSR_PINRSTF) {
        printf("REBOOT REASON: External NRST Pin Pulled Low\r\n");
    }

    // Always clear reset flags after reading
    RCC->CSR |= RCC_CSR_RMVF;
}
```

#### Step 2: Avoid the "Blind Watchdog Kick" Anti-Pattern
A frequent mistake in RTOS systems is kicking the watchdog inside the **Idle Task** or in a **dedicated high-priority timer task**:
```c
// DANGEROUS ANTI-PATTERN:
void vApplicationIdleHook(void) {
    vWatchdog_Kick(); // Kicks watchdog whenever CPU is idle
}
```
**Why this fails:** If a critical motor control task deadlocks, but the rest of the system is idle, the Idle Task continues running, kicking the watchdog merrily while the motor runs away out of control!

#### Step 3: Implement the Watchdog Task Monitor Pattern
Create a centralized watchdog monitor where every active task must periodically check in:

```c
#define TASK_SENSOR_BIT   (1 << 0)
#define TASK_NETWORK_BIT  (1 << 1)
#define TASK_CONTROL_BIT  (1 << 2)
#define ALL_TASKS_HEALTHY (TASK_SENSOR_BIT | TASK_NETWORK_BIT | TASK_CONTROL_BIT)

static volatile uint32_t task_heartbeat_flags = 0;

// Individual tasks report in:
void Task_Sensors(void *pvParameters) {
    while (1) {
        Read_Sensors();
        task_heartbeat_flags |= TASK_SENSOR_BIT; // Check in
        vTaskDelay(pdMS_TO_TICKS(500));
    }
}

// Watchdog manager task runs periodically:
void Task_WatchdogManager(void *pvParameters) {
    while (1) {
        vTaskDelay(pdMS_TO_TICKS(2000)); // Check every 2 seconds

        // Only kick the physical hardware watchdog if EVERY task checked in
        if (task_heartbeat_flags == ALL_TASKS_HEALTHY) {
            Hardware_Watchdog_Kick();
            task_heartbeat_flags = 0; // Clear bits for next cycle
        } else {
            // Log which specific task starved the watchdog!
            printf("WATCHDOG FAULT: Missing heartbeat from mask 0x%02X\r\n",
                   (unsigned int)(ALL_TASKS_HEALTHY & ~task_heartbeat_flags));
            // Let the hardware watchdog expire to reset the frozen system
        }
    }
}
```

---

## Scenario 8: Mobile OS Low Memory Kills (LMK/Jetsam) & ANR Diagnosis

### The Problem
- **On Android:** An application unexpectedly crashes or displays an **ANR (Application Not Responding)** dialog ("App isn't responding: Close app or Wait").
- **On iOS:** A background application is terminated silently without warning, producing a `.ips` crash report containing `EXC_RESOURCE -> WAKEUPS` or `JetsamEvent`.

---

### Step-by-Step Diagnostic Procedure

### Part A: Android ANR & Memory Troubleshooting

#### Step 1: Extract and Analyze the ANR Trace
When an app blocks the main UI thread for more than **5 seconds**, the Android system triggers an ANR and generates a stack dump:
```bash
# Pull the latest ANR trace file from the device
adb pull /data/anr/traces.txt .
# Or on modern Android versions:
adb bugreport bugreport.zip
```
Open `traces.txt` and search for `"main" prio=5`:
```text
"main" prio=5 tid=1 Blocked
  | sysTid=18420 nice=-10 cgrp=default sched=0/0 handle=0x7bb10204f8
  | state=S schedstat=( 1209384 129482 12 ) utm=1 stm=0 core=2 HZ=100
  at com.example.app.DatabaseManager.getUsers(DatabaseManager.java:84)
  - waiting to lock <0x0a1240b2> (a java.lang.Object) held by thread 14
```
**Diagnosis:** The Main (UI) thread is blocked attempting to perform disk database access on Line 84.
**Resolution:** Move all SQLite / Room database transactions, network calls, and bitmap decoding to background coroutines or RxJava / ExecutorService worker pools.

#### Step 2: Track Android Low Memory Killer (LMKD) Behavior
```bash
# Inspect process memory allocation and OOM adjustment score
adb shell dumpsys meminfo com.example.app

# Check current oom_score_adj (ranges from -1000 to +1000)
adb shell cat /proc/$(pidof com.example.app)/oom_score_adj
```
- Foreground App: `oom_score_adj = 0` (Protected).
- Background Cached App: `oom_score_adj = 900+` (First to be killed when RAM is needed).
- Handle memory pressure gracefully by implementing `ComponentCallbacks2.onTrimMemory(int level)`:
  ```java
  @Override
  public void onTrimMemory(int level) {
      if (level >= TRIM_MEMORY_MODERATE) {
          // Purge in-memory image caches and temporary buffers immediately
          mImageMemoryCache.evictAll();
      }
  }
  ```

---

### Part B: iOS Jetsam & Wakeup Budget Troubleshooting

#### Step 1: Diagnose iOS Jetsam Crash Reports
On iOS, the **Jetsam** kernel subsystem terminates processes that exceed strict memory budgets.
1. Connect iPhone to Mac and open **Console.app** or extract diagnostics from `Settings > Privacy & Security > Analytics & Improvements > Analytics Data`.
2. Locate reports titled `JetsamEvent-*.ips`.
3. Examine the `jetsam_priority` table and look for the `rport` entry with reason `per-process-limit`:
   ```json
   {
     "name": "TargetApp",
     "pid": 4821,
     "reason": "per-process-limit",
     "rport": 1782,
     "states": ["frontmost"],
     "purgeable": 0
   }
   ```

#### Step 2: Resolve Memory Leaks with Xcode Instruments
- Launch **Xcode > Open Developer Tool > Instruments**.
- Profile with the **Leaks** and **Allocations** templates.
- Look for retain cycles in Swift closures (missing `[weak self]`).
- Downsample large `UIImage` objects before rendering to prevent high transient memory allocations during image display.

---

## Scenario 9: An Embedded Device Will Not Boot or a Newly Flashed Firmware Image Does Not Run

### The Problem
After power-up or a firmware update, an embedded controller appears dead, repeats a reset loop, produces no serial output, or remains in the bootloader instead of starting the application. Unlike a desktop, it may have no screen or error dialog.

### Understanding the Cause (Beginner-Friendly)
The first question is not “is the code broken?” An embedded device needs a stable power supply, the correct boot straps, a valid image at the expected flash address, and an execution path from reset. A wrong board target, bad cable, brownout, or bootloader mode can look exactly like a software crash.

```text
Power and reset stable?
        ↓
Correct boot mode selected?
        ↓
Programmer can identify the target?
        ↓
Expected firmware and vector table present?
        ↓
Early serial / LED / debugger evidence
        ↓
Application initialization and tasks
```

### Step-by-Step Diagnostic Procedure

#### Step 1: Make the Hardware Safe and Reproducible

1. Disconnect motors, actuators, or other hazardous loads before repeated resets or reflashes.
2. Record the board revision, firmware version/hash, power source, programmer, boot-mode jumper state, and first observed behavior.
3. Confirm the supply voltage at the board and, for intermittent resets, watch it during boot with suitable test equipment. A brownout can corrupt flash writes and mimic a watchdog reset.
4. Use a known-good data cable; many USB cables provide power but no data.

#### Step 2: Check Reset and Boot Mode Before Reflashing

Verify the reset pin is not held low and that boot straps/jumpers select the intended application or bootloader. Consult the board schematic or vendor documentation—boot-pin meanings are board-specific. Restore the documented normal-boot position before deciding that the application image is faulty.

#### Step 3: Obtain Non-Destructive Evidence

Use serial output, an LED pattern, or debugger connection to locate the stage reached:

```text
No programmer connection       → power, cable, target voltage, reset/boot pins
Programmer connects; no UART   → image address, clock/serial setup, early boot code
UART prints then resets        → watchdog, hard fault, brownout, stack/heap issue
Bootloader banner only         → boot selection or invalid/missing application image
```

Do not erase flash simply to “try again.” First save the existing image/configuration where the device and process allow it, and retain the programmer log.

#### Step 4: Verify the Firmware Artifact and Target

Before flashing, compare the artifact name, version, cryptographic hash/signature, build target, flash address, and board revision with the release record. A valid image for the wrong MCU family or address can overwrite a bootloader or appear to flash successfully but never run.

Use the team’s approved programmer command and verify operation. For example, the tool should report the detected target, programmed address, and a successful verify/read-back result. Do not use an unverified image or disable secure boot/signature checks to work around a failed boot.

#### Step 5: Escalate with the Right Evidence

Escalate to firmware or hardware engineering when stable power and boot mode are confirmed but the device still cannot execute the validated image. Include the board revision, supply measurement, reset reason register (if available), serial capture, debugger/programmer log, image hash, and exact flash address. This distinguishes a hardware fault from a reproducible firmware defect.

---

## Embedded & Specialized OS Troubleshooting Quick-Reference

| Symptom | Probable Root Cause | Primary Diagnostic Command / Tool | Definitive Solution |
|---|---|---|---|
| **Hard Fault / BusFault** | Dereferencing NULL / unmapped memory | Read `CFSR`, `HFSR`, stacked PC in GDB | Trace faulting instruction via `addr2line` |
| **Silent Variable Corruption** | Stack overflow across tasks | `uxTaskGetStackHighWaterMark()`, MPU | Increase task stack depth, enable MPU guard |
| **High-Priority Task Starves** | Priority inversion on mutex | Segger SystemView, timeline tracing | Use mutexes with Priority Inheritance Protocol |
| **Real-Time Jitter / Stutter** | Prolonged ISR or critical section | Oscilloscope / Logic Analyzer on GPIO | Deferred processing via queues / workqueues |
| **Flash Write Failure** | Flash wear-out or power brownout | Read BOR registers, check LittleFS log | Activate BOR Level 3, switch to LittleFS |
| **I2C Bus Permanently Busy** | Slave holding SDA low after reset | Voltage check on SDA pin with multimeter | Execute 9-clock software pin toggling routine |
| **Periodic Unexplained Reboot** | Watchdog timer timeout | Read reset status register (`RCC->CSR`) | Use Task Monitor pattern across all active tasks |
| **Mobile App Background Crash** | LMKD / Jetsam out-of-memory kill | `adb shell dumpsys meminfo`, `.ips` log | Evict caches on memory pressure alerts |
| **Device Will Not Boot** | Power, reset, boot straps, wrong image/address | Multimeter/scope, serial console, programmer verify | Stabilize hardware; verify target and signed firmware before reflash |
