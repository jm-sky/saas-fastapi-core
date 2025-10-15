# FastAPI Core

Reusable core functionality for FastAPI microservices. This package provides common patterns and utilities for building FastAPI applications with JWT authentication, rate limiting, CORS, and more.

## Features

- **Application Factory**: Configurable FastAPI app creation with middleware
- **Settings Management**: Pydantic-based configuration with environment variables
- **JWT Authentication**: Token creation, verification, and password hashing utilities
- **Rate Limiting**: IP-based rate limiting with customizable rules
- **Exception Handling**: Custom exceptions and handlers for authentication errors
- **Health Checks**: Built-in health check endpoints
- **CORS & Session Management**: Pre-configured middleware

## Installation

### As a Git Submodule

```bash
# In your project directory
git submodule add https://github.com/yourusername/fastapi-core.git backend/core
```

### As a Package (Alternative)

```bash
pip install -e git+https://github.com/yourusername/fastapi-core.git#egg=fastapi-core
```

## Quick Start

### 1. Extend Base Settings

```python
# myapp/settings.py
from pydantic import Field
from fastapi_core.settings import BaseSettings

class Settings(BaseSettings):
    """Extended settings for your application."""

    # Add your custom settings
    kafka_bootstrap_servers: str = Field(
        default="localhost:9092",
        validation_alias="KAFKA_BOOTSTRAP_SERVERS"
    )

    azure_storage_account: str = Field(
        default="",
        validation_alias="AZURE_STORAGE_ACCOUNT"
    )

settings = Settings()
```

### 2. Create Your Application

```python
# myapp/main.py
from fastapi_core import create_app
from myapp.settings import settings
from myapp.api import router as app_router

# Create FastAPI app with core functionality
app = create_app(
    settings,
    extra_routers=[app_router],
)

# Or with custom middleware
from myapp.middleware import CustomMiddleware

app = create_app(
    settings,
    custom_middleware=[(CustomMiddleware, {"some_option": "value"})],
    extra_routers=[app_router],
)
```

### 3. Use Core Utilities

```python
# myapp/api/auth.py
from fastapi import APIRouter, Depends
from fastapi_core.utils.auth import verify_password, create_access_token
from fastapi_core.utils.exceptions import InvalidCredentialsError
from fastapi_core.utils.dependencies import BearerCredentials
from myapp.settings import settings

router = APIRouter(prefix="/api/auth")

@router.post("/login")
async def login(credentials: LoginRequest):
    user = get_user_by_email(credentials.email)

    if not user or not verify_password(credentials.password, user.hashed_password):
        raise InvalidCredentialsError()

    access_token = create_access_token(
        data={"sub": user.id},
        settings=settings
    )

    return {"accessToken": access_token}

@router.get("/protected")
async def protected_route(credentials: BearerCredentials):
    # Your protected route logic
    return {"message": "Access granted"}
```

## Project Structure

When using as a submodule, your project structure should look like:

```
myproject/
├── backend/
│   ├── core/                 # Git submodule (this repo)
│   │   ├── fastapi_core/
│   │   │   ├── __init__.py
│   │   │   ├── factory.py
│   │   │   ├── settings.py
│   │   │   ├── middleware/
│   │   │   ├── utils/
│   │   │   └── api/
│   │   └── requirements.txt
│   ├── myapp/                # Your application code
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── settings.py       # Extended settings
│   │   ├── api/              # Your API routes
│   │   ├── models/           # Your models
│   │   └── services/         # Your business logic
│   ├── requirements.txt      # Includes core requirements
│   └── .env
```

## Environment Variables

Create a `.env` file in your backend directory:

```env
# Application
APP_NAME=My Microservice
APP_VERSION=1.0.0
DEBUG=false
ENVIRONMENT=production

# Server
HOST=0.0.0.0
PORT=8000
CORS_ORIGINS=["http://localhost:3000","https://yourdomain.com"]

# Security (REQUIRED in production)
SECRET_KEY=your-super-secret-key-min-32-characters-long
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRES_MINUTES=30
REFRESH_TOKEN_EXPIRES_DAYS=7

# Rate Limiting
RATE_LIMIT_DEFAULT_PER_DAY=1000
RATE_LIMIT_DEFAULT_PER_HOUR=100

# Database
DATABASE_URL=postgresql://user:pass@localhost/dbname

# Redis
REDIS_URL=redis://localhost:6379/0

# Your custom variables
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
```

## Updating Core in Your Projects

```bash
# Update to latest core version
cd backend/core
git pull origin main

# Go back to your project root
cd ../..
git add backend/core
git commit -m "Update core submodule"
```

## Development

### Running Tests

```bash
pytest
```

### Type Checking

```bash
mypy fastapi_core
```

## License

MIT License - see LICENSE file for details
