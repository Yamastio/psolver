from __future__ import annotations

import socket
import ssl
from dataclasses import dataclass
from urllib.parse import urlparse


@dataclass
class HTTPResponse:
    raw: bytes

    @property
    def text(self) -> str:
        return self.raw.decode("iso-8859-1", errors="replace")


class RawHTTPSConnection:
    def __init__(self, target: str, timeout: float = 10.0):
        parsed = urlparse(target)

        if parsed.scheme != "https":
            raise ValueError("Target must use HTTPS")

        if not parsed.hostname:
            raise ValueError("Invalid target URL")

        self.host = parsed.hostname
        self.port = parsed.port or 443
        self.timeout = timeout
        self._socket: ssl.SSLSocket | None = None

    def connect(self) -> None:
        if self._socket is not None:
            raise RuntimeError("Connection is already established")
        context = ssl.create_default_context()
        context.set_alpn_protocols(["http/1.1"])
        raw_socket = socket.create_connection(
            (self.host, self.port),
            timeout=self.timeout,
        )

        try:
            self._socket = context.wrap_socket(
                raw_socket,
                server_hostname=self.host,
            )
        except BaseException:
            raw_socket.close()
            raise

        self._socket.settimeout(self.timeout)

    def send(self, data: bytes) -> None:
        if self._socket is None:
            raise RuntimeError("Connection is not established")

        self._socket.sendall(data)

    def receive(self, buffer_size: int = 4096) -> HTTPResponse:
        if self._socket is None:
            raise RuntimeError("Connection is not established")

        chunks: list[bytes] = []

        while True:
            try:
                chunk = self._socket.recv(buffer_size)
            except TimeoutError:
                break

            if not chunk:
                break

            chunks.append(chunk)

        return HTTPResponse(b"".join(chunks))

    def close(self) -> None:
        if self._socket is not None:
            self._socket.close()
            self._socket = None

    def __enter__(self) -> RawHTTPSConnection:
        self.connect()
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()
