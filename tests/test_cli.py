#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests for `pycdsl.cli`"""

from pathlib import Path
import subprocess
import sys

import pytest

from pycdsl import __version__


@pytest.mark.parametrize("option,expected", [
    ("--version", f"cdsl {__version__}"),
    ("--help", "--interactive"),
])
def test_installed_cli_starts(tmp_path, option, expected):
    """Importing the CLI must work with the resolved cmd2 dependency."""
    executable = Path(sys.executable).with_name("cdsl")
    if sys.platform == "win32":
        executable = executable.with_suffix(".exe")
    result = subprocess.run(
        [str(executable), option], cwd=tmp_path, capture_output=True,
        text=True, timeout=30,
    )
    assert result.returncode == 0, result.stderr
    assert expected in result.stdout
