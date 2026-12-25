"""Placeholder: check one public repository from the README."""

# import subprocess
import re
from datetime import datetime, timedelta

README_FILE = "README.md"
STALE_LINK = "https://img.shields.io/badge/Status-Stale-orange"
GIT_RE = r'https?://(?:www\.)?(?:github|gitlab)\.com/[^\s<>"\']+'
YELLOW_STALE_DURATION = timedelta(days=60)
RED_STALE_DURATION = timedelta(days=120)


def get_last_commit_ts(repo_link: str) -> datetime:
    # subprocess.run(
    #     ["git", "ls-remote", "--exit-code", "https://github.com/FEX-Emu/FEX.git", "HEAD"],
    #     check=True,
    #     timeout=30,
    # )
    return timedelta(days=1)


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
            git_link = re.findall(GIT_RE, line)
            if git_link:
                last_commit_ts = get_last_commit_ts(git_link)
                if last_commit_ts >= RED_STALE_DURATION:
                    status = "RED"
                elif last_commit_ts >= YELLOW_STALE_DURATION:
                    status = "YELLOW"
                else:
                    status = "GREEN"

                print(stale_exists, git_link, status, last_commit_ts)

    return True


if __name__ == "__main__":
    main(readme=README_FILE)
