"""Common FastAPI dependencies for authentication and authorization."""

from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

# Security scheme for Bearer token
security = HTTPBearer()

# Type alias for Bearer credentials
BearerCredentials = Annotated[HTTPAuthorizationCredentials, Depends(security)]
