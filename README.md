# Sample Static FastAPI Project

This project contains a simple FastAPI application with five static GET APIs and automatic Swagger documentation.

## Requirements

- Python 3.10+
- pip

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn app.main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

## Swagger Docs

FastAPI provides Swagger UI automatically:

```text
http://127.0.0.1:8000/docs
```

OpenAPI JSON is available at:

```text
http://127.0.0.1:8000/openapi.json
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Returns welcome and health information |
| GET | `/api/users` | Returns sample users |
| GET | `/api/products` | Returns sample products |
| GET | `/api/orders` | Returns sample orders |
| GET | `/api/status` | Returns static application status |

## Example Requests

```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/api/users
curl http://127.0.0.1:8000/api/products
curl http://127.0.0.1:8000/api/orders
curl http://127.0.0.1:8000/api/status
```

## Example Response

Request:

```bash
curl http://127.0.0.1:8000/api/status
```

Response:

```json
{
  "service": "sample-static-api",
  "environment": "development",
  "healthy": true,
  "uptime": "static-demo"
}
```

