# QA Automation Framework for Campaign Management

## Overview

This project is a production-ready QA Automation Framework developed using **Python**, **Playwright**, and **Pytest** for automating the Campaign Management web application.

The framework follows the **Page Object Model (POM)** design pattern and includes reusable utilities, modular architecture, HTML reporting, and structured documentation to ensure maintainability and scalability.

**Application Under Test**

https://campaign-management-rose.vercel.app/

---

# Objectives

- Automate key workflows of the Campaign Management application.
- Validate campaign creation and execution.
- Verify application navigation and filtering functionality.
- Demonstrate industry-standard QA automation framework design.

---

# Technology Stack

| Technology | Version |
|------------|---------|
| Python | 3.13 |
| Playwright | Latest |
| Pytest | Latest |
| pytest-html | Latest |
| Requests | Latest |
| python-dotenv | Latest |

---

# Framework Features

- Page Object Model (POM)
- Modular Framework Design
- Reusable Utility Classes
- HTML Test Reporting
- Screenshot Support
- Configurable Test Environment
- Logging
- Test Data Management
- Explicit Wait Strategy
- API Automation Skeleton

---

# Folder Structure

```text
engati_qa_automation/
│
├── api/
├── docs/
├── logs/
├── pages/
├── reports/
├── test_data/
├── tests/
├── utils/
│
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
├── README.md
└── requirements.txt
```

---

# Test Coverage

## UI Automation

- Homepage Validation
- Navigation Validation
- Campaign Creation
- Scheduled Campaign Creation
- Channel Filters
- Status Filters
- Campaign Launch

---

## API Automation

API endpoints displayed in the application are documentation only and are not publicly accessible.

Therefore, API automation has been structured within the framework and placeholder test cases have been included. These tests are intentionally marked as skipped to avoid testing inaccessible backend services.

---

# Installation

## Clone Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate into the project:

```bash
cd engati_qa_automation
```

---

## Create Virtual Environment

macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Playwright Browsers

```bash
playwright install
```

---

# Running Tests

Run Complete Test Suite

```bash
pytest -v
```

Run UI Tests

```bash
pytest tests/ui -v
```

Run API Tests

```bash
pytest tests/api -v
```

Run Individual Test

```bash
pytest tests/ui/test_homepage.py -v
```

Generate HTML Report

```bash
pytest --html=reports/html/report.html --self-contained-html
```

---

# Reports

Execution reports are generated automatically.

Location:

```text
reports/html/report.html
```

---

# Current Execution Status

```
6 Passed
4 Skipped
0 Failed
```

---

# Framework Design Principles

- Page Object Model (POM)
- DRY Principle
- Modular Design
- Reusable Components
- Explicit Waits
- Separation of Test Logic
- Scalable Architecture

---

# Future Improvements

- CI/CD Integration
- Parallel Execution
- Cross Browser Testing
- Docker Support
- Allure Reporting
- Jenkins Integration

---

# Author

Developed using **Python**, **Playwright**, and **Pytest** following industry-standard QA automation practices.