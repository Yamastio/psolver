import socket
import ssl
from unittest.mock import Mock

import pytest

from psolver.http import RawHTTPSConnection


def test_tls_failure_closes_raw_socket(monkeypatch):
    raw = Mock()
    context = Mock()
    context.wrap_socket.side_effect = ssl.SSLError("handshake failed")
    monkeypatch.setattr(socket, "create_connection", Mock(return_value=raw))
    monkeypatch.setattr(ssl, "create_default_context", Mock(return_value=context))
    connection = RawHTTPSConnection("https://example.com")
    with pytest.raises(ssl.SSLError):
        connection.connect()
    raw.close.assert_called_once()
    assert connection._socket is None


def test_receive_preserves_partial_response_on_timeout():
    connection = RawHTTPSConnection("https://example.com")
    connection._socket = Mock()
    connection._socket.recv.side_effect = [
        b"HTTP/1.1 200 OK\r\n",
        b"\r\nbody",
        TimeoutError(),
    ]
    assert connection.receive().raw == b"HTTP/1.1 200 OK\r\n\r\nbody"


def test_context_closes_connection_on_error(monkeypatch):
    connection = RawHTTPSConnection("https://example.com")
    transport = Mock()
    monkeypatch.setattr(
        connection, "connect", lambda: setattr(connection, "_socket", transport)
    )
    with pytest.raises(RuntimeError), connection:
        raise RuntimeError("solver failed")
    transport.close.assert_called_once()
    assert connection._socket is None
