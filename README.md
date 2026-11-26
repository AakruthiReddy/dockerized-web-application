
# ShopEase API — Dockerized Web Application

A containerized e-commerce REST API built with Python and Flask. The application is packaged using Docker and deployed using Docker Compose, with an automated container health check and application tests.

## Project Overview

ShopEase API demonstrates how to package and run a Python web application in a consistent, isolated Docker container.

### Features

- Flask-based REST API
- Docker image built from a Python slim base image
- Docker Compose deployment
- Application health and readiness endpoints
- Products API returning sample product data
- Docker container health monitoring
- Automated tests using pytest

## Architecture

```text
                Client
                  |
                  | HTTP :5000
                  v
          Docker Container
          +---------------+
          |  Flask API    |
          |               |
          | /             |
          | /health       |
          | /ready        |
          | /api/products |
          +---------------+
                  |
                  v
          Docker Health Check
```

See [Architecture Documentation](docs/architecture.md) for more details.

## Technology Stack

- Python 3.12
- Flask
- pytest
- Docker
- Docker Compose
- Linux / Ubuntu

## Project Structure

```text
dockerized-web-application/
├── app/
│   ├── __init__.py
│   └── main.py
├── tests/
│   └── test_app.py
├── docs/
│   └── architecture.md
├── .dockerignore
├── .gitignore
├── Dockerfile
├── compose.yaml
├── requirements.txt
└── README.md
```

## Run the Application with Docker

### Prerequisites

- Docker Desktop with WSL 2 integration enabled
- Ubuntu on WSL 2

### 1. Clone the repository

```bash
git clone https://github.com/AakruthiReddy/dockerized-web-application.git
cd dockerized-web-application
```

### 2. Build the Docker image

```bash
docker compose build
```

### 3. Start the application

```bash
docker compose up -d
```

### 4. Check container status

```bash
docker compose ps
```

The container should eventually report a healthy status.

### 5. Access the API

| Endpoint | Description |
|---|---|
| `/` | Application homepage |
| `/health` | Application health status |
| `/ready` | Application readiness status |
| `/api/products` | Sample product data |

Example:

```bash
curl http://localhost:5000/health
```

### 6. View application logs

```bash
docker compose logs -f
```

Press `Ctrl + C` to stop following the logs.

### 7. Stop the application

```bash
docker compose down
```

## Run Automated Tests Locally

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies and execute tests:

```bash
pip install -r requirements.txt
python -m pytest -v
```

The project includes four automated tests covering the homepage, health endpoint, readiness endpoint, and products endpoint.

## Docker Health Check

Docker Compose periodically calls the `/health` endpoint inside the container.

The health check uses these settings:

- Interval: 30 seconds
- Timeout: 5 seconds
- Retries: 3
- Start period: 10 seconds

Docker reports the container as healthy when the configured health check succeeds.

## Future Improvements

- Add a persistent database
- Introduce environment-based configuration
- Add CI/CD automation
- Add application metrics and centralized logging
- Deploy to a cloud environment
- Add authentication and authorization

## Author

DevOps Portfolio Project — Dockerized Web Application
