"""Custom decorators for authentication, rate limiting, and validation."""

from functools import wraps
from typing import Any, Callable

from fastapi_core.settings import BaseSettings


def recaptcha_protected(action: str, settings: BaseSettings) -> Callable:
    """
    Decorator for endpoints requiring reCAPTCHA verification.

    Expects the request body to have a 'recaptchaToken' field.

    Args:
        action: reCAPTCHA action name (should match client-side action)
        settings: Application settings instance

    Usage:
        @router.post("/register")
        @recaptcha_protected("register", settings)
        async def register(user_data: UserRegister) -> LoginResponse:
            # reCAPTCHA already verified
            ...
    """

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args: Any, **kwargs: Any) -> Any:
            from fastapi_core.utils.recaptcha import verify_recaptcha

            # Find the request data object in args or kwargs
            request_data = None
            for arg in args:
                if hasattr(arg, "recaptchaToken"):
                    request_data = arg
                    break

            for kwarg_value in kwargs.values():
                if hasattr(kwarg_value, "recaptchaToken"):
                    request_data = kwarg_value
                    break

            # Verify reCAPTCHA token
            if request_data and hasattr(request_data, "recaptchaToken"):
                await verify_recaptcha(
                    request_data.recaptchaToken or "",
                    settings,
                    action=action
                )

            return await func(*args, **kwargs)

        return wrapper

    return decorator

