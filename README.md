# Selenium Python Automation

A hands-on repository documenting my learning and practical implementation of **Selenium WebDriver with Python**. This repository contains step-by-step Selenium practice programs and a separate Selenium Automation Framework developed using Pytest and the Page Object Model (POM).

## About This Repository

I created this repository to learn and practise Selenium automation testing from basic to advanced concepts.

It contains:

- Individual Selenium practice programs organized topic-wise.
- Practical examples of WebDriver and WebElement methods.
- Handling different web elements and browser interactions.
- Selenium Automation Framework development.
- Login automation test cases using Pytest and POM.
- Configuration management, logging, screenshots and HTML reports.
- Excel-based test data handling.

## 1. Selenium Practice Programs

I have organized my Selenium learning into different folders. Each folder contains programs related to a particular Selenium concept.

| No. | Topic | Description |
|---|---|---|
| 01 | Setup | Selenium and WebDriver setup |
| 02 | WebDriver Class Methods | Practising WebDriver methods |
| 03 | Locator | Finding web elements using locators |
| 04 | WebElement Class Method | Practising WebElement methods |
| 05 | Capture Screenshot | Capturing browser screenshots |
| 06 | Handling Of Listbox | Handling dropdown list boxes |
| 07 | IFrame | Switching and handling frames |
| 08 | Popups | Handling browser alerts and popups |
| 09 | Mouse Actions | Performing mouse operations |
| 10 | CustomizedListbox | Handling customized dropdowns |
| 11 | Handling MultipleElements | Working with multiple web elements |
| 12 | Handling Autosuggestions | Handling autocomplete suggestions |
| 13 | Handling DynamicElement | Handling dynamic web elements |
| 14 | WebTable | Handling web tables |
| 15 | Shadow Root Element | Working with Shadow DOM |
| 16 | Calendar | Handling date pickers and calendars |
| 17 | Selenium Wait | Implementing waits in Selenium |
| 18 | Broken Links | Checking broken links |
| 19 | Chrome Options | Working with Chrome browser options |
| 20 | Open New Tab In Browser | Handling multiple browser tabs |
| 21 | Selenium Axes | Practising Selenium axes |
| 22 | Page Object Module | Understanding Page Object Model |

## 2. Selenium Automation Framework

I have developed a separate Selenium Automation Framework using the **SauceDemo** application.

I created multiple versions of login test scripts to practise framework development step by step, starting with basic login automation and gradually implementing different framework concepts.

### Framework Structure

```text
Selenium_Framework/
│
├── assets/
├── ConfigurationFiles/
│   └── config.ini
│
├── Logs/
│
├── pageClasses/
│   ├── Home.py
│   └── Login.py
│
├── Reports/
├── Screenshots/
│
├── Test Data/
│   └── SwagLab.xlsx
│
├── testClasses/
│   ├── conftest.py
│   ├── LoginTest.py
│   ├── LoginTest1.py
│   ├── LoginTest2.py
│   ├── LoginTest3.py
│   ├── LoginTest4.py
│   ├── LoginTest5.py
│   ├── LoginTest6.py
│   ├── LoginTest7.py
│   └── pytest.ini
│
├── utilityClasses/
│   └── UtilityFile.py
│
├── main.py
└── run.bat
```

### Framework Concepts Implemented

- **Page Object Model (POM):** Separating page locators and page actions from test cases.
- **Pytest:** Writing and executing test cases.
- **Fixtures:** Managing browser setup and test execution.
- **Cross-Browser Testing:** Practising browser execution using Chrome and Edge.
- **Configuration File:** Managing application URL and login credentials using `config.ini`.
- **Utility Classes:** Creating reusable methods.
- **Screenshots:** Capturing screenshots during test execution.
- **Logging:** Maintaining execution logs using Python logging.
- **Excel Handling:** Reading test data using OpenPyXL.
- **HTML Reports:** Generating execution reports using Pytest HTML.
- **Pytest Markers:** Grouping test cases such as Smoke, Sanity, Regression and Stability.

### Login Test Scenarios

- Login with valid credentials.
- Login with invalid credentials.
- Validate successful login.
- Validate login error messages.

### Framework Development Practice

I created multiple login test script versions to understand the implementation of different framework concepts, including:

1. Basic login automation.
2. Pytest test class implementation.
3. Browser setup using fixtures.
4. Reusable utility methods.
5. Screenshot implementation.
6. Configuration file handling.
7. Logging implementation.
8. Excel test data handling.
9. Pytest markers and test grouping.

**Application Under Test:** SauceDemo

**Application URL:** https://www.saucedemo.com/

## 3. Technologies and Tools

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Automation Tool | Selenium WebDriver |
| Testing Framework | Pytest |
| Design Pattern | Page Object Model (POM) |
| Test Data | Excel, OpenPyXL |
| Reporting | Pytest HTML |
| Logging | Python Logging |
| IDE | PyCharm |
| Browsers | Chrome, Edge |
| Version Control | Git, GitHub |

## 4. How to Clone and Run

### Step 1: Clone the repository

```bash
git clone https://github.com/sanikakale2809/Selenium_Python_Automation.git
```

### Step 2: Open the project

Open the cloned project in PyCharm.

### Step 3: Install required packages

```bash
pip install selenium pytest pytest-html openpyxl
```

### Step 4: Run Selenium practice programs

Open the required topic folder and execute the Python program.

### Step 5: Run framework test cases

Navigate to the `Selenium_Framework` folder and execute the `run.bat` file, or run the required test file using Pytest.

Example:

```bash
python -m pytest -v -s testClasses/LoginTest6.py
```

## 5. Learning Objectives

Through this repository, I aim to:

- Strengthen my Python programming skills.
- Understand Selenium WebDriver concepts.
- Practise web application automation.
- Learn Pytest and framework development.
- Implement reusable automation code using POM.
- Understand test data management and reporting.
- Improve my practical automation testing skills.

## Author

**Sanika Kale**

GitHub: [sanikakale2809](https://github.com/sanikakale2809)

---

*This repository represents my continuous learning and practical journey in Selenium Python Automation Testing.*
