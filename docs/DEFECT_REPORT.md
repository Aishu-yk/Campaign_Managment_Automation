# Defect Report

## Purpose

This document summarizes the observations identified during manual exploratory testing of the Campaign Management application before automation implementation.

The observations listed below are based on actual application behaviour and are intended to assist future improvements.

---

# Observation 1

## ID

OBS-001

## Title

Audience Estimate occasionally displays "Estimate Failed"

## Module

Campaign Creation

## Severity

Medium

## Priority

Medium

## Description

While estimating the audience size for certain campaign configurations, the application occasionally displays **"Estimate Failed"** instead of returning the expected audience estimate.

## Expected Behaviour

The application should consistently return a valid audience estimate or display a meaningful error message if estimation cannot be completed.

## Actual Behaviour

The application intermittently displays:

"Estimate Failed"

## Status

Observed

---

# Observation 2

## ID

OBS-002

## Title

"No Estimate" displayed before estimation request

## Module

Campaign Creation

## Severity

Low

## Priority

Low

## Description

Before clicking the **Estimate Reach** button, the application displays **"No Estimate"**, indicating that audience estimation has not yet been performed.

## Expected Behaviour

Audience estimate should remain unavailable until explicitly requested.

## Actual Behaviour

Application displays "No Estimate", which correctly reflects the current state.

## Status

Expected Behaviour

---

# Observation 3

## ID

OBS-003

## Title

Channel validation for unsupported audience combinations

## Module

Campaign Creation

## Severity

Low

## Priority

Low

## Description

Certain channel and audience combinations are not permitted by the application.

The application displays an appropriate validation message.

## Expected Behaviour

Unsupported combinations should be prevented with a clear validation message.

## Actual Behaviour

Validation is displayed correctly.

## Status

Working as Expected

---

# Observation 4

## ID

OBS-004

## Title

Campaign Launch persists after browser refresh

## Module

Campaign Execution

## Severity

None

## Priority

None

## Description

After launching a Draft campaign, the status changes to **Queued**.

Refreshing the application preserves the updated campaign status.

## Expected Behaviour

Campaign status should persist after page refresh.

## Actual Behaviour

Status remains consistent after refresh.

## Status

Working as Expected

---

# Observation 5

## ID

OBS-005

## Title

Filtering functionality

## Module

Campaign Execution

## Severity

None

## Priority

None

## Description

Filtering campaigns by Status and Channel produced consistent and expected results during manual testing.

## Expected Behaviour

Filters should display only matching campaigns.

## Actual Behaviour

Filtering works correctly.

## Status

Working as Expected

---

# Summary

| Category | Count |
|----------|------:|
| Critical Defects | 0 |
| High Severity | 0 |
| Medium Severity | 1 |
| Low Severity | 2 |
| Working as Expected | 2 |

---

# Overall Assessment

Based on exploratory testing, the core business workflows of the Campaign Management application were found to be stable.

No critical or high-severity functional defects were identified during testing.

The application is suitable for automation of the primary business workflows covered in this assignment.