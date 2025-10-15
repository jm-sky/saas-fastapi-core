"""FastAPI Core - Reusable core functionality for FastAPI microservices."""

__version__ = "0.2.0"

from fastapi_core.factory import create_app
from fastapi_core.settings import (
    BaseSettings,
    RecaptchaSettings,
    GoogleOAuthSettings,
    SecuritySettings,
    RateLimitSettings,
)
from fastapi_core.utils.auth import (
    create_access_token,
    create_refresh_token,
    create_password_reset_token,
    verify_token,
    verify_password,
    get_password_hash,
    token_blacklist,
)
from fastapi_core.utils.recaptcha import verify_recaptcha, RecaptchaError
from fastapi_core.utils.oauth import create_oauth
from fastapi_core.utils.decorators import recaptcha_protected

__all__ = [
    "create_app",
    "BaseSettings",
    "RecaptchaSettings",
    "GoogleOAuthSettings",
    "SecuritySettings",
    "RateLimitSettings",
    "create_access_token",
    "create_refresh_token",
    "create_password_reset_token",
    "verify_token",
    "verify_password",
    "get_password_hash",
    "token_blacklist",
    "verify_recaptcha",
    "RecaptchaError",
    "create_oauth",
    "recaptcha_protected",
]
