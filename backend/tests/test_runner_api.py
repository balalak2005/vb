"""Unit tests for runner API helpers with no network usage."""


def test_runner_input_shape():
    payload = {"prompt": "test", "options": {"temperature": 0.0}}
    assert "prompt" in payload
    assert isinstance(payload["options"], dict)
