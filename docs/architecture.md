
# ShopEase API — Architecture Documentation

## 1. Overview

ShopEase API is a Flask-based web application packaged inside a Docker container and managed using Docker Compose.

The architecture demonstrates application containerization, port mapping, service health checks, and automated application testing.

## 2. Architecture Diagram

```text
+----------------------+
|      API Client      |
|   Browser / curl     |
+----------+-----------+
           |
           | HTTP request
           | localhost:5000
           v
+----------------------+
|     Docker Host      |
|                      |
|  +----------------+  |
|  | Docker         |  |
|  | Container      |  |
|  |                |  |
|  | Flask App      |  |
|  | Port 5000      |  |
|  +----------------+  |
|          |           |
|          v           |
|  +----------------+  |
|  | Health Check   |  |
|  | /health        |  |
|  +----------------+  |
+----------------------+
```

## 3. Components

### Flask Application

Provides four HTTP endpoints:

- `/` — Returns application information.
- `/health` — Returns application health status and timestamp.
- `/ready` — Returns application readiness status.
- `/api/products` — Returns sample product information.

### Dockerfile

Defines how the application image is built:

1. Uses Python 3.12 slim as the base image.
2. Sets the application working directory.
3. Configures Python environment variables.
4. Installs dependencies.
5. Copies application source code.
6. Exposes port 5000.
7. Starts the Flask application.

### Docker Compose

Manages the application container:

- Builds the application image.
- Maps host port 5000 to container port 5000.
- Applies a restart policy.
- Configures the container health check.

### Automated Tests

pytest validates the homepage, health endpoint, readiness endpoint, and products endpoint.

## 4. Application Request Flow

1. A client sends an HTTP request to localhost:5000.
2. Docker forwards the request to the container's port 5000.
3. Flask receives the request and matches the endpoint.
4. The application returns a JSON response.
5. The client receives the response.

## 5. Container Health Monitoring

Docker Compose runs a periodic health check against the application's `/health` endpoint.

The container health status is visible using:

```bash
docker compose ps
```

## 6. Deployment Commands

Build:

```bash
docker compose build
```

Start:

```bash
docker compose up -d
```

Inspect:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs -f
```

Stop:

```bash
docker compose down
```

## 7. Scope and Limitations

This is a portfolio demonstration application. It uses sample product data stored in application code and does not currently include a database, authentication, production ingress, or cloud deployment.
