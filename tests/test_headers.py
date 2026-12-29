from unittest.mock import Mock, patch

from websec_toolkit.headers import check_headers


def test_check_headers_reports_present_and_missing():
    response = Mock()
    response.headers = {"X-Frame-Options": "DENY"}
    with patch("websec_toolkit.headers.requests.get", return_value=response):
        result = check_headers("https://example.com")
    assert result["X-Frame-Options"] == "DENY"
    assert result["Content-Security-Policy"] is None
