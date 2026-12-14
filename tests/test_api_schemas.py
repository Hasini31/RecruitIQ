"""Validation tests for public API request models."""

import pytest
from pydantic import ValidationError

from src.api.schemas import (
    QueryMetadata,
    QueryRequest,
    WebhookCreate,
    WebhookCreatedResponse,
    WebhookResponse,
    WebhookUpdate,
)


def test_query_metadata_uses_independent_result_lists():
    first = QueryMetadata(processing_time=0.1, escalated=False)
    second = QueryMetadata(processing_time=0.2, escalated=False)

    first.kb_results.append(
        {"title": "Leave", "content": "Policy", "category": "policy", "score": 0.9}
    )

    assert second.kb_results == []


@pytest.mark.parametrize("message", ["", "x" * 10_001])
def test_query_message_rejects_invalid_lengths(message):
    with pytest.raises(ValidationError):
        QueryRequest(message=message)


@pytest.mark.parametrize("url", ["example.com/hook", "ftp://example.com/hook"])
def test_webhook_rejects_non_http_urls(url):
    with pytest.raises(ValidationError):
        WebhookCreate(url=url, events=["query.created"])


def test_webhook_requires_at_least_one_event():
    with pytest.raises(ValidationError):
        WebhookCreate(url="https://example.com/hook", events=[])


def test_webhook_update_accepts_partial_payload():
    update = WebhookUpdate(is_active=False)

    assert update.url is None
    assert update.events is None
    assert update.is_active is False


def test_webhook_secret_is_only_in_creation_response():
    values = {
        "id": "hook-1",
        "url": "https://example.com/hook",
        "events": ["query.created"],
        "is_active": True,
        "delivery_count": 0,
        "failure_count": 0,
        "created_at": "2026-08-28T00:00:00Z",
        "updated_at": "2026-08-28T00:00:00Z",
    }

    regular = WebhookResponse(**values)
    created = WebhookCreatedResponse(**values, secret_key="signing-secret")

    assert "secret_key" not in regular.model_dump()
    assert created.secret_key == "signing-secret"
