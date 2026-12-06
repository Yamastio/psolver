# PSolver

[![CI](https://github.com/Yamastio/psolver/actions/workflows/ci.yml/badge.svg)](https://github.com/Yamastio/psolver/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.14%2B-blue)

A Python command-line toolkit for reproducible cybersecurity lab solutions.
PSolver provides raw HTTP/TLS transport, a small explicit solver registry, and
readable terminal output powered by Rich.

**Status: alpha.** Currently includes one PortSwigger Web Security Academy solver.
Use only with intentionally vulnerable labs or systems you are authorized to test.

## Quick start

Requires Python **3.14+** and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/Yamastio/psolver.git
cd psolver
uv sync --locked
uv run psolver --help
uv run psolver list
```

To install only runtime dependencies, use `uv sync --locked --no-dev`.

## Usage

```bash
uv run psolver run basic-cl-te \
  --target https://YOUR-LAB-ID.web-security-academy.net/

# Include raw requests and responses in the output
uv run psolver run basic-cl-te \
  --target https://YOUR-LAB-ID.web-security-academy.net/ --verbose

uv run psolver --version
uv run python -m psolver list
```

| Exit code | Meaning |
| --- | --- |
| `0` | Command succeeded or lab success marker detected |
| `1` | Solver completed without detecting the success marker |
| `2` | Invalid arguments/target or connection error |
| `130` | Interrupted with Ctrl+C during a solver run |

TLS certificates are verified using Python's default trust configuration.
The transport uses a 10-second socket timeout and reads until the peer closes
the connection or a receive operation times out. A partial response may therefore
be returned; this is a raw transport, not a general-purpose HTTP response parser.

## Available solvers

| Solver | Lab |
| --- | --- |
| `basic-cl-te` | [HTTP request smuggling, basic CL.TE vulnerability](https://portswigger.net/web-security/request-smuggling/lab-basic-cl-te) |

The CL.TE solver sends two deliberately framed requests over one TLS connection.
It reports success only when the response contains PortSwigger's
`widgetcontainer-lab-status is-solved` marker. An HTTP 200 response alone is not
considered success. Requests target `/`; use the lab's HTTPS base URL.

## Development

```bash
uv sync --locked
uv run ruff check .
uv run ruff format --check .
uv run pytest
uv build
```

Tests run offline using mocked connections. GitHub Actions runs lint, formatting,
tests, package builds, and an installed-wheel smoke test on Python 3.14.

```text
src/psolver/
├── __init__.py
├── __main__.py          # python -m psolver
├── cli.py              # CLI, output, and explicit solver registry
├── http.py             # Raw HTTPS connection and response container
└── labs/
    └── http_smuggling/
        └── basic_cl_te.py
tests/                  # Offline CLI, transport, and solver tests
.github/                # CI, dependency updates, and contribution templates
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and adding solvers.
Report reproducible problems through [GitHub Issues](https://github.com/Yamastio/psolver/issues).

## Roadmap

- Additional Web Security Academy lab solvers
- Solver metadata alongside implementations
- Configurable transport timeouts and response limits

## License

Licensed under the [MIT License](LICENSE).

Copyright (c) 2026 Yamastio.
