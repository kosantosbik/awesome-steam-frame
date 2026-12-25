"""Placeholder: check one public repository from the README."""

import subprocess

subprocess.run(
    ["git", "ls-remote", "--exit-code", "https://github.com/FEX-Emu/FEX.git", "HEAD"],
    check=True,
    timeout=30,
)
