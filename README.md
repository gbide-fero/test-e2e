# E2E Monitoring Tests

This project contains end-to-end tests to monitor the Quantux ecosystem.

## Prerequisites

- Python 3.x ([Download](https://www.python.org/downloads/?authuser=0))
- Chromium ([Download](https://www.chromium.org/getting-involved/download-chromium/?authuser=0))
- `venv` for virtual environment management.
- [Docker](https://docs.docker.com/get-docker/)

## Environment Setup

1. **Clone the repository:**
   ```bash
   git clone <REPOSITORY_URL>
   cd monitoreo-e2e-test
   ```

2. **Create a virtual environment:**
   It is recommended to use `venv` to isolate the project's dependencies.
   ```bash
   python3 -m venv venv
   ```
   For more information about `venv`, refer to the [official documentation](https://docs.python.org/3/library/venv.html?authuser=0).

3. **Configure environment variables:**
   Create a `.env` file by copying `.env.example` and filling in the necessary values.
   ```bash
   cp .env.example .env
   ```

4. **Activate the virtual environment:**
   - On **Linux/macOS**:
     ```bash
     source venv/bin/activate
     ```
   - On **Windows**:
     ```bash
     venv\Scripts\activate
     ```

5. **Install dependencies:**
   Make sure the virtual environment is activated and then install the dependencies listed in `requirements.txt`.
   ```bash
   pip install -r requirements.txt
   ```

## Running Tests

To run the tests, use `pytest`. `pytest` will automatically discover and run the tests in the `tests/` directory.

```bash
pytest
```

## Running Tests with Docker

Alternatively, you can run the tests in a Docker container.

1.  **Build the Docker image:**
    ```bash
    docker build -t monitoreo-e2e-test .
    ```

2.  **Run the tests:**
    Make sure you have a `.env` file with the required environment variables.
    ```bash
    docker run --env-file .env monitoreo-e2e-test
    ```

## Continuous Integration

[![CI](https://github.com/dario-sw/monitoreo-e2e-test/actions/workflows/ci.yml/badge.svg)](https://github.com/dario-sw/monitoreo-e2e-test/actions/workflows/ci.yml)

This project uses [GitHub Actions](https://github.com/features/actions) for Continuous Integration. The workflow is defined in the [`.github/workflows/ci.yml`](.github/workflows/ci.yml) file.

Every push to the `main` branch will trigger the CI pipeline, which will:

1.  Set up the environment.
2.  Install dependencies.
3.  Run the tests.

## Useful Links

- **Python for Beginners:** [Beginner's Guide](https://wiki.python.org/moin/BeginnersGuide?authuser=0)
- **Selenium with Python:** [API Documentation](https://www.selenium.dev/selenium/docs/api/py/?authuser=0)
- **Selenium package on PyPI:** [pypi.org/project/selenium](https://pypi.org/project/selenium/?authuser=0)
- **XPath:** [W3C Specification](https://www.w3.org/TR/xpath-31/?authuser=0)