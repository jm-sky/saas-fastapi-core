"""OAuth configuration for third-party authentication providers."""

from typing import Optional

from authlib.integrations.starlette_client import OAuth  # type: ignore[import-untyped]

from fastapi_core.settings import BaseSettings


def create_oauth(settings: BaseSettings) -> Optional[OAuth]:
    """
    Create OAuth registry configured with available providers.

    Args:
        settings: Application settings instance

    Returns:
        OAuth instance or None if no OAuth settings available

    Example:
        from fastapi_core.utils.oauth import create_oauth
        
        oauth = create_oauth(settings)
        if oauth:
            google = oauth.create_client('google')
    """
    # Check if google_oauth settings exist
    if not hasattr(settings, 'google_oauth'):
        return None

    # Create OAuth registry
    oauth = OAuth()

    # Register Google OAuth provider if configured
    if settings.google_oauth.client_id and settings.google_oauth.client_secret:
        oauth.register(
            name="google",
            client_id=settings.google_oauth.client_id,
            client_secret=settings.google_oauth.client_secret,
            server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
            client_kwargs={"scope": "openid email profile"},
        )

    return oauth

