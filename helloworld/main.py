"""Top-level implementation of the helloworld program.

This module is intentionally small, but it demonstrates a few best practices
for CLI entrypoints:

- Centralized argument parsing (so --help/--version work consistently)
- A single `main()` function that can be used both as a console entrypoint
  (via setuptools `console_scripts`) and programmatically (e.g., from tests)
- Lightweight, opt-in logging to aid troubleshooting without changing the
  user-facing output of the program (i.e., it still prints "Hello, world")
"""

from __future__ import annotations

import argparse
import logging
import os
import sys
from typing import List, Optional

import helloworld


logger = logging.getLogger(__name__)

parser = argparse.ArgumentParser(
    description="A simple example program to print a friendly greeting."
)
parser.add_argument(
    "--version",
    action="version",
    version="helloworld " + helloworld.__version__,
)


def _configure_logging() -> None:
    """Configure default logging for this small CLI tool.

    The application is intentionally quiet by default. If a user wants more
    insight (for debugging or learning), they can set an environment variable:

        HELLOWORLD_LOG_LEVEL=INFO helloworld_in_python

    Notes:
        - We only configure the *root* logger if the application using this
          module hasn't configured logging already.
        - We log to stderr to avoid interfering with the program's stdout,
          which is used for the actual "Hello, world" output.
    """
    if logging.getLogger().handlers:
        # Respect host application's logging configuration if already set.
        return

    level_name = os.getenv("HELLOWORLD_LOG_LEVEL", "WARNING").upper()
    level = getattr(logging, level_name, logging.WARNING)

    logging.basicConfig(
        level=level,
        stream=sys.stderr,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )


# PUBLIC_INTERFACE
def main(argv: Optional[List[str]] = None) -> int:
    """Program entrypoint for the `helloworld_in_python` command.

    Args:
        argv: Optional list of CLI arguments (including program name at index 0).
            If None, defaults to `sys.argv`. Supplying `argv` is useful for tests
            and for embedding the CLI in other programs.

    Returns:
        Process exit code. Conventionally, `0` indicates success.
    """
    _configure_logging()

    if argv is None:
        argv = sys.argv

    logger.debug("Starting helloworld CLI. argv=%r", argv)

    # The helloworld program doesn't expect any positional arguments.
    # Parsing still matters because it:
    #   1) Implements standard `--help` handling,
    #   2) Implements standard `--version` handling, and
    #   3) Validates that the user didn't pass unexpected arguments.
    #
    # Any parse error will raise SystemExit (from argparse), which is expected
    # behavior for a CLI. We allow that to propagate rather than catching it,
    # so the user sees the normal argparse error output and a non-zero exit.
    parser.parse_args(argv[1:])

    logger.info("Printing greeting to stdout")
    print("Hello, world")

    logger.debug("helloworld CLI completed successfully")
    return 0
