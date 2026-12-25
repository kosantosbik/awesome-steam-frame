"""Placeholder: check one public repository from the README."""

import re
import tempfile
import subprocess
from datetime import datetime, timedelta

README_FILE = "README.md"
ORANGE_STALE_DURATION = timedelta(days=60)
RED_STALE_DURATION = timedelta(days=120)
ORANGE_STALE_BADGE = "![stale](https://img.shields.io/badge/Status-Stale-orange)"
RED_STALE_BADGE = "![stale](https://img.shields.io/badge/Status-Stale-red)"


def get_last_commit_td(repo_link: str) -> timedelta:
    "Clone the repo, return time difference between now and last commit ts."
    with tempfile.TemporaryDirectory() as tmp_dir:
        subprocess.run(
            ["git", "clone", repo_link, tmp_dir, "--depth", "1"],
            check=True,
            timeout=30,
        )
        last_update = subprocess.check_output(
            ["git", "-C", tmp_dir, "log", "-1", "--format=%cs"]
        )
        last_update = last_update.decode("utf-8").strip()
        last_update = datetime.strptime(last_update, "%Y-%m-%d")
        now = datetime.now()

        return now - last_update


def deconstruct_line(md_line: str) -> dict:
    """Deconstruct the line into dictionary elements."""
    link = r'\[[^\]]*\]\([^)]+\)'
    badge = rf'(?:\[!{link}\]\([^)]+\)|!?{link})'
    git = r'(?i)https?://(?:www\.)?(?:github|gitlab)\.com/[^\s<>"\'()]+'
    valve_badge = "![valve official](https://img.shields.io/badge/Official-Valve-green)"

    pattern = re.compile(
        rf'^- (?P<title>{link})\s*'
        rf'(?P<badges>(?:{badge}(?:\s*{badge})*)?)\s*'
        rf'(?P<description>.*)$'
    )

    retval = {}

    # Split the line into groups, remove stale badge
    match = pattern.match(md_line)
    if match:
        title = match.group("title")
        badges = set(re.findall(badge, match.group("badges")))
        if valve_badge in badges:
            # Valve official links are exempt from stale check
            return {}

        # It will be added again by stale check
        badges.discard(ORANGE_STALE_BADGE)
        badges.discard(RED_STALE_BADGE)

        description = match.group("description")

        retval["title"] = title
        retval["badges"] = badges
        retval["description"] = description
    else:
        # it is not a list item
        return {}

    # Match github/gitlab link
    match = re.findall(git, md_line)
    if match:
        retval["git"] = match[0]
    else:
        # No git link, no check needed
        return {}

    return retval


def reconstruct_line(line_dict: dict) -> str:
    """Reconstruct the line from the dict."""
    badges = sorted(list(line_dict["badges"]))
    return " ".join(filter(None, [
        "-",
        line_dict["title"],
        *badges,
        line_dict["description"],
    ])) + "\n"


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

    for i, line in enumerate(lines):
        line_dict = deconstruct_line(md_line=line)
        if line_dict:
            last_commit_ts = get_last_commit_td(line_dict["git"])
            if last_commit_ts >= RED_STALE_DURATION:
                line_dict["badges"].add(RED_STALE_BADGE)
            elif last_commit_ts >= ORANGE_STALE_DURATION:
                line_dict["badges"].add(ORANGE_STALE_BADGE)

            lines[i] = reconstruct_line(line_dict=line_dict)

    with open(readme, "w") as f:
        f.writelines(lines)


if __name__ == "__main__":
    main(readme=README_FILE)
