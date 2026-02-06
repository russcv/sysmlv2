# Vehicle Thermal Control System

**Generated:** 2026-02-05 22:51:07

**Total Requirements:** 4
**Total Parts:** 3

---

## Overview

This document describes the SysML model for **Vehicle Thermal Control System**.

### Model Statistics

- **Components/Parts:** 3
- **Requirements:** 4
- **Requirements Coverage:** 75.0% (3/4)


---

## Parts & Components

### ControlUnit

**Type:** `Component`

**Properties:**

- **voltage:** 12V
- **current_limit:** 10A
- **protocol:** CAN Bus

**Satisfies Requirements:**

- REQ-002


### CoolingSystem

**Type:** `Assembly`

**Properties:**

- **capacity:** 500 CFM
- **power:** 120W

**Satisfies Requirements:**

- REQ-003


### TemperatureSensor

**Type:** `Sensor`

**Properties:**

- **range:** -40 to 120°C
- **accuracy:** ±2°C
- **output:** 0-5V

**Satisfies Requirements:**

- REQ-001



---

## Requirements

### [REQ-001] Temperature Monitoring

**Description:** The system must monitor ambient temperature continuously

**Properties:**

- **priority:** High
- **category:** Safety

**Satisfied By:**

- `TemperatureSensor`


### [REQ-002] Control System Interface

**Description:** The system must provide a CAN Bus interface for external control

**Properties:**

- **priority:** High
- **category:** Interface

**Satisfied By:**

- `ControlUnit`


### [REQ-003] Thermal Management

**Description:** The system must maintain temperature below 80°C

**Properties:**

- **priority:** Critical
- **category:** Thermal

**Satisfied By:**

- `CoolingSystem`


### [REQ-004] System Reliability

**Description:** The system must operate for 10,000 hours without maintenance

**Properties:**

- **priority:** Medium
- **category:** Reliability

⚠️ **Status:** Not yet satisfied by any part



---

## Traceability Matrix

This matrix shows which parts satisfy which requirements.

| Requirement | ControlUnit | CoolingSystem | TemperatureSensor |
|---|---|---|---|
| **REQ-001** |  |  | ✓ |
| **REQ-002** | ✓ |  |  |
| **REQ-003** |  | ✓ |  |
| **REQ-004** |  |  |  |

**Legend:**
- ✓ = Requirement is satisfied by this part
- (empty) = Requirement is not satisfied by this part

