from unittest.mock import MagicMock

import pytest

from psolver.http import HTTPResponse
from psolver.labs.http_smuggling import basic_cl_te


def test_request_framing():
    solver = basic_cl_te.BasicCLTESolver("https://example.com")
    headers, body = solver.build_request_1().split(b"\r\n\r\n", 1)
    assert b"Content-Length: 6" in headers
    assert b"Transfer-Encoding: chunked" in headers
    assert body == b"0\r\n\r\nG"
    assert len(body) == 6
    assert solver.build_request_2().endswith(b"Content-Length: 0\r\n\r\n")


@pytest.mark.parametrize(
    "body, expected",
    [
        (b"widgetcontainer-lab-status is-solved", True),
        (b"HTTP/1.1 200 OK\r\n\r\nUnsolved", False),
        (b"", False),
    ],
)
def test_success_requires_lab_marker(monkeypatch, body, expected):
    factory = MagicMock()
    connection = factory.return_value.__enter__.return_value
    connection.receive.return_value = HTTPResponse(body)
    monkeypatch.setattr(basic_cl_te, "RawHTTPSConnection", factory)
    solver = basic_cl_te.BasicCLTESolver("https://example.com")
    assert solver.run() is expected
    assert connection.send.call_count == 2
