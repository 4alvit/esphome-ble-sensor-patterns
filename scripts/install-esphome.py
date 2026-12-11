#!/usr/bin/env python3
"""Install the supported Linux CI compiler from complete hash-verified locks."""

import importlib.util
import platform
from pathlib import Path
# Only fixed pip commands and repository-owned requirement paths are executed.
import subprocess  # nosec B404
import sys
import sysconfig

STDLIB = Path(sysconfig.get_path("stdlib"))

VENV_GUIDANCE = (
    "Create a virtual environment that provides pip and rerun this installer with "
    "its interpreter: python3 -m venv .venv && .venv/bin/python scripts/install-esphome.py"
)


def interpreter_problem():
    """Return why pip cannot install here, or None when it can."""
    if importlib.util.find_spec("pip") is None:
        return "This interpreter has no pip module. " + VENV_GUIDANCE
    # A virtual environment shares the base interpreter's stdlib path, so the
    # marker is only authoritative outside one; pip exempts venvs the same way.
    if sys.prefix == sys.base_prefix and (STDLIB / "EXTERNALLY-MANAGED").exists():
        return "This interpreter is managed by the operating system and refuses pip installs. " + VENV_GUIDANCE
    return None


def main():
    """Reject unsupported hosts before installing any compiler dependency."""
    if (sys.platform != "linux" or platform.python_implementation() != "CPython"
            or sys.version_info[:2] != (3, 12)):
        raise SystemExit("The locked ESPHome compiler requires Linux and CPython 3.12.")
    problem = interpreter_problem()
    if problem is not None:
        raise SystemExit(problem)
    root = Path(__file__).resolve().parents[1]
    subprocess.run(  # nosec B603
        [sys.executable, "-m", "pip", "install", "--require-hashes",
         "--only-binary=:all:", "-r", str(root / ".github/requirements-build.txt")],
        check=True,
    )
    subprocess.run(  # nosec B603
        [sys.executable, "-m", "pip", "install", "--require-hashes",
         "--no-build-isolation", "-r", str(root / ".github/requirements-esphome.txt")],
        check=True,
    )
    subprocess.run(  # nosec B603
        [sys.executable, "-m", "pip", "check"], check=True,
    )


if __name__ == "__main__":
    main()
