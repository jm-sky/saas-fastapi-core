"""FastAPI application factory with configurable middleware and routers."""

from typing import Any, Callable, Optional

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.middleware.sessions import SessionMiddleware
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from fastapi_core.settings import BaseSettings
from fastapi_core.middleware.rate_limit import limiter, rate_limit_handler
from fastapi_core.utils.exceptions import AuthenticationError, authentication_exception_handler


async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
) -> JSONResponse:
    """Handle validation errors with detailed field information."""
    errors = []
    for error in exc.errors():
        errors.append({
            "field": ".".join(str(loc) for loc in error["loc"][1:]),  # Skip 'body'
            "message": error["msg"],
            "type": error["type"],
        })

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "detail": "Validation error",
            "errors": errors,
        },
    )


def create_app(
    settings: BaseSettings,
    custom_middleware: Optional[list[tuple[type, dict[str, Any]]]] = None,
    extra_routers: Optional[list[Any]] = None,
    startup_handlers: Optional[list[Callable]] = None,
    shutdown_handlers: Optional[list[Callable]] = None,
) -> FastAPI:
    """
    Create and configure FastAPI application.

    Args:
        settings: Application settings instance
        custom_middleware: List of tuples (MiddlewareClass, kwargs) to add
        extra_routers: List of APIRouter instances to include
        startup_handlers: List of functions to run on startup
        shutdown_handlers: List of functions to run on shutdown

    Returns:
        Configured FastAPI application instance

    Example:
        from fastapi_core import create_app, BaseSettings
        from myapp.api import router

        settings = Settings()  # Your extended settings
        app = create_app(
            settings,
            extra_routers=[router],
        )
    """

    app = FastAPI(
        title=settings.app.name,
        description="FastAPI microservice with core functionality",
        version=settings.app.version,
        debug=settings.app.debug,
    )

    # Initialize token blacklist on startup
    @app.on_event("startup")
    async def initialize_blacklist():
        from fastapi_core.utils.auth import token_blacklist
        token_blacklist.initialize(settings)

    # Startup and shutdown events
    if startup_handlers:
        for handler in startup_handlers:
            app.add_event_handler("startup", handler)

    if shutdown_handlers:
        for handler in shutdown_handlers:
            app.add_event_handler("shutdown", handler)

    # Configure Session Middleware (required for OAuth)
    app.add_middleware(
        SessionMiddleware,
        secret_key=settings.security.secret_key,
        max_age=600,  # 10 minutes for OAuth flow
        https_only=settings.app.environment == "production",
    )

    # Configure CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.server.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Configure rate limiting middleware and handlers
    app.state.limiter = limiter(settings)
    app.add_middleware(SlowAPIMiddleware)
    app.add_exception_handler(RateLimitExceeded, rate_limit_handler)  # type: ignore

    # Configure custom exception handlers
    app.add_exception_handler(RequestValidationError, validation_exception_handler)  # type: ignore
    app.add_exception_handler(AuthenticationError, authentication_exception_handler)  # type: ignore

    # Add custom middleware
    if custom_middleware:
        for middleware_class, kwargs in custom_middleware:
            app.add_middleware(middleware_class, **kwargs)

    # Register core routes
    from fastapi_core.api.health import router as health_router

    app.include_router(health_router)

    # Register extra routers
    if extra_routers:
        for router in extra_routers:
            app.include_router(router)

    return app
