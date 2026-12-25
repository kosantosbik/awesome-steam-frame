"""Placeholder: check one public repository from the README."""

# import subprocess
import re

README_FILE = "README.md"
STALE_LINK = "https://img.shields.io/badge/Status-Stale-orange"
GIT_RE = r"((git|ssh|http(s)?)|(git@[\w\.]+))(:(//)?)([\w\.@\:/\-~]+)(\.git)(/)?"

# subprocess.run(
#     ["git", "ls-remote", "--exit-code", "https://github.com/FEX-Emu/FEX.git", "HEAD"],
#     check=True,
#     timeout=30,
# )


def main(readme: str):
    """
    Goes through the readme file line by line.
    Finds list item lines (lines that starts with -).
    Finds stale tags, github and gitlab links inside the lines.
    Checks git repos for the last commits.
    Updates the readme based on the check.
    """
    with open(readme, "r") as f:
        lines = f.readlines()

    for line in lines:
        if line.startswith("-"):
            stale_exists = STALE_LINK in line
            git_links = re.findall(GIT_RE, line)
            print(stale_exists, git_links)


    return True


if __name__ == "__main__":
    main(readme=README_FILE)
