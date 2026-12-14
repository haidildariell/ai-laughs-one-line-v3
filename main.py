"""One Line, Real Laughs: Life With AI Assistants - final entry.

Writes a single original one-liner about daily life with an AI
assistant to the output directory the grader provides.
"""

import os

# The joke in two beats: the assistant handles the landlord, then
# the landlord comes looking for the polite version of the tenant.
SETUP = "My assistant sent Mr. Okafor my repair list; he fixed everything,"
PUNCH = "then knocked to ask if the polite tenant was home."
LINE = SETUP + " " + PUNCH


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


def main():
    # Primary destination first: the grader output directory.
    write_entry(output_path())
    # Local copy is best-effort only; a read-only repo must not fail.
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
