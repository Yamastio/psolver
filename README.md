# PSolver

**PSolver** is a Python-based cybersecurity lab solver toolkit designed to automate and reproduce solutions for security labs from the command line.

The project is primarily intended for learning, experimentation, and understanding how web security vulnerabilities can be reproduced programmatically.

> ⚠️ **Educational use only.**
>
> Only use PSolver against intentionally vulnerable environments, CTFs, security labs, or systems where you have explicit authorization to test.

---

## Features

- CLI-based workflow
- Automatic solver discovery through the CLI registry
- Reproducible HTTP security lab exploits
- Raw HTTP request handling
- TLS connections
- Rich terminal output
- Extensible solver architecture

---

## Requirements

- Python `3.14+`
- [uv](https://docs.astral.sh/uv/)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Yamastio/psolver
cd psolver
```

Install the project and dependencies with `uv`:

```bash
uv sync
```

You can run PSolver directly through `uv`:

```bash
uv run psolver --help
```

---

## Usage

### Show help

```bash
uv run psolver --help
```

Output:

```text
usage: psolver [-h] {list,run} ...

Cybersecurity Lab Solver Toolkit

positional arguments:
  {list,run}
    list      List available lab solvers
    run       Run a lab solver
```

---

### List available solvers

Use:

```bash
uv run psolver list
```

Example:

```text
╭──────────────────────────────────────────────────────────────────────────╮
│    PSOLVER                                                               │
│    Cybersecurity Lab Solver Toolkit                                      │
╰──────────────────────────────────────────────────────────────────────────╯

                         Available Solvers
┏━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Solver      ┃ Description                                                ┃
┡━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ basic-cl-te │ HTTP request smuggling — basic CL.TE vulnerability         │
└─────────────┴────────────────────────────────────────────────────────────┘
```

---

## Running a Solver

The general syntax is:

```bash
uv run psolver run <solver> --target <URL>
```

For example:

```bash
uv run psolver run basic-cl-te \
  --target https://YOUR-LAB-ID.web-security-academy.net/
```

PSolver will display the solver configuration and report the result:

```text
╭──────────────────────────────── Configuration ───────────────────────────╮
│ Solver   basic-cl-te                                                      │
│ Target   https://YOUR-LAB-ID.web-security-academy.net/                    │
╰───────────────────────────────────────────────────────────────────────────╯

╭────────────────────────────────── Success ────────────────────────────────╮
│                                                                           │
│   ✓ LAB SOLVED                                                            │
│                                                                           │
│   basic-cl-te completed successfully.                                     │
│                                                                           │
╰───────────────────────────────────────────────────────────────────────────╯
```

---

## Available Solvers

Currently available:

| Solver        | Description                                        |
| ------------- | -------------------------------------------------- |
| `basic-cl-te` | HTTP request smuggling — basic CL.TE vulnerability |

More solvers will be added as the project develops.

---

## Project Structure

```text
psolver/
├── pyproject.toml
├── README.md
├── src/
│   └── psolver/
│       ├── __init__.py
│       ├── cli.py
│       ├── http.py
│       └── labs/
│           ├── __init__.py
│           └── http_smuggling/
│               └── basic_cl_te.py
├── tests/
└── uv.lock
```

### Main components

#### `cli.py`

Provides the command-line interface:

```text
psolver list
psolver run <solver> --target <URL>
```

#### `http.py`

Contains the low-level HTTP/TLS communication used by solvers.

#### `labs/`

Contains individual cybersecurity lab solvers organized by vulnerability category.

For example:

```text
labs/
└── http_smuggling/
    └── basic_cl_te.py
```

---

## Current Solver

### HTTP Request Smuggling — Basic CL.TE

Solver:

```text
basic-cl-te
```

This solver reproduces the basic **CL.TE HTTP request smuggling** technique.

The lab contains a front-end and back-end server that disagree about how to determine the request body length:

- Front-end uses `Content-Length`
- Back-end uses `Transfer-Encoding: chunked`

The solver sends specially crafted requests over the same TCP/TLS connection to demonstrate the request desynchronization.

The implementation is based on the corresponding PortSwigger Web Security Academy lab.

---

## Development

Install dependencies:

```bash
uv sync
```

Run the CLI locally:

```bash
uv run psolver --help
```

List solvers:

```bash
uv run psolver list
```

Run a solver:

```bash
uv run psolver run basic-cl-te \
  --target https://YOUR-LAB-ID.web-security-academy.net/
```

---

## Adding a New Solver

Solvers are organized by vulnerability category.

For example:

```text
src/psolver/labs/
└── http_smuggling/
    ├── basic_cl_te.py
    ├── basic_te_cl.py
    └── ...
```

A solver should generally expose a class with a `run()` method that returns:

```python
True
```

when the lab is successfully solved, and:

```python
False
```

when the success condition is not detected.

The solver is then registered in:

```text
src/psolver/cli.py
```

For example:

```python
SOLVERS = {
    "basic-cl-te": BasicCLTESolver,
}
```

---

## Roadmap

- [x] CLI foundation
- [x] Solver registry
- [x] Rich terminal output
- [x] Raw HTTP/TLS communication
- [x] Basic CL.TE solver
- [ ] Verbose/debug mode
- [ ] More HTTP request smuggling solvers
- [ ] Additional PortSwigger Web Security Academy labs
- [ ] Automated solver metadata
- [ ] Test coverage
- [ ] Better error handling
- [ ] Solver documentation

---

## Disclaimer

PSolver is developed for educational and authorized security testing purposes.

Do not use this project against systems that you do not own or do not have explicit permission to test.

The author is not responsible for misuse of this software.
