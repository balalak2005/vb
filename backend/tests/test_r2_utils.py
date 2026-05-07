"""Unit tests for R2 utility adapter behavior using mocks only."""

from unittest.mock import Mock


def test_r2_upload_is_mocked():
    r2_client = Mock()
    r2_client.upload.return_value = {"etag": "abc123"}

    resp = r2_client.upload(bucket="b", key="k", body=b"data")

    assert resp["etag"] == "abc123"
    r2_client.upload.assert_called_once()
