"""Shared pytest configuration.

Tests should never depend on developer or CI credentials.  These values are
installed before test modules import the application-level settings object.
"""

import os


os.environ.setdefault("ENVIRONMENT", "test")
os.environ.setdefault("GROQ_API_KEY", "test-groq-key")
os.environ.setdefault("SECRET_KEY", "test-secret-key-not-for-production")
os.environ.setdefault("DATABASE_URL", "sqlite:///:memory:")
