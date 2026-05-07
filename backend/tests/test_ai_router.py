"""Unit tests for AI routing utilities.

These tests are intentionally isolated from real providers and focus on
validation/selection behavior only.
"""

import pytest


class DummyClient:
    def __init__(self):
        self.called = False

    def send(self, *_args, **_kwargs):
        self.called = True
        return {"ok": True}


def test_mocked_ai_client_call(monkeypatch):
    """Example safe unit test that ensures a cloud call can be mocked."""
    client = DummyClient()

    def fake_send(*_args, **_kwargs):
        return {"ok": True, "provider": "mock"}

    monkeypatch.setattr(client, "send", fake_send)

    result = client.send("hello")
    assert result["ok"] is True
    assert result["provider"] == "mock"
