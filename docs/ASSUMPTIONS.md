# Assumptions

## Purpose

This document lists the assumptions made while designing and implementing the QA Automation Framework for the Campaign Management application.

These assumptions were necessary because the automation was developed against a deployed application without access to the application's source code.

---

# Functional Assumptions

## A1. Stable Application URL

The deployed application URL remains available throughout automation execution.

---

## A2. Stable User Interface

The application's UI structure remains consistent during automation execution.

Minor UI styling changes should not affect test execution.

---

## A3. Stable Element Locators

Interactive elements such as buttons, input fields, dropdowns and navigation components maintain stable locators throughout testing.

---

## A4. Business Rules

The application follows the business rules observed during manual testing, including:

- Campaign Name: 3–80 characters
- Campaign Message: 10–240 characters
- Supported Channels:
  - Email
  - SMS
  - Push
- Supported Send Modes:
  - Send Now
  - Scheduled

---

## A5. Campaign Workflow

Campaigns follow the expected lifecycle:

Draft

↓

Queued

↓

Sent

where applicable.

---

## A6. Audience Estimation

Audience estimates are generated correctly by the backend service based on the selected audience and communication channel.

---

# API Assumptions

## A7. API Availability

The required APIs remain available throughout automation execution.

---

## A8. API Contract

The provided API specification accurately represents the deployed application's API behaviour.

---

## A9. Response Format

API responses follow a consistent response structure and expected HTTP status codes.

---

# Automation Assumptions

## A10. Independent Test Execution

Each automated test case is designed to execute independently without depending on the execution of previous tests.

---

## A11. Environment Configuration

Application configuration values such as Base URL are managed through environment variables.

---

## A12. Browser Support

Automation execution is performed using Chromium through Playwright.

Cross-browser compatibility testing is outside the scope of this assignment.

---

# Out of Scope

The following areas are not covered within this assignment:

- Performance Testing
- Load Testing
- Stress Testing
- Security Testing
- Accessibility Testing
- Visual Regression Testing
- Mobile Device Testing

These areas may be considered for future automation enhancements.