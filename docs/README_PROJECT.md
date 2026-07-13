# QA Automation Framework – Project Documentation

## Introduction

This document provides a detailed overview of the QA Automation Framework architecture, implementation strategy, project organization, assumptions, and execution workflow.

The framework has been developed following industry-standard Software Test Automation practices using Python, Playwright, and Pytest.

---

# Project Goals

The primary objectives of this project are:

- Automate the Campaign Management application.
- Build a scalable and reusable automation framework.
- Separate test logic from page interactions.
- Generate reusable reports.
- Follow Page Object Model architecture.
- Demonstrate clean coding standards.

---

# Framework Architecture

The project follows a layered architecture.

```
Tests
        │
        ▼
Page Objects
        │
        ▼
Utilities
        │
        ▼
Playwright
        │
        ▼
Browser
```

---

# Design Pattern

The framework follows the **Page Object Model (POM)**.

Advantages:

- Improved Maintainability
- Reusable Page Methods
- Cleaner Test Cases
- Easy Locator Management
- Better Scalability

---

# Folder Responsibilities

## pages/

Contains reusable page classes.

Responsible for:

- Locators
- Page interactions
- User actions

No assertions are implemented inside page objects.

---

## tests/

Contains automated test cases.

Responsible for:

- Test validation
- Assertions
- Test execution flow

---

## utils/

Contains reusable helper utilities.

Modules include:

- Config
- Logger
- Wait Utilities
- Assertion Helpers
- Date Helper
- Random Test Data Generator
- Screenshot Utility

---

## api/

Contains API automation structure.

Current implementation includes:

- API Client
- Campaign API
- Audience API
- Launch API
- Reset API

Backend endpoints are not publicly executable; therefore, API tests remain intentionally skipped.

---

## test_data/

Stores reusable input data.

Examples:

- Campaign data
- API payloads
- User information

---

## reports/

Stores generated HTML reports and screenshots.

---

## logs/

Stores execution logs.

---

# Test Execution Flow

```
Start Test

↓

Launch Browser

↓

Navigate Application

↓

Execute Test Steps

↓

Perform Assertions

↓

Generate Report

↓

Close Browser
```

---

# Supported Test Scenarios

### Homepage

- Application loads successfully

### Navigation

- Analytics
- Execution
- API
- Assignment

### Campaign Management

- Create Campaign
- Schedule Campaign
- Estimate Reach
- Launch Campaign

### Filters

- Channel Filter
- Status Filter

---

# Error Handling

The framework includes:

- Explicit waits
- Configurable timeout
- Structured logging
- Exception propagation
- HTML reporting

---

# Reporting

Framework automatically generates:

- HTML Report
- Console Logs
- Execution Summary

---

# Assumptions

- Application is available at the provided deployment URL.
- Test data may change over time.
- API endpoints are documentation references only.
- Chromium browser is used for execution.

---

# Limitations

- Public backend APIs are unavailable.
- API execution cannot be validated.
- Dynamic application data may vary between executions.

---

# Execution Instructions

## Install dependencies

```bash
pip install -r requirements.txt
```

## Install Playwright

```bash
playwright install
```

## Execute all tests

```bash
pytest -v
```

## Execute UI tests

```bash
pytest tests/ui -v
```

## Generate HTML Report

```bash
pytest --html=reports/html/report.html --self-contained-html
```

---

# Conclusion

The framework successfully automates the key workflows of the Campaign Management application while following maintainable, modular, and scalable QA automation practices. It demonstrates the use of modern Python automation tools, structured project organization, reusable utilities, and industry-standard testing principles suitable for production-quality test automation.