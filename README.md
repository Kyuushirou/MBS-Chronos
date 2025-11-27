# Setup

This document explains how to set up the repository, configure the environment, run Selenium + pytest tests, and generate test reports (pytest-html and Allure).

---

## 1. Repository Structure

```
project/
│
├── tests/                  # Test scripts (pytest)
│   └── test_example.py
├── Elements/               # Page object classes
│   ├── sidebar.py
├── utils/                  # Helper scripts (login)
├── config/                 # Test configuration (users.json)
├── conftest.py             # Pytest fixtures
├── requirements.txt        # Python dependencies
└── README.md               # Setup instructions
```

---

## 2. Prerequisites

1. **Python 3.x** installed  
   ```
   python --version
   ```

2. **Pip** installed (comes with Python). Verify:  
   ```
   pip --version
   ```

3. **Virtual environment (recommended)**

4. **WebDriver** (ChromeDriver, GeckoDriver, etc.) matching your browser version.

5. **Java** (optional, for Allure Reports)  
   ```
   java -version
   echo %JAVA_HOME%
   ```

---

## 3. Setting Up the Environment

1. Clone the repository:  
   ```
   git clone <repo-url>
   cd project
   ```

2. Create a virtual environment:  
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:  
   **Windows (CMD)**  
   ```
   venv\Scripts\activate
   ```
   **Windows (PowerShell)**  
   ```
   .\venv\Scripts\activate
   ```
   **Linux / macOS**  
   ```
   source venv/bin/activate
   ```

4. Install dependencies:  
   ```
   pip install -r requirements.txt
   ```

---

## 4. Running Tests

### Run all tests
```
pytest
```

### Run a specific test file
```
pytest tests/test_example.py -v
```

### Run with verbose output and stop after first failure
```
pytest -v --maxfail=1
```

---

## 5. Generating Reports

### 5.1 Pytest-HTML (option 1)

Generate HTML report:  
```
pytest --html=report.html --self-contained-html
```

Open `report.html` in a browser to view results.

---

### 5.2 Allure (option 2)

1. Ensure Allure CLI is installed and `JAVA_HOME` is set.  
2. Run tests with Allure results folder:  
   ```
   pytest --alluredir=results
   ```

3. Serve interactive HTML report:  
   ```
   allure serve results
   ```

4. Or generate a static report:  
   ```
   allure generate results -o report --clean
   ```

Open `report/index.html` in a browser.

---

## 6. Notes

- **Screenshots on failure**: If configured, failed tests automatically capture browser screenshots.

- **Configurable credentials**: Store test accounts in `config/users.json` and reference them in tests or fixtures.

---

## 7. Recommended Workflow

1. Pull latest repository  
2. Activate virtual environment  
3. Install/update dependencies  
4. Run tests locally or via CI/CD  
5. Generate HTML or Allure report  
6. Review failures/screenshots and fix tests