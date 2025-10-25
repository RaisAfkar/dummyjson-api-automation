# DummyJSON API Automation

Automated API testing framework built with **Pytest**, **Requests**, and **Allure** to validate endpoints from [DummyJSON.com](https://dummyjson.com).

---

## Project Structure

```
dummyjson-api-automation/
│
├── service/         # Request handler untuk setiap endpoint API
├── schema/          # JSON schema untuk validasi response
├── tests/           # Test case per endpoint
├── utils/           # Helper dan data loader
├── validator/       # Custom validator modules
├── conftest.py      # Pytest fixtures (setup & teardown)
├── pytest.ini       # Pytest configuration
├── .env             # Environment variables (tidak dipush)
└── README.md
```

---

## Setup

1. **Clone Repository**
   ```bash
   git clone https://github.com/RaisAfkar/dummyjson-api-automation.git
   cd dummyjson-api-automation
   ```

2. **Create file `.env`**
   ```env
   VALID_USERNAME=your_username
   VALID_PASSWORD=your_password
   BASE_URL=https://dummyjson.com
   ```

---

## Running Tests

### Run all tests
```bash
pytest -v
```

### Run a specific module
```bash
pytest tests/test_auth_service.py -v
pytest tests/test_product_service.py -v
```

### Run with Allure Report
```bash
pytest --alluredir=allure-results
allure generate allure-results -o allure-report --clean
```

---

## Technologies Used

- **Python 3.11+**
- **Pytest** — Test framework
- **Requests** — HTTP client
- **Allure** — Test reporting
- **python-dotenv** — Manage environment variables
- **jsonschema** — Validate response structure

---


## Author

**Rais Afkar**  
Quality Assurance  
📧 Email: *[mraisafkar@gmail.com]*  
🔗 GitHub: [github.com/RaisAfkar](https://github.com/RaisAfkar)

---
