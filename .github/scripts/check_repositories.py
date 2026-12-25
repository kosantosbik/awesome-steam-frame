"""Placeholder: check one public repository from the README."""

# import subprocess

README_FILE = "README.md"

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

    print(lines)

    return True


if __name__ == "__main__":
    main(readme=README_FILE)
