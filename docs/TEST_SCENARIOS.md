# Test Scenarios

## Overview

The following automation scenarios were selected based on business criticality, application workflow, and assignment objectives. The focus was on validating the most important user journeys and business rules instead of automating every UI element.

---

# UI Automation Scenarios

## Module 1 – Campaign Creation

### TC_UI_001 – Create Campaign Successfully

**Objective**

Verify that a campaign can be created successfully using valid inputs.

**Expected Result**

- Campaign is created successfully.
- Campaign appears in Active Campaigns.
- Success notification is displayed.

---

### TC_UI_002 – Validate Campaign Name

**Objective**

Verify campaign name validation.

**Validations**

- Empty value
- Less than 3 characters
- More than 80 characters
- Valid name
- Special characters
- Emoji input

---

### TC_UI_003 – Validate Campaign Message

**Objective**

Verify campaign message validation.

**Validations**

- Empty message
- Less than 10 characters
- Greater than 240 characters
- Valid message

---

### TC_UI_004 – Audience Estimate

**Objective**

Verify that audience estimation is generated correctly after selecting audience and channel.

**Expected Result**

Estimated audience count is displayed.

---

## Module 2 – Campaign Launch

### TC_UI_005 – Launch Draft Campaign

**Objective**

Verify that a Draft campaign can be launched successfully.

**Expected Result**

Campaign status changes from Draft to Queued.

---

### TC_UI_006 – Campaign Status Verification

**Objective**

Verify campaign status after launch.

**Expected Result**

Correct status is displayed after page refresh.

---

## Module 3 – Campaign Filters

### TC_UI_007 – Status Filter

**Objective**

Verify filtering by campaign status.

**Statuses Covered**

- All
- Draft
- Scheduled
- Queued
- Sent

---

### TC_UI_008 – Channel Filter

**Objective**

Verify filtering by communication channel.

**Channels Covered**

- Email
- SMS
- Push

---

### TC_UI_009 – Combined Filters

**Objective**

Verify multiple filters work together correctly.

Example:

- Draft + Email
- Queued + SMS
- Scheduled + Email

---

## Module 4 – Analytics

### TC_UI_010 – Analytics Dashboard

**Objective**

Verify analytics dashboard values are displayed correctly.

**Verification**

- Total Campaigns
- Draft Campaigns
- Scheduled Campaigns
- Sent Campaigns

---

# API Automation Scenarios

## TC_API_001 – Reset Application State

Verify that the application reset API restores the application to a clean state before execution.

---

## TC_API_002 – Create Campaign API

Verify campaign creation through API.

Validate:

- Status Code
- Response Body
- Campaign ID

---

## TC_API_003 – Audience Estimate API

Verify estimated audience count API.

Validate:

- Status Code
- Estimated Count
- Response Structure

---

## TC_API_004 – Launch Campaign API

Verify campaign launch API.

Validate:

- Status Code
- Campaign Status

---

## TC_API_005 – Campaign Status API

Verify campaign status retrieval API.

Validate:

- Correct campaign status
- Response consistency

---

# Non-Functional Validation

The framework also validates the following engineering aspects:

- Stable element identification
- Explicit waits
- Screenshot capture on failures
- Logging
- Independent test execution
- Environment-based configuration
- HTML report generation

---

# Out of Scope

The following areas are intentionally excluded from automation:

- Browser compatibility testing
- Performance testing
- Security testing
- Accessibility testing
- Load and stress testing
- Visual regression testing

These can be considered future enhancements.